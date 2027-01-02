import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';
import { inspect, summary } from '../../skills/skill-migration/scripts/inspect.mjs';
import { allowedResources } from '../resources.mjs';
import { checkPath, stat } from './apply.mjs';
import { compare } from './compare.mjs';
import { loadReceipt, receipt, slug } from './receipt.mjs';
import { scaffold } from './scaffold.mjs';

const json = value => JSON.stringify(value, null, 2) + '\n';

export function planImport(source, options = {}) {
  const files = inspect(source);
  const header = readFileSync(join(source, 'SKILL.md'), 'utf8').match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  const meta = header && parse(header[1]);
  const name = slug(meta?.name);
  if (typeof meta.description !== 'string' || !meta.description.trim()) throw Error('Missing description');
  const root = 'skills/' + name;
  const registry = 'manifests/resources.json';
  const record = 'manifests/imports/' + name + '.json';
  const prior = checkPath(record) && loadReceipt(record, name);
  const plugin = options.plugin ?? prior?.plugin ?? '';
  const agent = options.agent ?? prior?.agent ?? '';
  if (plugin) slug(plugin);
  if (agent) slug(agent);
  if (prior && (agent !== prior.agent || plugin !== prior.plugin)) throw Error('Import options changed');
  checkPath(registry);
  checkPath(root + '/SKILL.md');
  const resources = JSON.parse(readFileSync(registry, 'utf8'));
  const current = stat(root) ? inspect(root, { metadataOnly: true }) : new Map();
  if (!prior && (current.size || Object.hasOwn(resources, name)) && !options.audit) {
    throw Error('Existing skill without import receipt. Use audit.');
  }
  const hashes = Object.fromEntries(Array.from(files, ([key, f]) => [key, f.digest]));
  const workload = createHash('sha256').update(json(hashes)).digest('hex');
  allowedResources(name, { [name]: Object.keys(hashes).filter(k => k !== 'SKILL.md') });
  for (const key of prior?.exclusions ?? []) delete hashes[key];
  const report = { name, workload, ...summary(files), ...compare(hashes, current, prior, options.acceptDeletes) };
  if (options.audit && !current.size) report.conflicts.push(root);
  if (prior) {
    const required = [root + '/SKILL.md'];
    if (agent) required.push(`agents/${agent}/${agent}.md`, `agents/${agent}/dependencies.yaml`);
    if (plugin) required.push(`manifests/${plugin}.yaml`, `plugins/${plugin}/README.md`);
    for (const path of required) if (!checkPath(path)) report.conflicts.push(path);
  }
  const writes = [];
  if (options.audit || report.conflicts.length) return { report, writes };
  function plan(path, data, mode = 0o644, replace = false) {
    const info = checkPath(path);
    if (info && !replace) throw Error('Conflict: ' + path);
    const previous = info && readFileSync(path);
    writes.push({ path, data, mode, previous, previousMode: info?.mode });
    report.changes.push(path);
  }
  const mapping = { ...prior?.mapping };
  const approved = new Set(resources[name] ?? []);
  for (const key of report.upstream) {
    const target = mapping[key] ?? key;
    const file = files.get(key);
    const data = readFileSync(join(source, key));
    if (createHash('sha256').update(String(file.mode)).update(data).digest('hex') !== file.digest) {
      throw Error('Source changed during import');
    }
    plan(join(root, target), data, file.mode, current.has(target));
    current.set(target, file);
    if (target !== 'SKILL.md') approved.add(target);
  }
  for (const key of report.removed) {
    const target = mapping[key] ?? key;
    if (current.has(target)) plan(join(root, target), null, 0, true);
    current.delete(target);
    approved.delete(target);
    delete mapping[key];
  }
  const support = [...approved].sort();
  allowedResources(name, { [name]: support });
  if (json(resources[name] ?? []) !== json(support)) {
    resources[name] = support;
    plan(registry, json(resources), 0o644, true);
  }
  if (!prior) scaffold(plan, name, meta, agent, plugin);
  const next = receipt(name, plugin, agent, hashes, current, mapping, prior?.exclusions);
  if (json(next) !== json(prior)) plan(record, json(next), 0o644, Boolean(prior));
  return { report, writes };
}
