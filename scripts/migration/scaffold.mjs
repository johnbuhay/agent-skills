import { stringify } from 'yaml';
import { stat } from './apply.mjs';

export function scaffold(plan, name, meta, agent, plugin) {
  if (agent) {
    if (stat('agents/' + agent)) throw Error('Existing agent');
    const base = 'agents/' + agent + '/';
    plan(base + 'dependencies.yaml', stringify({ required: [name], optional: [] }));
    plan(base + agent + '.md', '---\n' + stringify({
      name: agent, description: 'Review ' + name + ' tasks against project conventions.',
      tools: 'Read, Grep, Glob, Skill',
    }) + '---\n\nLoad `' + name + '`<!-- skill --> with Skill. Stay read-only. Report evidence, impact and fixes.\n');
  }
  if (plugin) {
    if (stat('plugins/' + plugin)) throw Error('Existing plugin');
    plan('manifests/' + plugin + '.yaml', stringify({
      name: plugin, version: '0.1.0', category: 'development', description: meta.description,
      keywords: name.split('-'), skills: [{ source: name }], agents: agent ? [{ source: agent }] : [],
    }));
    plan('plugins/' + plugin + '/README.md', '# ' + plugin + '\n\nUse `/' + plugin + ':' + name + '`.\n');
  }
}
