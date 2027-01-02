import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import {
  chmodSync, cpSync, lstatSync, mkdirSync, mkdtempSync, readFileSync, renameSync,
  rmSync, rmdirSync, unlinkSync, writeFileSync,
} from 'node:fs';
import { dirname, join } from 'node:path';
import { inventory, render } from '../packages.mjs';

export function stat(path) {
  const info = lstatSync(path, { throwIfNoEntry: false });
  if (info?.isSymbolicLink()) throw Error('Unsafe link: ' + path);
  return info;
}

export function checkPath(path) {
  for (let dir = dirname(path); dir !== '.'; dir = dirname(dir)) {
    const info = stat(dir);
    if (info && !info.isDirectory()) throw Error('Unsafe directory: ' + dir);
  }
  const info = stat(path);
  if (info && (!info.isFile() || info.nlink !== 1)) throw Error('Unsafe target: ' + path);
  return info;
}

export function apply(writes, beforeWrite = () => {}) {
  if (!writes.length) return 0;
  let validationMs;
  if (stat('.migrations') && !stat('.migrations').isDirectory()) throw Error('Invalid staging root');
  mkdirSync('.migrations', { recursive: true });
  const dir = mkdtempSync('.migrations/transaction-');
  const stage = join(dir, 'stage');
  const completed = [];
  const created = new Set();
  let keep = false;
  try {
    for (const folder of ['skills', 'agents', 'manifests']) {
      if (stat(folder)) cpSync(folder, join(stage, folder), { recursive: true });
      else mkdirSync(join(stage, folder), { recursive: true });
    }
    for (const { path, data, mode } of writes) {
      const target = join(stage, path);
      mkdirSync(dirname(target), { recursive: true });
      if (data === null) unlinkSync(target);
      else {
        writeFileSync(target, data);
        chmodSync(target, mode);
      }
    }
    const start = performance.now();
    const model = inventory(stage);
    render(model);
    const validator = fileURLToPath(new URL('../skill_links.py', import.meta.url));
    execFileSync('python3', ['-I', '-B', validator,
      ...Array.from(model.skills.keys(), name => join(stage, 'skills', name))], { stdio: 'pipe' });
    validationMs = performance.now() - start;
    for (const [i, { path, data, previous, previousMode }] of writes.entries()) {
      beforeWrite(i);
      const info = checkPath(path);
      if (info ? !previous?.equals(readFileSync(path)) || previousMode !== info.mode : previous) {
        throw Error('Destination changed: ' + path);
      }
      for (let d = dirname(path); d !== '.' && !stat(d); d = dirname(d)) created.add(d);
      mkdirSync(dirname(path), { recursive: true });
      const backup = join(dir, 'backup', path);
      if (info) {
        mkdirSync(dirname(backup), { recursive: true });
        writeFileSync(backup, previous);
        chmodSync(backup, previousMode & 0o777);
      }
      if (data === null) unlinkSync(path);
      else renameSync(join(stage, path), path);
      completed.push({ path, backup: info && backup });
      writeFileSync(join(dir, 'journal.json'), JSON.stringify(completed));
    }
  } catch (error) {
    try {
      for (const { path, backup } of completed.reverse()) {
        if (backup) renameSync(backup, path);
        else unlinkSync(path);
      }
      for (const d of [...created].sort((a, b) => b.length - a.length)) rmdirSync(d);
    } catch (rollback) {
      keep = true;
      throw new AggregateError([error, rollback], 'Inspect recovery files in ' + dir);
    }
    throw error;
  } finally {
    if (!keep) rmSync(dir, { force: true, recursive: true });
  }
  return validationMs;
}
