import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import {
  chmodSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync,
  readdirSync, rmSync, symlinkSync, writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { test } from 'node:test';
import { catalogs } from './catalog.mjs';
import { install } from './install.mjs';
import { files, inventory, render, references, standalone } from './packages.mjs';

import { checkVersion } from './check-versions.mjs';
import { allowedResources } from './resources.mjs';

const model = standalone();
const read = path => readFileSync(path, 'utf8');

function temporary(t) {
  const path = mkdtempSync(join(tmpdir(), 'package-test-'));
  t.after(() => rmSync(path, { recursive: true, force: true }));
  return path;
}

test('skills: every standalone skill installs with all files and executable bits', t => {
  const dest = temporary(t);
  for (const [name, { tree, text }] of model.skills) {
    install(model, 'skills', name, dest);
    const root = join(dest, 'skills', name);
    assert.deepEqual(files(root), tree);
    for (const match of text.matchAll(/\$\{CLAUDE_SKILL_DIR\}\/([^"]+)/g)) {
      assert.ok(tree.has(match[1]), `${name}: missing ${match[1]}`);
    }
    assert.equal(install(model, 'skills', name, dest), 0);
  }
});

test('agents: agents install only required skills into independent Claude directories', t => {
  for (const [name, agent] of model.agents) {
    const dest = join(temporary(t), '.claude');
    install(model, 'agents', name, dest);
    assert.equal(read(join(dest, 'agents', agent.entry)), agent.text);
    const dir = join(dest, 'skills');
    assert.deepEqual(existsSync(dir) ? readdirSync(dir).sort() : [], [...model.requires.get(name)].sort());
    for (const skill of model.requires.get(name)) {
      assert.deepEqual(files(join(dir, skill)), model.skills.get(skill).tree);
    }
    assert.equal(install(model, 'agents', name, dest), 0);
  }
});

test('agents: conflicts abort installation before writing dependencies', t => {
  const dest = temporary(t);
  mkdirSync(join(dest, 'agents'));
  const target = join(dest, 'agents/go-developer.md');
  writeFileSync(target, 'local edit');
  assert.throws(() => install(model, 'agents', 'go-developer', dest), /Refusing/);
  assert.equal(read(target), 'local edit');
  assert.ok(!existsSync(join(dest, 'skills')));
  assert.throws(() => install(model, 'skills', '../missing', dest), /Unknown/);
  symlinkSync(tmpdir(), join(dest, 'skills'));
  assert.throws(() => install(model, 'skills', 'go-development', dest), /Unsafe/);
});

test('packaging: aliases, tool permissions, command paths and library names survive packaging', () => {
  const model = inventory();
  const { output } = render(model);
  const generated = path => output.get('plugins/' + path).data.toString();
  for (const plugin of model.plugins) {
    for (const { source } of plugin.agents) {
      const { entry, text } = model.agents.get(source);
      const built = generated(`${plugin.name}/agents/${entry}`);
      assert.equal(built.split('\n---\n')[0], text.split('\n---\n')[0]);
      for (const dep of model.requires.get(source)) {
        const { name = dep } = plugin.skills.find(skill => skill.source === dep);
        assert.ok(built.includes(`${plugin.name}:${name}`));
      }
    }
  }
  assert.match(generated('silent-cartographer/skills/x-helm-style/SKILL.md'), /^name: x-helm-style$/m);
  assert.match(generated('argoproj/skills/argo-ui/SKILL.md'), /\(`argo-ui`\)/);
  for (const [alias, script] of [['lint', 'argo-lint'], ['diagnose', 'argo-triage']]) {
    const built = generated(`argoproj/skills/${alias}/SKILL.md`);
    assert.ok(built.includes('${CLAUDE_PLUGIN_ROOT}/scripts/' + script + '.py'));
    assert.ok(built.includes('argument-hint:'));
    assert.equal(generated(`argoproj/scripts/${script}.py`), read(`skills/argo-${alias}/scripts/${script}.py`));
  }
});

test('packaging: build is reproducible and drift rejects edits, missing files, extras and mode changes', t => {
  const cwd = temporary(t);
  for (const dir of ['manifests', 'agents', 'skills', 'plugins']) cpSync(dir, join(cwd, dir), { recursive: true });
  const builder = resolve('scripts/build-plugins.mjs');
  const run = (...args) => execFileSync(process.execPath, [builder, ...args], { cwd, encoding: 'utf8', stdio: 'pipe' });
  run();
  assert.match(run(), /0 updated/);
  const script = join(cwd, 'plugins/go-development/skills/go-development/scripts/verify-go.sh');
  for (const mutate of [() => chmodSync(script, 0o644), () => writeFileSync(script, 'drift'), () => rmSync(script)]) {
    mutate();
    assert.throws(() => run('--check'), /verify-go.sh/);
    run();
    run('--check');
  }
  const extra = script + '.extra';
  writeFileSync(extra, 'unexpected');
  assert.throws(() => run('--check'), /unexpected generated files/);
  rmSync(extra);
});

test('manifests: reject missing bundled dependencies', t => {
  const cwd = temporary(t);
  for (const dir of ['manifests', 'agents', 'skills']) cpSync(dir, join(cwd, dir), { recursive: true });
  const manifest = join(cwd, 'manifests/go-development.yaml');
  writeFileSync(manifest, read(manifest).replace('skills:\n  - source: go-development', 'skills: []'));
  assert.throws(() => inventory(cwd), /Unresolved agent/);
});

test('catalogs: catalogs connect canonical skills and agents to installed invocations', t => {
  const dir = temporary(t);
  const model = inventory();
  catalogs(model, dir);
  const get = key => JSON.parse(read(join(dir, key + '.json')));
  assert.equal(get('catalog').skills.length, model.skills.size);
  assert.equal(get('plugins').plugins.length, model.plugins.length);
  assert.equal(get('agents').agents.length, model.agents.size);
  const argo = get('relationships').plugins.find(p => p.name === 'argoproj');
  assert.ok(argo.skills.some(s => s.source === 'argo-lint' && s.invocation === '/argoproj:lint'));
});

test('agents: renamed and nested duplicates block writes regardless of permissions', t => {
  for (const path of ['other.md', 'team/other.md']) {
    const dest = temporary(t);
    mkdirSync(join(dest, 'agents/team'), { recursive: true });
    writeFileSync(join(dest, 'agents', path), '---\nname: go-developer\ntools: Read\n---\nReview only.');
    assert.throws(() => install(model, 'agents', 'go-developer', dest), /Duplicate agent/);
    assert.ok(!existsSync(join(dest, 'skills')));
    assert.ok(!existsSync(join(dest, 'agents/go-developer.md')));
  }
});

test('agents: required references cannot silently disappear from dependencies', t => {
  const cwd = temporary(t);
  for (const dir of ['manifests', 'agents', 'skills']) cpSync(dir, join(cwd, dir), { recursive: true });
  const file = join(cwd, 'agents/argo-developer/dependencies.yaml');
  writeFileSync(file, read(file).replace(', argo-lint', ''));
  assert.throws(() => standalone(cwd), /Mismatched required/);
});

test('skills: unknown files and unsafe resource declarations fail closed', t => {
  const dir = temporary(t);
  writeFileSync(join(dir, '.env'), 'fixture');
  assert.throws(() => files(dir, allowedResources('sample', {})), /Unexpected resource/);
  for (const path of ['assets/private.key', 'scripts/../token', 'references/.env']) {
    assert.throws(() => allowedResources('sample', { sample: [path] }), /Unsafe/);
  }
});

test('packaging: only marked references outside fences are qualified', () => {
  const marked = '`argo-ui`<!-- skill -->';
  const literal = '\n`argo-ui`\n~~~md\n' + marked + '\n~~~';
  assert.equal(references(marked + literal, key => 'demo:' + key), '`demo:argo-ui`' + literal);
});

test('manifests: changed versions increase numerically', () => {
  checkVersion('demo', '0.10.0', '0.9.9');
  checkVersion('demo', '0.1.0');
  for (const version of ['1.0.0', '0.9.9', '01.0.1']) {
    assert.throws(() => checkVersion('demo', version, '1.0.0'));
  }
});
