import { readFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

export function evaluate(tasks) {
  if (!Array.isArray(tasks) || !tasks.length) throw new Error('Expected a nonempty task array');
  const ids = new Set();
  for (const t of tasks) {
    if (!t || typeof t.id !== 'string' || !t.id.trim() || ids.has(t.id) || typeof t.required !== 'boolean' || !['pending','passed','failed'].includes(t.status)) throw new Error('Invalid or duplicate task');
    ids.add(t.id);
  }
  const blockers = tasks.filter(t => t.required && t.status !== 'passed').map(t => t.id);
  const warnings = tasks.filter(t => !t.required && t.status !== 'passed').map(t => t.id);
  return { ready: blockers.length === 0, blockers, warnings };
}

async function main() {
  try {
    const result = evaluate(JSON.parse(await readFile(process.argv[2] ?? 'release.json', 'utf8')));
    console.log(JSON.stringify(result, null, 2));
    process.exitCode = result.ready ? 0 : 1;
  } catch (error) {
    console.error(error.message);
    process.exitCode = 2;
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) await main();
