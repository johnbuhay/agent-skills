// Read canonical definitions and describe the complete generated file set.
import { lstatSync, readFileSync, readdirSync } from 'node:fs';
import { join, relative } from 'node:path';
import { parse } from 'yaml';

const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const yaml = (path) => parse(readFileSync(path, 'utf8'));

function requireName(name) {
  if (typeof name !== 'string' || !slug.test(name)) throw Error(`Invalid name: ${name}`);
  return name;
}

export function files(root) {
  const result = new Map();
  function visit(path) {
    const stat = lstatSync(path);
    if (stat.isDirectory()) {
      for (const name of readdirSync(path).sort()) {
        if (name !== '.DS_Store' && name !== '__pycache__') visit(join(path, name));
      }
    } else if (stat.isFile()) {
      result.set(relative(root, path), {
        data: readFileSync(path),
        mode: stat.mode & 0o111 ? 0o755 : 0o644,
      });
    } else {
      throw Error(`Unsupported file or symlink: ${path}`);
    }
  }
  visit(root);
  return result;
}

function definitions(root, kind) {
  const directory = join(root, kind);
  const entries = new Map();
  for (const name of readdirSync(directory).sort()) {
    if (name.startsWith('.')) continue;
    requireName(name);
    const entry = kind === 'skills' ? 'SKILL.md' : `${name}.md`;
    const tree = files(join(directory, name));
    const text = tree.get(entry)?.data.toString();
    const header = text?.match(/^---\r?\n([\s\S]+?)\r?\n---\r?\n/);
    const meta = header && parse(header[1]);
    if (meta?.name !== name || !meta.description?.trim() || !text.slice(header[0].length).trim()) {
      throw Error(`Invalid standalone definition: ${kind}/${name}/${entry}`);
    }
    if (text.includes('${CLAUDE_PLUGIN_ROOT}')) throw Error(`Plugin-only path in ${name}`);
    if (kind === 'agents' && (tree.size !== 1 || !meta.tools?.trim())) {
      throw Error(`Expected one agent file with explicit tools: ${name}`);
    }
    entries.set(name, { entry, tree, meta, text });
  }
  return entries;
}

export function inventory(root = '.') {
  const manifests = join(root, 'manifests');
  const skills = definitions(root, 'skills');
  const agents = definitions(root, 'agents');
  const requires = new Map();
  const { plugin_schema, ...marketplace } = yaml(join(manifests, 'marketplace.yaml'));
  const plugins = readdirSync(manifests).sort()
    .filter(f => f.endsWith('.yaml') && f !== 'marketplace.yaml')
    .map(file => {
      const spec = yaml(join(manifests, file));
      if (file !== `${requireName(spec.name)}.yaml` || !/^\d+\.\d+\.\d+$/.test(spec.version)
          || !spec.description?.trim() || !spec.category || !Array.isArray(spec.skills)
          || !Array.isArray(spec.agents)) throw Error(`Invalid manifest: ${file}`);
      const bundled = new Set();
      const aliases = new Set();
      for (const { source, name = source } of spec.skills) {
        if (!skills.has(source) || bundled.has(source) || aliases.has(requireName(name))) {
          throw Error(`Unknown or duplicate skill ${source} in ${file}`);
        }
        bundled.add(source);
        aliases.add(name);
      }
      for (const agent of spec.agents) {
        const { source, requires: deps } = agent;
        if (!agents.has(source) || !Array.isArray(deps) || deps.some(d => !bundled.has(d))) {
          throw Error(`Unresolved agent or required skill for ${source} in ${file}`);
        }
        if (requires.has(source) && JSON.stringify(requires.get(source)) !== JSON.stringify(deps)) {
          throw Error(`Inconsistent dependencies for ${source}`);
        }
        const { text, meta } = agents.get(source);
        if (deps.length && !meta.tools.split(/,\s*/).includes('Skill')) {
          throw Error(`Missing Skill access in ${source}`);
        }
        for (const dep of deps) {
          if (!text.includes('`' + dep + '`')) throw Error(`Missing skill reference: ${source} -> ${dep}`);
        }
        requires.set(source, deps);
      }
      return spec;
    });
  for (const name of agents.keys()) {
    if (!requires.has(name)) requires.set(name, []);
  }
  return { skills, agents, requires, plugins, marketplace, plugin_schema };
}

// Rewrite exact inline code identifiers only. Never replace words in prose,
// shell commands, asset templates or fenced examples.
function qualify(text, names) {
  let fence = false;
  return text.split('\n').map(line => {
    if (/^\s*(```|~~~)/.test(line)) fence = !fence;
    if (fence) return line;
    return line.replace(/`([a-z0-9-]+)`/g, (token, key) =>
      names.has(key) ? '`' + names.get(key) + '`' : token);
  }).join('\n');
}

function identifiers(spec, plugins) {
  const names = new Map();
  for (const plugin of [spec, ...plugins.filter(p => p !== spec)]) {
    for (const { source, name = source } of [...plugin.skills, ...plugin.agents]) {
      if (plugin !== spec && !spec.optional_skills?.includes(source)) continue;
      if (!names.has(source)) names.set(source, `${plugin.name}:${name}`);
    }
  }
  for (const [source, target] of Object.entries(spec.external_names ?? {})) {
    if (!spec.optional_skills?.includes(source) || !/^[\w-]+:[\w-]+$/.test(target)) {
      throw Error(`Invalid external dependency: ${source}`);
    }
    names.set(source, target);
  }
  return names;
}

export function render({ skills, agents, plugins, marketplace, plugin_schema }) {
  const output = new Map();
  const directories = [];
  function add(path, data, mode = 0o644) {
    if (output.has(path)) throw Error(`Duplicate output: ${path}`);
    output.set(path, { data: Buffer.from(data), mode });
  }
  const json = (path, value) => add(path, JSON.stringify(value, null, 2) + '\n');
  const registrations = [];
  for (const plugin of plugins) {
    const { name, description, version, keywords, category } = plugin;
    const base = `plugins/${name}`;
    const names = identifiers(plugin, plugins);
    registrations.push({ name, source: `./${base}`, category, description });
    json(`${base}/.claude-plugin/plugin.json`, {
      $schema: plugin_schema, name, description, version, author: { name: marketplace.owner.name }, keywords,
    });
    directories.push(`${base}/skills`, `${base}/agents`, `${base}/scripts`);
    for (const skill of plugin.skills) {
      const { source, name: alias = source, argument_hint, plugin_scripts } = skill;
      const { tree } = skills.get(source);
      for (const [path, file] of tree) {
        let dest = `${base}/skills/${alias}/${path}`;
        let data = file.data;
        if (plugin_scripts && path.startsWith('scripts/')) dest = `${base}/${path}`;
        if (path === 'SKILL.md') {
          const header = `name: ${alias}` + (argument_hint ? `\nargument-hint: ${JSON.stringify(argument_hint)}` : '');
          const targets = new Map(names);
          targets.delete(source); // A package name in its own guide can also be a library or chart.
          data = qualify(data.toString().replace(/^name: .*$/m, header), targets);
          if (plugin_scripts) data = data.replaceAll('${CLAUDE_SKILL_DIR}', '${CLAUDE_PLUGIN_ROOT}');
        }
        add(dest, data, file.mode);
      }
    }
    for (const { source } of plugin.agents) {
      const { entry, text, tree } = agents.get(source);
      add(`${base}/agents/${entry}`, qualify(text, names), tree.get(entry).mode);
    }
  }
  json('.claude-plugin/marketplace.json', { ...marketplace, plugins: registrations });
  return { output, directories };
}
