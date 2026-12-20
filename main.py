import os

ENTRY = """// main.mjs - CSV dedupe: one read, one pass, one write.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
mkdirSync('/output', { recursive: true });
for (const file of readdirSync('/input').sort()) {
  if (!file.endsWith('.in')) continue;
  const text = readFileSync(`/input/${file}`, 'utf8');
  const seen = new Set(), kept = [];
  // Scan whole lines in place (no split array, no field parsing): header
  // first, then first occurrences; a trailing empty line is ignored.
  for (let start = 0; start < text.length;) {
    const end = text.indexOf('\\n', start);
    const line = text.slice(start, end < 0 ? text.length : end);
    const size = seen.size;
    seen.add(line); // one lookup: size grows only on a first occurrence
    if (seen.size !== size) kept.push(line);
    if (end < 0) break;
    start = end + 1;
  }
  writeFileSync(`/output/${file.slice(0, -3)}.out`,
    kept.length ? kept.join('\\n') + '\\n' : '');
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
