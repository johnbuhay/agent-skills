import { chmodSync, existsSync, lstatSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { files, inventory, render } from './packages.mjs';

const check = process.argv[2] === '--check';
if (process.argv.length !== (check ? 3 : 2)) throw Error('Usage: build-plugins.mjs [--check]');
const model = inventory();
const { output, directories } = render(model);
const stale = [];
for (const name of readdirSync('plugins')) {
  if (!name.startsWith('.') && !model.plugins.some(p => p.name === name)) stale.push(`plugins/${name}`);
}
for (const dir of directories) {
  if (!existsSync(dir)) continue;
  for (const path of files(dir).keys()) {
    if (!output.has(`${dir}/${path}`)) stale.push(`${dir}/${path}`);
  }
}
if (stale.length) throw Error(`Inspect unexpected generated files before removal:\n${stale.join('\n')}`);

const changes = [];
for (const [path, { data, mode }] of output) {
  for (let p = path; p !== '.'; p = dirname(p)) {
    if (lstatSync(p, { throwIfNoEntry: false })?.isSymbolicLink()) throw Error(`Symlink: ${p}`);
  }
  if (existsSync(path) && data.equals(readFileSync(path))
      && Boolean(lstatSync(path).mode & 0o111) === Boolean(mode & 0o111)) continue;
  changes.push(path);
  if (!check) {
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, data);
    chmodSync(path, mode);
  }
}
if (check && changes.length) {
  console.error(`Run make build-plugins to refresh:\n${changes.join('\n')}`);
  process.exitCode = 1;
} else {
  console.log(`${model.plugins.length} plugins, ${output.size} generated files, ${changes.length} updated`);
}
