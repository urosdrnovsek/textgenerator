// One-page fit check of chosen entries in the built app (release/index.html).
// node scripts/content-tools/fitcheck.mjs <ids.json>   (ids.json: {"en": ["id", ...], ...})
// For each entry: page count with default settings, and in read-and-copy mode.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { launchChromium, pageScripts, wait } from '../../scripts/lib/chromium.mjs';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const wanted = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const { evalJs, open, waitForFit, close, errors } = await launchChromium({ port: 9431 });
const results = [];
try {
  await open(path.join(root, 'release/index.html'));
  for (const [lang, ids] of Object.entries(wanted)) {
    const pack = JSON.parse(readFileSync(path.join(root, `content/${lang}.json`), 'utf8'));
    for (const id of ids) {
      const e = pack.entries.find((x) => x.id === id);
      for (const mode of ['default', 'read-copy']) {
        await open(path.join(root, 'release/index.html'));
        await evalJs(pageScripts.setField('language-select', lang));
        await wait(150);
        await evalJs(pageScripts.setField('theme-select', e.theme));
        await wait(150);
        await evalJs(pageScripts.setField('level-select', String(e.level)));
        await wait(150);
        if (mode === 'read-copy') {
          await evalJs(pageScripts.setField('writing-mode-select', 'read-copy'));
          await wait(150);
        }
        const ok = await evalJs(`(() => { const s = document.getElementById('text-select');
          const o = [...s.options].find((o) => o.value === ${JSON.stringify(id)} || o.value.endsWith(${JSON.stringify(id)}));
          if (!o) return [...s.options].map((o) => o.value).join(',');
          s.value = o.value; s.dispatchEvent(new Event('change', { bubbles: true })); return 'ok'; })()`);
        if (ok !== 'ok') { results.push({ lang, id, mode, error: 'not in picker: ' + ok.slice(0, 200) }); continue; }
        await evalJs(`document.getElementById('btn-generate')?.click()`);
        const text = await waitForFit();
        const ds = await evalJs(`JSON.stringify(document.getElementById('fit-indicator').dataset)`);
        const d = JSON.parse(ds); const pages = d.pageCount;
        results.push({ lang, id, mode, pages, text, used: d.usedMm, budget: d.budgetMm, noMargin: d.pageCountWithoutMargin });
      }
    }
  }
} finally {
  await close();
}
for (const r of results) {
  const flag = r.error ? 'ERROR ' + r.error : r.pages === '1' ? '' : `  <-- ${r.pages} pages`;
  console.log(`${r.lang} ${r.mode.padEnd(9)} ${r.id}  ${r.pages ?? ''} used ${r.used}/${r.budget} mm${flag}`);
  if (flag && r.text) console.log('     ', r.text);
}
if (errors.length) console.log('page errors:', errors);
