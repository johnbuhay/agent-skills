import { createHash } from 'node:crypto';
import { closeSync, lstatSync, openSync, readdirSync, readSync, realpathSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const signals = {
  local: /\/(?:Users|home)\/|~\/|this workspace|workspace scripts|scripts\/|keychain|\.claude\//i,
  dependency: /`[^`]+` skill|CLAUDE_PLUGIN_ROOT|<!-- (optional-)?skill -->/,
  sensitive: /password|cookie|token|secret|credential|private key/i,
};

function scan(full, mode, metadataOnly) {
  const hash = createHash('sha256').update(String(mode));
  const fd = openSync(full, 'r');
  const chunks = [];
  const buffer = Buffer.alloc(65536);
  let bytes = 0;
  try {
    for (let n; (n = readSync(fd, buffer));) {
      bytes += n;
      if (bytes > 8 * 1024 ** 2) throw Error('Resource too large');
      hash.update(buffer.subarray(0, n));
      if (!metadataOnly) chunks.push(Buffer.from(buffer.subarray(0, n)));
    }
  } finally {
    closeSync(fd);
  }
  const flags = {};
  if (!metadataOnly) {
    const data = Buffer.concat(chunks);
    if (data.includes(0)) flags.binary = true;
    else {
      let i = 0;
      for (const match of data.toString().matchAll(/^[^\n]*/gm)) {
        i++;
        for (const [label, pattern] of Object.entries(signals)) {
          if (!pattern.test(match[0])) continue;
          const hits = flags[label] ??= [];
          if (hits.length < 12) hits.push(i);
          else flags.truncated = true;
        }
      }
    }
  }
  return { bytes, flags, mode, digest: hash.digest('hex') };
}

export function inspect(dir, { metadataOnly = false } = {}) {
  const entries = new Map();
  let total = 0;
  let visited = 0;
  function visit(path, depth) {
    if (++visited > 1024 || depth > 16 || path.length > 512) throw Error('Inventory limit exceeded');
    const full = join(dir, path);
    const stat = lstatSync(full);
    if (stat.isDirectory()) {
      for (const child of readdirSync(full).sort()) visit(join(path, child), depth + 1);
      return;
    }
    total += stat.size;
    if (!stat.isFile() || stat.nlink !== 1 || stat.size > 8 * 1024 ** 2 || total > 64 * 1024 ** 2) {
      throw Error('Unsupported file, link or inventory size: ' + path);
    }
    entries.set(path, scan(full, stat.mode & 0o111 ? 0o755 : 0o644, metadataOnly));
  }
  visit('', 0);
  if (!entries.has('SKILL.md')) throw Error('Missing SKILL.md');
  return entries;
}

export function summary(entries) {
  return {
    bytes: [...entries.values()].reduce((total, file) => total + file.bytes, 0),
    files: Array.from(entries, ([path, file]) => ({
      path, bytes: file.bytes, executable: file.mode === 0o755, ...file.flags,
    })),
  };
}

if (process.argv[1] && process.argv[1] !== '-' && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  console.log(JSON.stringify(summary(inspect(process.argv[2], {
    metadataOnly: process.argv.includes('--metadata-only'),
  }))));
}
