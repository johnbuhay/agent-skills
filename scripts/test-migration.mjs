import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { test } from 'node:test';
import { inventory, render } from './packages.mjs';

function fixture(t) {
  const root = mkdtempSync(join(tmpdir(), 'migration-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const put = (key, data) => writeFileSync(join(root, key), data);
  for (const dir of ['source/references', 'manifests', 'agents', 'skills']) {
    mkdirSync(join(root, dir), { recursive: true });
  }
  put('source/SKILL.md', '---\nname: sample\ndescription: Test fixtures\n---\nBody\n');
  put('source/references/example.md', 'private token sentinel');
  put('manifests/resources.json', '{}');
  put('manifests/marketplace.yaml', readFileSync('manifests/marketplace.yaml'));
  function run(command = 'apply', options = {}) {
    const output = execFileSync(process.execPath, [resolve('scripts/skill-import.mjs'), ...(command === 'apply' ? ['import', '--apply'] : command.split(' '))], {
      cwd: root, env: { SOURCE: 'source', PLUGIN: 'sample', AGENT: 'reader', DRY_RUN: '0', ...options },
      stdio: 'pipe',
    });
    return JSON.parse(output);
  }
  return { root, put, run };
}

test('plan, apply, render and repeat without disclosing content', t => {
  const { root, run } = fixture(t);
  const plan = run('import', { DRY_RUN: '0' });
  assert.ok(!JSON.stringify(plan).includes('sentinel'));
  assert.ok(!existsSync(join(root, 'skills/sample')));
  assert.deepEqual(run().changes, plan.changes);
  assert.ok(render(inventory(root)).output.has('plugins/sample/agents/reader.md'));
  assert.deepEqual(run().changes, []);
  assert.deepEqual(run('audit').conflicts, []);
});

test('standalone import preserves adaptations and blocks conflicting batches', t => {
  const { root, run, put } = fixture(t);
  const sync = () => run('apply', { PLUGIN: '', AGENT: '' });
  sync();
  assert.equal(inventory(root).plugins.length, 0);
  const key = 'skills/sample/references/example.md';
  put('source/references/example.md', 'upstream');
  assert.ok(sync().changes.includes(key));
  put(key, 'adapted');
  assert.deepEqual(sync().localModified, ['references/example.md']);
  assert.deepEqual(sync().adapted, ['references/example.md']);
  put(key, 'another adaptation');
  assert.deepEqual(run('audit', { PLUGIN: '', AGENT: '' }).localModified, ['references/example.md']);
  put(key, 'adapted');
  put('source/references/example.md', 'new');
  put('source/references/another.md', 'another');
  assert.throws(sync, error => {
    assert.deepEqual(JSON.parse(error.stdout).conflicts, ['references/example.md']);
    return true;
  });
  assert.equal(readFileSync(join(root, key), 'utf8'), 'adapted');
  assert.ok(!existsSync(join(root, 'skills/sample/references/another.md')));
});

test('invalid paths, resource names and symlinks fail before writes', t => {
  const { root, run, put } = fixture(t);
  assert.throws(() => run('import', { PLUGIN: '../outside' }), /Invalid name/);
  put('source/references/private.key', 'secret');
  assert.throws(() => run(), /Unsafe/);
  symlinkSync('SKILL.md', join(root, 'source/link'));
  assert.throws(() => run(), /Unsupported/);
  assert.ok(!existsSync(join(root, 'skills/sample')));
});

test('unrelated existing agent blocks the whole import', t => {
  const { root, run } = fixture(t);
  mkdirSync(join(root, 'agents/reader'));
  assert.throws(() => run(), /Existing agent/);
  assert.ok(!existsSync(join(root, 'skills/sample')));
});

test('audit distinguishes upstream edits, local adaptations and missing agents', t => {
  const { root, run, put } = fixture(t);
  run();
  const key = 'references/example.md';
  put('source/' + key, 'upstream');
  assert.deepEqual(run('audit').upstream, [key]);
  put('skills/sample/' + key, 'local');
  assert.throws(() => run('audit'), e => JSON.parse(e.stdout).conflicts.includes(key));
  rmSync(join(root, 'agents/reader/reader.md'));
  assert.throws(() => run(), e => JSON.parse(e.stdout).conflicts.includes('agents/reader/reader.md'));
});

test('explicit deletion reconciles resource and baseline, preserving adapted files', t => {
  const { root, run, put } = fixture(t);
  run();
  const key = 'references/example.md';
  rmSync(join(root, 'source', key));
  assert.throws(() => run('audit'), e => JSON.parse(e.stdout).removed.includes(key));
  put('skills/sample/' + key, 'local');
  assert.throws(() => run('import --accept-deletes --apply'), e => JSON.parse(e.stdout).conflicts.includes(key));
  put('skills/sample/' + key, 'private token sentinel');
  run('import --accept-deletes --apply');
  assert.ok(!existsSync(join(root, 'skills/sample', key)));
  assert.deepEqual(run().changes, []);
  render(inventory(root));
});

test('failed staged validation leaves no canonical files', t => {
  const { root, run, put } = fixture(t);
  put('source/SKILL.md', '---\nname: sample\ndescription: Test\n---\n');
  assert.throws(() => run(), /Invalid standalone/);
  assert.ok(!existsSync(join(root, 'skills/sample')));
});

test('interruption rolls back new files and replaced resources before retry', t => {
  const { root, run } = fixture(t);
  const modules = resolve('scripts/migration');
  const script = `
    import { apply } from '${modules}/apply.mjs';
    import { planImport } from '${modules}/plan.mjs';
    const { writes } = planImport('source', {agent:'reader',plugin:'sample'});
    apply(writes, i => { if (i === writes.length - 1) throw Error('interrupt'); });`;
  assert.throws(() => execFileSync(process.execPath, ['--input-type=module', '-e', script],
    { cwd: root, stdio: 'pipe' }), /interrupt/);
  assert.equal(readFileSync(join(root, 'manifests/resources.json'), 'utf8'), '{}');
  assert.ok(!existsSync(join(root, 'skills/sample')));
  run();
  assert.deepEqual(run().changes, []);
});

test('inspector limits depth, diagnostics and supports metadata only', t => {
  const { root, run, put } = fixture(t);
  put('source/references/example.md', 'secret\n'.repeat(200));
  assert.equal(run('inspect').files[1].sensitive.length, 12);
  assert.equal(run('inspect --metadata-only').files[1].sensitive, undefined);
  mkdirSync(join(root, 'source', 'deep/'.repeat(17)), { recursive: true });
  assert.throws(() => run('inspect'), /Inventory limit/);
});

test('staged entry and nested links block deletion before any receipt or file changes', t => {
  for (const nested of [false, true]) {
    const { root, run, put } = fixture(t);
    const read = key => readFileSync(join(root, key), 'utf8');
    const body = nested ? '[Guide](references/guide.md)' : '[Example](references/example.md#usage)';
    put('source/SKILL.md', read('source/SKILL.md') + body);
    if (nested) put('source/references/guide.md', '[Example](example.md)');
    run();
    const receipt = 'manifests/imports/sample.json';
    const before = read(receipt);
    rmSync(join(root, 'source/references/example.md'));
    assert.throws(() => run('import --accept-deletes --apply'), /missing linked file/);
    assert.equal(read(receipt), before);
    assert.equal(read('skills/sample/references/example.md'), 'private token sentinel');
    if (nested) put('source/references/guide.md', 'Updated');
    else put('source/SKILL.md', read('source/SKILL.md').replace(body, 'Updated'));
    run('import --accept-deletes --apply');
    assert.deepEqual(run('audit').removed, []);
  }
});
