# Instructions for Codex

In this repository **Codex only makes pictures**. Claude writes the texts
and the picture prompts; the project owner approves everything.

## Current job: 5 new story pictures, batch 3

Everything is in `art/new-stories-3/`:

- `prompts/NN-<id>.md`: one self-contained prompt per picture (style,
  style-reference images, scene, hidden detail, light, rules).
- `status.md`: the progress table.
- `images/`: where the finished pictures go.

**Do not open, read or use anything in `art/new-stories/` or
`art/new-stories-2/`.** Those were batches 1 and 2. They are finished,
and their prompts must not be drawn again or mixed into this batch. Work
only from `art/new-stories-3/`.

## What you do

1. Open `art/new-stories-3/status.md` and take the rows marked `todo`, in
   order.
2. **Make all five pictures in one go, without stopping** to ask or to
   show any of them. The owner looks at all of them together at the end
   and marks each one `approved` or `redo: …`.
3. For each picture, use its prompt file **exactly as written**. Give the
   image tool the four style-reference images the prompt lists
   (`assets/images/…`) as **style references only**: copy the painting
   style, not the content.
4. Save the picture as `art/new-stories-3/images/<id>.png` (the path is at
   the top of each prompt). Square, 1:1, native resolution (1024×1024 is
   ideal). Don't downscale or convert. The owner makes the 512×512 JPEGs
   later.
5. Set the row in `status.md` to `generated`. In "Notes", write the tool
   and model you used and anything you changed or could not do.
6. When all five rows are `generated`, stop and report that the batch is
   ready for review.
7. On `redo: <reason>`, make that picture again with the reason in mind,
   overwrite the file and set the row to `generated` again.

## Rules

- No text, letters, numbers or signatures in any picture.
- If a prompt can't be followed (a tool limit or refusal), write that in
  "Notes" and leave the prompt as it is. Claude will fix it.
- **Never edit** the prompt files, `make_prompts.py`, or anything outside
  `art/new-stories-3/images/` and `art/new-stories-3/status.md`. Don't touch
  `assets/`, `content/`, `src/` or the manifest.
- Only the owner marks anything `approved`.
- Don't commit or push. The owner commits.
