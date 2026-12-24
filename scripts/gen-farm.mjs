// Copies farm/ to public/farm/<hash>/ and writes the hash to lib/farm.generated.json.
// The hash changes with the content, so a browser can keep the files and never mixes old and new ones.
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

const from = path.join(process.cwd(), 'farm'), to = path.join(process.cwd(), 'public', 'farm');
const files = fs.readdirSync(from, { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile() && /\.(js|json|bin)$/.test(f.name))
  .map((f) => path.relative(from, path.join(f.parentPath ?? f.path, f.name))).sort();
const hash = createHash('sha256');
for (const f of files) hash.update(f).update(fs.readFileSync(path.join(from, f)));
const id = hash.digest('hex').slice(0, 10);

fs.rmSync(to, { recursive: true, force: true });
for (const f of files) {
  fs.mkdirSync(path.dirname(path.join(to, id, f)), { recursive: true });
  fs.copyFileSync(path.join(from, f), path.join(to, id, f));
}
fs.writeFileSync(path.join(process.cwd(), 'lib', 'farm.generated.json'), JSON.stringify({ base: `/farm/${id}` }) + '\n');
console.log(`gen-farm: ${files.length} files in public/farm/${id}`);
