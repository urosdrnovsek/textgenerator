# Instructions for Codex

> **CURRENT JOB (updated 2026-12-10): none. Batch 4 is finished and approved.**
> Don't draw anything until the owner gives you a new batch. Batches 1–4
> (`art/new-stories/` … `art/new-stories-4/`) are all finished; any older
> instructions you remember about them are out of date.

In this repository **Codex only makes pictures**. Claude writes the texts
and the picture prompts; the project owner approves everything.

## Current job: 10 new story pictures, batch 4

Everything is in `art/new-stories-4/`:

- `prompts/01-hrcek_selitev.md` … `prompts/10-zaba_kolcanje.md`: one
  self-contained prompt per picture (style, style-reference images, scene,
  hidden detail, light, rules).
- `status.md`: the progress table (all ten rows start as `todo`).
- `images/`: where the finished pictures go (empty at the start).

The ten pictures, in order:

| # | id |
|---|----|
| 01 | hrcek_selitev |
| 02 | netopirka_obisk |
| 03 | megla_hrib |
| 04 | velikan_grom |
| 05 | sir_luknje |
| 06 | zmaj_nogavice |
| 07 | kengurujcek_zep |
| 08 | slon_porcelan |
| 09 | orehova_ladjica |
| 10 | zaba_kolcanje |

**Do not open, read or use anything in the older batch folders**
(`art/new-stories/`, `art/new-stories-2/`, `art/new-stories-3/`). They are
finished, and their prompts must not be drawn again or mixed into this
batch. Work only from `art/new-stories-4/`.

## What you do

1. Open `art/new-stories-4/status.md` and take the rows marked `todo`, in
   order.
2. **Make all ten pictures in one go, without stopping** to ask or to
   show any of them. The owner looks at all of them together at the end
   and marks each one `approved` or `redo: …`.
3. For each picture, use its prompt file **exactly as written**. Give the
   image tool the four style-reference images the prompt lists
   (`assets/images/…`) as **style references only**: copy the painting
   style, not the content.
4. Save the picture as `art/new-stories-4/images/<id>.png` (the path is at
   the top of each prompt). Square, 1:1, native resolution (1024×1024 is
   ideal). Don't downscale or convert. The owner makes the 512×512 JPEGs
   later.
5. Set the row in `status.md` to `generated`. In "Notes", write the tool
   and model you used and anything you changed or could not do.
6. When every row that isn't `dropped` is `generated`, stop and report
   that the batch is ready for review.
7. On `redo: <reason>`, make that picture again with the reason in mind,
   overwrite the file and set the row to `generated` again.

## Rules

- No text, letters, numbers or signatures in any picture.
- If a prompt can't be followed (a tool limit or refusal), write that in
  "Notes" and leave the prompt as it is. Claude will fix it.
- **Never edit** the prompt files or anything outside
  `art/new-stories-4/images/` and `art/new-stories-4/status.md`. Don't touch
  `assets/`, `content/`, `src/` or the manifest.
- Only the owner marks anything `approved`.
- Don't commit or push. The owner commits.
