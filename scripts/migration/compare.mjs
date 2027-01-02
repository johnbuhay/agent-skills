// Source keys stay stable when a portable adaptation renames a reference.
export function compare(hashes, current, prior, acceptDeletes) {
  const result = { changes: [], upstream: [], removed: [], adapted: [], conflicts: [], added: [] };
  const old = prior?.hashes ?? {};
  const keys = new Set([...Object.keys(old), ...Object.keys(hashes)]);
  const mapped = new Set();
  for (const key of keys) {
    const target = prior?.mapping[key] ?? key;
    if (mapped.has(target)) throw Error('Duplicate destination: ' + target);
    mapped.add(target);
    const local = current.get(target)?.digest;
    const source = hashes[key];
    if (!source) {
      result.removed.push(key);
      if (!acceptDeletes || (local && local !== old[key])) result.conflicts.push(key);
    } else if (local === source) {
      continue;
    } else if (old[key] === source && local) {
      result.adapted.push(key);
    } else if (local === old[key]) {
      result.upstream.push(key);
    } else {
      result.conflicts.push(key);
    }
  }
  result.added = [...current.keys()].filter(key => !mapped.has(key));
  return result;
}
