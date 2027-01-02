import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { parseArgs } from 'node:util';
import { apply } from './migration/apply.mjs';
import { planImport } from './migration/plan.mjs';
import { inspect, summary } from '../skills/skill-migration/scripts/inspect.mjs';

const start = performance.now();
const { SOURCE, PLUGIN, AGENT } = process.env;
const { positionals, values } = parseArgs({
  allowPositionals: true, options: {
    apply: { type: 'boolean' }, 'accept-deletes': { type: 'boolean' }, 'metadata-only': { type: 'boolean' },
  },
});
const [command] = positionals;
if (positionals.length !== 1 || !['inspect', 'import', 'audit', 'doctor'].includes(command)) {
  throw Error('Choose inspect, import, audit or doctor');
}
if (command === 'doctor') {
  for (const file of ['scripts/skill-import.mjs', 'scripts/packages.mjs', 'scripts/build-plugins.mjs',
    'manifests/marketplace.yaml', 'manifests/resources.json', 'package-lock.json', 'node_modules/yaml/package.json']) {
    if (!existsSync(file)) throw Error('Missing ' + file + '. Run npm ci --ignore-scripts in agent-skills.');
  }
  const read = path => JSON.parse(readFileSync(path, 'utf8'));
  if (Number(process.versions.node.split('.')[0]) < 22 ||
      read('package-lock.json').packages['node_modules/yaml'].version !== read('node_modules/yaml/package.json').version) {
    throw Error('Expected Node 22+ and locked npm dependencies');
  }
  const { inventory, render } = await import('./packages.mjs');
  const { loadReceipt } = await import('./migration/receipt.mjs');
  const model = inventory();
  render(model);
  const receipts = 'manifests/imports';
  for (const file of existsSync(receipts) ? readdirSync(receipts) : []) {
    if (!file.endsWith('.json')) continue;
    const name = file.slice(0, -5);
    const { agent, plugin } = loadReceipt(receipts + '/' + file, name);
    const spec = model.plugins.find(p => p.name === plugin);
    if (!model.skills.has(name) || (agent && !model.requires.get(agent)?.includes(name)) ||
        (plugin && (!spec?.skills.some(s => s.source === name) ||
                    (agent && !spec.agents.some(a => a.source === agent))))) {
      throw Error('Missing receipt component for ' + name);
    }
  }
  console.log('Ready for receipt schema 1 with Node ' + process.version);
} else {
  if (!SOURCE) throw Error('Set SOURCE');
  const commit = command === 'import' && values.apply === true;
  const { report, writes } = command === 'inspect'
    ? { report: summary(inspect(SOURCE, { metadataOnly: values['metadata-only'] })) }
    : planImport(SOURCE, { plugin: PLUGIN, agent: AGENT, audit: command === 'audit',
      acceptDeletes: command === 'import' && values['accept-deletes'] });
  if (report.conflicts?.length) process.exitCode = 1;
  else if (commit) report.validation_ms = apply(writes);
  console.log(JSON.stringify({ command, applied: commit && !process.exitCode, ...report,
    elapsed_ms: performance.now() - start, peak_rss_kib: process.resourceUsage().maxRSS }));
}
