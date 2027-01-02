// All three consumers (installer, plugin builder and release archives) use
// the same exact paths. Entries are relative to a single skill directory.
export function allowedResources(name, resources) {
  const paths = resources[name] ?? [];
  if (!Array.isArray(paths)) throw Error(`Invalid resource list: ${name}`);
  const allowed = new Set(['SKILL.md']);
  for (const path of paths) {
    const unsafe = typeof path !== 'string' || !/^(assets|references|scripts)\//.test(path)
      || path.split('/').some(part => !/^(?:[a-zA-Z0-9_-][a-zA-Z0-9_.-]*|\.github|\.helmignore)$/.test(part)
        || /^(?:credentials?|secrets?|id_rsa|id_ed25519|__pycache__)(?:[.-]|$)|\.(?:pem|key|p12|pfx|env|pyc|swp|bak)$/i.test(part));
    if (unsafe || allowed.has(path)) throw Error(`Unsafe or duplicate resource: ${name}/${path}`);
    allowed.add(path);
  }
  return allowed;
}

export function checkResources(name, paths, allowed) {
  for (const path of paths.keys()) {
    if (!allowed.has(path)) throw Error(`Unexpected resource: ${name}/${path}`);
  }
  for (const path of allowed) {
    if (!paths.has(path)) throw Error(`Missing resource: ${name}/${path}`);
  }
}
