import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { inventory } from './packages.mjs';

export function catalogs(model, output, raw = '') {
  const { skills, agents, plugins, marketplace, requires } = model;
  mkdirSync(output, { recursive: true });
  function write(name, content) {
    writeFileSync(join(output, name + '.json'), JSON.stringify(content, null, 2) + '\n');
  }
  // Release catalog.json comes from the standard discovery builder with
  // archive URLs and digests. Preview links point into the checkout.
  if (!raw) {
    write('catalog', { skills: [...skills.values()].map(({ meta }) => ({
      name: meta.name, description: meta.description, markdownUrl: `../skills/${meta.name}/SKILL.md`,
      shortDescription: meta.metadata?.short_description, category: meta.metadata?.category,
    })) });
  }
  write('agents', { agents: [...agents].map(([name, { entry, meta }]) => ({
    name, description: meta.description, tools: meta.tools,
    markdownUrl: `${raw || '..'}/agents/${name}/${entry}`, requires: requires.get(name), optionalSkills: agents.get(name).optional,
  })) });
  write('plugins', { marketplace: marketplace.name, plugins: plugins.map(
    ({ name, version, category, description, keywords }) => ({
      name, version, category, description, keywords,
      markdownUrl: `${raw || '..'}/plugins/${name}/README.md`,
      install: `/plugin install ${name}@${marketplace.name}`,
    }),
  ) });
  write('relationships', { plugins: plugins.map(plugin => ({
    name: plugin.name,
    skills: plugin.skills.map(({ source, name = source }) => ({
      source, invocation: `/${plugin.name}:${name}`,
    })),
    agents: plugin.agents.map(({ source, requires }) => ({
      source, invocation: `${plugin.name}:${source}`, requires,
    })),
    optionalSkills: plugin.optional_skills ?? [],
  })) });
}

// Read the same immutable tree as the skill archives, even in a dirty checkout.
export function releaseCatalogs(commit, output, raw) {
  const dir = mkdtempSync(join(tmpdir(), 'agent-catalog-'));
  try {
    const input = execFileSync('git', ['archive', commit, 'agents', 'skills', 'manifests'],
      { maxBuffer: 64 * 1024 * 1024 });
    execFileSync('tar', ['-xf', '-', '-C', dir], { input });
    catalogs(inventory(dir), output, raw);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  catalogs(inventory(), 'site-preview');
  console.log('Working-tree catalogs written to site-preview/');
}
