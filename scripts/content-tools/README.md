# Content tools

Tools used to write texts in batches into the language packs
(`content/<lang>.json`). They are not part of the app or its build; run
them from the project root.

## Files

- `batch1.py` … `batch10.py`: the source of the texts added for the
  previously unused pictures, ten pictures per batch, every language.
  Each `add(image, theme, level, sl=(id, title, body), en=(…), …)` call
  is one picture.
- `batch11.py` … `batch16.py`: the `fairy_tales` theme, 30 tales per
  round for new pictures (`art/new-stories/`, `art/new-stories-2/`):
  levels 1–2, 3–4 and 5, six pictures per level.
- `add_batch.py`: checks a batch and, with `--write`, adds it to the
  packs. It checks word bands per level, that the picture exists, and that
  ids are unique, and it writes `syllable_body` with `syl.py`.
- `syl.py`: the syllable splitter. A word already in the pack keeps the
  pack's split. Otherwise `overrides/<lang>.txt` is used (one split word
  per line, e.g. `kres|nič|ka`, written with the same capital letters as
  in the text). Otherwise a rule learned from the pack decides, and words
  split that way are listed so they can be read by eye.
- `clusters.py`: shows how the pack already splits words that match a
  pattern: `python3 scripts/content-tools/clusters.py sl 'str'`.
- `fitcheck.mjs`: checks in the built app (`npm run build` first) that
  entries fit on one page, with default settings and in read-and-copy
  mode: `node scripts/content-tools/fitcheck.mjs ids.json`, where
  `ids.json` is `{"en": ["id", …], …}`.

## Changing a text

1. Edit the text in its `batchN.py`.
2. `python3 scripts/content-tools/add_batch.py batchN --write --replace --lang xx`
   (`--replace` overwrites entries whose id already exists. The review
   status of an entry is kept.)
3. `npm run build`, then `fitcheck.mjs` for the changed ids. A level-5 or
   long level-4 text that spills onto two pages: merge paragraphs or drop
   a side sentence.
4. `npm run validate-content`, `node scripts/dump-golden-runs.mjs`,
   `npm test`.

A change made directly in `content/<lang>.json` is overwritten the next
time that batch is written with `--replace`, so edit the batch file
instead.
