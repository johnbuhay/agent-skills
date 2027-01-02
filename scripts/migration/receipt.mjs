import { readFileSync } from 'node:fs';
import { allowedResources } from '../resources.mjs';

export function slug(name) {
  if (typeof name !== 'string' || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) throw Error('Invalid name');
  return name;
}

export function loadReceipt(path, name) {
  const prior = JSON.parse(readFileSync(path, 'utf8'));
  if (prior.schema !== 1 || prior.name !== name || !prior.hashes?.['SKILL.md'] ||
      Object.hasOwn(prior.mapping, 'SKILL.md')) throw Error('Invalid receipt');
  for (const snapshot of [prior.hashes, prior.imported]) {
    if (!snapshot?.['SKILL.md'] || Object.values(snapshot).some(h => !/^[a-f0-9]{64}$/.test(h))) {
      throw Error('Invalid receipt digest');
    }
    allowedResources(name, { [name]: Object.keys(snapshot).filter(k => k !== 'SKILL.md') });
  }
  if (!Array.isArray(prior.exclusions) || !Array.isArray(prior.adaptations) ||
      Object.keys(prior.mapping).some(key => !Object.hasOwn(prior.hashes, key))) {
    throw Error('Invalid receipt mapping');
  }
  if (prior.agent !== '') slug(prior.agent);
  if (prior.plugin !== '') slug(prior.plugin);
  for (const list of [Object.keys(prior.mapping), Object.values(prior.mapping), prior.exclusions]) {
    allowedResources(name, { [name]: list });
  }
  return prior;
}

export function receipt(name, plugin, agent, hashes, current, mapping = {}, exclusions = []) {
  const imported = Object.fromEntries(Array.from(current, ([key, f]) => [key, f.digest]));
  const adaptations = Object.keys(hashes).filter(key => imported[mapping[key] ?? key] !== hashes[key]);
  return { schema: 1, name, plugin, agent, hashes, imported, mapping, adaptations, exclusions };
}
