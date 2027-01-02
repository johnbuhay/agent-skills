import { execFileSync } from 'node:child_process';
import { copyFileSync, mkdirSync, readFileSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

if (!process.env.SOURCE) throw Error('Set SOURCE to the skill directory');
const env = { ...process.env, SOURCE: resolve(process.env.SOURCE) };
const cli = resolve('scripts/skill-import.mjs');
const samples = [];
for (let i = 0; i < 5; i++) {
  const cwd = mkdtempSync(join(tmpdir(), 'import-benchmark-'));
  try {
    mkdirSync(join(cwd, 'manifests'));
    copyFileSync('manifests/marketplace.yaml', join(cwd, 'manifests/marketplace.yaml'));
    writeFileSync(join(cwd, 'manifests/resources.json'), '{}');
    function measure(command) {
      const start = performance.now();
      const output = execFileSync(process.execPath, [cli, command, ...(command === 'import' ? ['--apply'] : [])], { cwd, env });
      return { ms: performance.now() - start, bytes: output.length, result: JSON.parse(output) };
    }
    const scan = measure('inspect');
    const first = measure('import');
    const repeat = measure('import');
    const audit = measure('audit');
    if (repeat.result.changes.length || audit.result.adapted.length) throw Error('Non-reproducible import');
    const validation = { ms: first.result.validation_ms };
    const migration = { ms: first.ms - validation.ms };
    samples.push({ scan, first, repeat, audit, validation, migration });
  } finally {
    rmSync(cwd, { force: true, recursive: true });
  }
}
function times(percentile) {
  return Object.fromEntries(Object.keys(samples[0]).map(key => {
    const sorted = samples.map(row => row[key].ms).sort((a, b) => a - b);
    return [key, Number(sorted[Math.ceil(sorted.length * percentile) - 1].toFixed(2))];
  }));
}
const { scan, first, repeat } = samples[0];
const usage = process.env.USAGE_FILE ? JSON.parse(readFileSync(process.env.USAGE_FILE, 'utf8')) : {};
if (process.env.USAGE_FILE && usage.workload !== first.result.workload) throw Error('Workload mismatch');
const metrics = ['input_tokens', 'output_tokens', 'cached_tokens', 'billed_usd', 'requests',
  'validation_failures', 'review_findings', 'retries', 'coverage_percent', 'total_elapsed_ms'];
const telemetry = Object.fromEntries(metrics.map(key => {
  const n = usage[key] ?? null;
  if (n !== null && (!Number.isFinite(n) || n < 0)) throw Error('Invalid ' + key);
  return [key, n];
}));
const git = (...args) => execFileSync('git', args, { encoding: 'utf8' }).trim();
const median = times(0.5);
const context = {
  workload: first.result.workload, node: process.version, platform: process.platform, arch: process.arch,
  schema: 1, plugin: env.PLUGIN ?? '', agent: env.AGENT ?? '',
  cache_policy: 'fresh CLI per step, shared OS cache, no flush',
};
let comparison = null;
if (process.env.BASELINE_FILE) {
  const base = JSON.parse(readFileSync(process.env.BASELINE_FILE, 'utf8'));
  for (const [key, value] of Object.entries(context)) {
    if (base[key] !== value) throw Error('Incompatible baseline: ' + key);
  }
  comparison = { commit: base.commit, dirty: base.dirty, median_change_percent: {} };
  for (const [key, value] of Object.entries(median)) {
    const old = base.median_ms[key];
    comparison.median_change_percent[key] = old > 0 ? Number((100 * (value / old - 1)).toFixed(2)) : null;
  }
}
console.log(JSON.stringify({
  skill: first.result.name, ...context, runs: samples.length,
  commit: git('rev-parse', 'HEAD'), dirty: Boolean(git('status', '--porcelain')),
  phases: { first: 'cold destination', repeat: 'warm destination' }, comparison,
  model: usage.model ?? null,
  source_files: scan.result.files.length, source_bytes: scan.result.bytes, inspection_bytes: scan.bytes,
  first_writes: first.result.changes.length, repeat_writes: repeat.result.changes.length,
  peak_rss_kib: Math.max(...samples.flatMap(row => Object.values(row).map(s => s.result?.peak_rss_kib ?? 0))),
  median_ms: median, p95_ms: times(0.95), ...telemetry,
}, null, 2));
