import { chmodSync, lstatSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { standalone } from './packages.mjs';

import { parse } from 'yaml';

function checkAgentNames(dir, name, target) {
  const stat = lstatSync(dir, { throwIfNoEntry: false });
  if (!stat) return;
  if (!stat.isDirectory()) throw Error(`Unsafe install directory: ${dir}`);
  for (const item of readdirSync(dir, { withFileTypes: true })) {
    const path = join(dir, item.name);
    if (path === target) continue;
    if (item.isSymbolicLink()) throw Error(`Unsafe agent symlink: ${path}`);
    if (item.isDirectory()) checkAgentNames(path, name, target);
    else if (item.isFile() && /\.md$/i.test(item.name)) {
      const header = readFileSync(path, 'utf8').match(/^\uFEFF?---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
      if (!header) continue;
      const meta = parse(header[1]);
      if (meta?.name === name) throw Error(`Duplicate agent ${name} in ${path}`);
    }
  }
}

// Preflight the whole dependency set before creating any files.
export function install(model, kind, name, dest) {
  if (!['skills', 'agents'].includes(kind) || !model[kind].has(name)) {
    throw Error(`Unknown ${kind}: ${name}`);
  }
  const planned = new Map();
  const skills = kind === 'agents' ? model.requires.get(name) : [name];
  for (const skill of skills) {
    for (const [path, file] of model.skills.get(skill).tree) {
      planned.set(join(dest, 'skills', skill, path), file);
    }
  }
  if (kind === 'agents') {
    const { tree, entry } = model.agents.get(name);
    planned.set(join(dest, 'agents', entry), tree.get(entry));
  }
  const pending = [];
  for (const [target, file] of planned) {
    for (let parent = dirname(target); parent !== dirname(dest); parent = dirname(parent)) {
      const stat = lstatSync(parent, { throwIfNoEntry: false });
      if (stat && !stat.isDirectory()) throw Error(`Unsafe install directory: ${parent}`);
    }
    const current = lstatSync(target, { throwIfNoEntry: false });
    if (!current) pending.push([target, file]);
    else if (!current.isFile() || !file.data.equals(readFileSync(target))
             || Boolean(current.mode & 0o111) !== Boolean(file.mode & 0o111)) {
      throw Error(`Refusing to overwrite ${target}. Reconcile your local copy first.`);
    }
  }
  if (kind === 'agents') {
    const dir = join(dest, 'agents');
    checkAgentNames(dir, name, join(dir, model.agents.get(name).entry));
  }
  for (const [target, { data, mode }] of pending) {
    mkdirSync(dirname(target), { recursive: true });
    writeFileSync(target, data, { flag: 'wx', mode });
    chmodSync(target, mode);
  }
  return pending.length;
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [kind, name] = process.argv.slice(2);
  const dest = resolve(process.env.DEST || join(homedir(), '.claude'));
  const count = install(standalone(), kind, name, dest);
  console.log(`${name}: installed ${count} files into ${dest}`);
}
