/* Count unique touches per commit. Exclude bulk edits from pair evidence. */
function analyze(commits) {
  const files = new Map();
  for (const commit of commits) {
    const names = [...new Set(commit.files.map(row => row[0]))];
    for (const path of names) {
      if (!files.has(path)) files.set(path, {
        path, touches: 0, eligible: 0, churn: 0, pairs: new Map()
      });
      const file = files.get(path);
      file.touches++;
      file.last = commit;
      if (names.length > 30) continue;
      file.eligible++;
      for (const other of names) {
        if (other !== path) file.pairs.set(other, (file.pairs.get(other) || 0) + 1);
      }
    }
    for (const [path, plus, minus] of commit.files) files.get(path).churn += plus + minus;
  }
  return [...files.values()].sort((a,b) => b.touches-a.touches || b.churn-a.churn);
}
if (typeof module !== "undefined") module.exports = {analyze};
