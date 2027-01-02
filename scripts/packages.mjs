// Read canonical definitions and describe the complete generated file set.
import { lstatSync, readFileSync, readdirSync } from 'node:fs';
import { join, relative } from 'node:path';
import { parse } from 'yaml';
import { allowedResources, checkResources } from './resources.mjs';

const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const yaml = (path) => parse(readFileSync(path, 'utf8'));

function requireName(name) {
  if (typeof name !== 'string' || !slug.test(name)) throw Error(`Invalid name: ${name}`);
  return name;
}

export function files(root, allowed) {
  const result = new Map();
  function visit(path) {
    const stat = lstatSync(path);
    if (stat.isDirectory()) {
      for (const name of readdirSync(path).sort()) {
        if (name !== '.DS_Store' && name !== '__pycache__') visit(join(path, name));
      }
    } else if (stat.isFile()) {
      const key = relative(root, path).replaceAll('\\', '/');
      if (allowed && !allowed.has(key)) throw Error(`Unexpected resource: ${path}`);
      result.set(key, {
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

function definitions(root, kind, resources) {
  const directory = join(root, kind);
  const entries = new Map();
  for (const name of readdirSync(directory).sort()) {
    if (name.startsWith('.')) continue;
    requireName(name);
    const entry = kind === 'skills' ? 'SKILL.md' : `${name}.md`;
    const allowed = kind === 'skills' ? allowedResources(name, resources) : new Set([entry, 'dependencies.yaml']);
    const tree = files(join(directory, name), allowed);
    checkResources(name, tree, allowed);
    const text = tree.get(entry)?.data.toString();
    const header = text?.match(/^---\r?\n([\s\S]+?)\r?\n---\r?\n/);
    const meta = header && parse(header[1]);
    if (meta?.name !== name || !meta.description?.trim() || !text.slice(header[0].length).trim()) {
      throw Error(`Invalid standalone definition: ${kind}/${name}/${entry}`);
    }
    if (text.includes('${CLAUDE_PLUGIN_ROOT}')) throw Error(`Plugin-only path in ${name}`);
    if (kind === 'agents' && !meta.tools?.trim()) {
      throw Error(`Expected one agent file with explicit tools: ${name}`);
    }
    entries.set(name, { entry, tree, meta, text });
  }
  return entries;
}

// Only annotated inline references can change during packaging.
export function references(text, resolve) {
  let fence;
  return text.split('\n').map(line => {
    if (fence) {
      if (line.trim().startsWith(fence) && !line.trim().replaceAll(fence[0], '')) fence = undefined;
      return line;
    }
    fence = line.match(/^\s*(`{3,}|~{3,})/)?.[1];
    if (fence) return line;
    return line.replace(/`([a-z0-9-]+)`<!-- (skill|optional-skill|agent) -->/g,
      (_, key, type) => '`' + resolve(key, type) + '`');
  }).join('\n');
}

export function standalone(root = '.') {
  const resources = JSON.parse(readFileSync(join(root, 'manifests/resources.json'), 'utf8'));
  const skills = definitions(root, 'skills', resources);
  for (const name of Object.keys(resources)) {
    if (!skills.has(name)) throw Error(`Unknown skill in resource list: ${name}`);
  }
  const agents = definitions(root, 'agents');
  const requires = new Map();
  for (const [name, agent] of agents) {
    const contract = parse(agent.tree.get('dependencies.yaml').data.toString());
    const used = { required: new Set(), optional: new Set() };
    references(agent.text, (key, type) => {
      if (type !== 'agent') used[type === 'skill' ? 'required' : 'optional'].add(key);
      return key;
    });
    for (const field of ['required', 'optional']) {
      const deps = contract?.[field];
      if (!Array.isArray(deps) || new Set(deps).size !== deps.length ||
          deps.length !== used[field].size || deps.some(d => !used[field].has(requireName(d)))) {
        throw Error(`Mismatched ${field} skill references in ${name}`);
      }
    }
    for (const dep of contract.required) {
      if (!skills.has(dep) || contract.optional.includes(dep)) throw Error(`Invalid dependency: ${name} -> ${dep}`);
    }
    if (contract.required.length && !agent.meta.tools.split(/,\s*/).includes('Skill')) {
      throw Error(`Missing Skill access in ${name}`);
    }
    requires.set(name, contract.required);
    agent.optional = contract.optional;
  }
  return { skills, agents, requires };
}

export function inventory(root = '.') {
  const manifests = join(root, 'manifests');
  const { skills, agents, requires } = standalone(root);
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
        const { source } = agent;
        if ('requires' in agent) throw Error(`Move dependencies to agents/${source}/dependencies.yaml`);
        if (!agents.has(source) || requires.get(source).some(d => !bundled.has(d))) {
          throw Error(`Unresolved agent or required skill for ${source} in ${file}`);
        }
        agent.requires = requires.get(source);
      }
      return spec;
    });
  return { skills, agents, requires, plugins, marketplace, plugin_schema };
}

function qualify(text, names, plugin) {
  return references(text, (key, type) => {
    if (type === 'optional-skill' && !plugin.optional_skills?.includes(key)) {
      throw Error(`Undeclared optional skill ${key} in ${plugin.name}`);
    }
    if (type === 'agent') {
      if (!plugin.agents.some(a => a.source === key)) throw Error(`Unknown agent: ${key}`);
      return `${plugin.name}:${key}`;
    }
    if (type === 'skill' && !plugin.skills.some(s => s.source === key)) {
      throw Error(`Missing bundled skill: ${key}`);
    }
    return names.get(key) ?? key;
  });
}

function identifiers(spec, plugins) {
  const names = new Map();
  for (const plugin of [spec, ...plugins.filter(p => p !== spec)]) {
    for (const { source, name = source } of plugin.skills) {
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
          data = qualify(data.toString().replace(/^name: .*$/m, header), names, plugin);
          if (plugin_scripts) data = data.replaceAll('${CLAUDE_SKILL_DIR}', '${CLAUDE_PLUGIN_ROOT}');
        }
        add(dest, data, file.mode);
      }
    }
    for (const { source } of plugin.agents) {
      const { entry, text, tree } = agents.get(source);
      add(`${base}/agents/${entry}`, qualify(text, names, plugin), tree.get(entry).mode);
    }
  }
  json('.claude-plugin/marketplace.json', { ...marketplace, plugins: registrations });
  return { output, directories };
}
