#!/usr/bin/env node

// source: https://github.com/vercel-labs/agent-skills/blob/main/scripts/build-discovery-index.mjs
// license (MIT): https://github.com/vercel-labs/agent-skills/blob/main/README.md#license

import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import {
  mkdirSync,
  rmSync,
  writeFileSync,
} from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';
import { allowedResources, checkResources } from './resources.mjs';
import { releaseCatalogs } from './catalog.mjs';

const schema = 'https://schemas.agentskills.io/discovery/0.2.0/schema.json';
const baseUrl = process.argv[2];
const outputDirectory = 'dist';
// Deployed to GitHub Pages: browsers cannot read release assets (no CORS
// headers), so the skills site loads this catalog instead.
const siteDirectory = 'site';
// SKILL.md links are pinned to the commit being built, so they match the release.
const commit = execFileSync('git', ['rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
const rawRoot = `https://raw.githubusercontent.com/${process.env.GITHUB_REPOSITORY || 'johnbuhay/agent-skills'}/${commit}`;
const rawBaseUrl = `${rawRoot}/skills`;
const archiveEnvironment = {
  ...process.env,
  GIT_AUTHOR_DATE: '2000-01-01T00:00:00Z',
  GIT_AUTHOR_EMAIL: 'agent-skills@vercel.com',
  GIT_AUTHOR_NAME: 'Agent Skills',
  GIT_COMMITTER_DATE: '2000-01-01T00:00:00Z',
  GIT_COMMITTER_EMAIL: 'agent-skills@vercel.com',
  GIT_COMMITTER_NAME: 'Agent Skills',
};

if (!baseUrl) {
  throw new Error(
    'Usage: node scripts/build-discovery-index.mjs <artifact-base-url>',
  );
}

const readMetadata = (directory) => {
  const path = `skills/${directory}/SKILL.md`;
  const source = execFileSync('git', ['show', `${commit}:${path}`], {
    encoding: 'utf8',
  });
  const frontmatter = source.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1];
  if (!frontmatter) throw new Error(`Missing frontmatter in ${path}`);

  let metadata;
  try {
    metadata = parse(frontmatter);
  } catch (error) {
    throw new Error(`Invalid frontmatter in ${path}`, { cause: error });
  }

  if (!metadata || typeof metadata !== 'object') {
    throw new Error(`Invalid frontmatter in ${path}`);
  }

  const { name, description } = metadata;
  if (typeof name !== 'string' || typeof description !== 'string') {
    throw new Error(`Missing name or description in ${path}`);
  }

  if (
    name.length === 0 ||
    name.length > 64 ||
    !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(name) ||
    !description ||
    description.length > 1024
  ) {
    throw new Error(`Invalid name or description in ${path}`);
  }

  // Optional values for the skills directory. Not part of the discovery index.
  const { short_description: shortDescription, category } = metadata.metadata ?? {};
  for (const [key, value] of Object.entries({ short_description: shortDescription, category })) {
    if (value !== undefined && typeof value !== 'string') {
      throw new Error(`metadata.${key} must be a string in ${path}`);
    }
  }

  return { name, description, shortDescription, category };
};

const createArchive = (directory) => {
  const tree = execFileSync(
    'git',
    ['rev-parse', `${commit}:skills/${directory}`],
    { encoding: 'utf8' },
  ).trim();
  const archiveCommit = execFileSync('git', ['commit-tree', tree], {
    encoding: 'utf8',
    env: archiveEnvironment,
    input: 'Agent Skills archive\n',
  }).trim();
  const tar = execFileSync('git', ['archive', '--format=tar', archiveCommit]);
  return execFileSync('gzip', ['-n', '-9', '-c'], { input: tar });
};

const createArtifact = (directory) => {
  const entries = execFileSync(
    'git',
    ['ls-tree', '-r', `${commit}:skills/${directory}`],
    { encoding: 'utf8' },
  )
    .trim()
    .split('\n');
  if (entries.some((entry) => !/^100(?:644|755) blob /.test(entry))) {
    throw new Error(`Unsupported archive entry in skills/${directory}`);
  }

  const files = entries.map((entry) => entry.slice(entry.indexOf('\t') + 1));

  if (files.length === 1 && files[0] === 'SKILL.md') {
    return {
      content: execFileSync('git', [
        'show',
        `${commit}:skills/${directory}/SKILL.md`,
      ]),
      extension: 'md',
      type: 'skill-md',
    };
  }

  return {
    content: createArchive(directory),
    extension: 'tar.gz',
    type: 'archive',
  };
};

// Validate the committed tree before replacing any release artifacts.
const resources = JSON.parse(execFileSync('git', ['show', commit + ':manifests/resources.json']));
const paths = execFileSync('git', ['ls-tree', '-rz', '--name-only', commit + ':skills'], { encoding: 'utf8' });
const groups = new Map();
for (const path of paths.split('\0').filter(Boolean)) {
  const [name, ...parts] = path.split('/');
  if (!groups.has(name)) groups.set(name, new Set());
  groups.get(name).add(parts.join('/'));
}
for (const [name, files] of groups) checkResources(name, files, allowedResources(name, resources));

rmSync(outputDirectory, { force: true, recursive: true });
mkdirSync(outputDirectory);
rmSync(siteDirectory, { force: true, recursive: true });
mkdirSync(siteDirectory);

const markdownUrls = new Map();
const shortDescriptions = new Map();
const categories = new Map();

const directories = execFileSync(
  'git',
  ['ls-tree', '-d', '--name-only', `${commit}:skills`],
  { encoding: 'utf8' },
)
  .trim()
  .split('\n');

const skills = directories
  .map((directory) => {
    const { shortDescription, category, ...metadata } = readMetadata(directory);
    shortDescriptions.set(metadata.name, shortDescription);
    categories.set(metadata.name, category);
    const artifact = createArtifact(directory);
    const filename = `${metadata.name}.${artifact.extension}`;
    writeFileSync(join(outputDirectory, filename), artifact.content);
    markdownUrls.set(metadata.name, `${rawBaseUrl}/${directory}/SKILL.md`);

    return {
      ...metadata,
      type: artifact.type,
      url: `${baseUrl.replace(/\/$/, '')}/${filename}`,
      digest: `sha256:${createHash('sha256')
        .update(artifact.content)
        .digest('hex')}`,
    };
  })
  .sort((a, b) => a.name.localeCompare(b.name));

if (new Set(skills.map(({ name }) => name)).size !== skills.length) {
  throw new Error('Skill names must be unique');
}

writeFileSync(
  join(outputDirectory, 'index.json'),
  `${JSON.stringify({ $schema: schema, skills }, null, 2)}\n`,
);

writeFileSync(
  join(siteDirectory, 'catalog.json'),
  `${JSON.stringify({ skills: skills.map((skill) => ({ ...skill, markdownUrl: markdownUrls.get(skill.name), shortDescription: shortDescriptions.get(skill.name), category: categories.get(skill.name) })) })}\n`,
);

releaseCatalogs(commit, siteDirectory, rawRoot);

console.log(`Published ${skills.length} skills to ${outputDirectory}`);
