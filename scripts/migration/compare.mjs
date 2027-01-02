// Source keys stay stable when a portable adaptation renames a reference.
export function compare(hashes, current, prior, acceptDeletes) {
  const result = { changes: [], unchanged: [], localModified: [], upstream: [], removed: [], adapted: [], conflicts: [], added: [] };
  const old = prior?.hashes ?? {};
  const keys = new Set([...Object.keys(old), ...Object.keys(hashes)]);
  const mapped = new Set();
  for (const key of keys) {
    const target = prior?.mapping[key] ?? key;
    if (mapped.has(target)) throw Error('Duplicate destination: ' + target);
    mapped.add(target);
    const local = current.get(target)?.digest;
    const source = hashes[key];
    const baseline = prior?.imported[target];
    if (!source) {
      result.removed.push(key);
      if (!acceptDeletes || (local && local !== old[key])) result.conflicts.push(key);
    } else if (local === source) {
      if (source === old[key] && local === baseline) result.unchanged.push(key);
      else if (local !== baseline) result.localModified.push(key);
      else result.upstream.push(key);
    } else if (old[key] === source && local) {
      if (local === baseline) result.adapted.push(key);
      else result.localModified.push(key);
    } else if (local === old[key] && local === baseline) {
      result.upstream.push(key);
    } else {
      result.conflicts.push(key);
    }
  }
  for (const key of new Set([...current.keys(), ...Object.keys(prior?.imported ?? {})])) {
    if (mapped.has(key)) continue;
    if (!current.has(key)) result.conflicts.push(key);
    else if (!prior?.imported[key]) result.added.push(key);
    else if (current.get(key).digest !== prior.imported[key]) result.localModified.push(key);
    else result.unchanged.push(key);
  }
  return result;
}
