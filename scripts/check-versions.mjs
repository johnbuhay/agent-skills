import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { inventory } from './packages.mjs';

export function checkVersion(name, current, previous) {
  const parts = value => {
    if (!/^(0|[1-9]\d*)(\.(0|[1-9]\d*)){2}$/.test(value)) throw Error(`Invalid version: ${value}`);
    return value.split('.').map(BigInt);
  };
  const next = parts(current);
  if (previous === undefined) return;
  const old = parts(previous);
  const change = next.findIndex((v, i) => v !== old[i]);
  if (change < 0 || next[change] < old[change]) {
    throw Error(`Bump ${name} above ${previous} for changed plugin files`);
  }
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const git = (...args) => execFileSync('git', args, { encoding: 'utf8' });
  const base = process.env.PLUGIN_BASE || git('merge-base', 'origin/main', 'HEAD').trim();
  const changed = new Set([
    ...git('diff', '--name-only', '--no-renames', '-z', base, '--', 'plugins').split('\0'),
    ...git('ls-files', '--others', '--exclude-standard', '-z', '--', 'plugins').split('\0'),
  ].map(path => path.split('/')[1]));
  for (const { name, version } of inventory().plugins) {
    const file = `plugins/${name}/.claude-plugin/plugin.json`;
    const previous = changed.has(name) && git('ls-tree', base, '--', file)
      ? JSON.parse(git('show', base + ':' + file)).version : undefined;
    checkVersion(name, version, previous);
  }
}
