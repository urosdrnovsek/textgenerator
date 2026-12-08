# New story pictures, batch 3

5 pictures for the `fairy_tales` theme, level 5 only (the five level-4
stories were dropped by the owner).
This time the stories were written first and each picture shows its
story's key moment. The approved Slovene texts are in `STORIES.md`.
All eight languages are in `scripts/content-tools/batch17.py`.

**Done (2026-12-08):** the owner approved all five pictures. They are in
the app as 512×512 JPEGs in `assets/images/` (ImageMagick, Lanczos,
quality 82, like the earlier pictures), and the stories were added with
`python3 scripts/content-tools/add_batch.py batch17 --write`.

- `prompts/`: one prompt per picture, made by `make_prompts.py`. To
  change a prompt, edit the list in `make_prompts.py` and run
  `python3 art/new-stories-3/make_prompts.py`. **Running it resets
  `status.md` to `todo`**, so copy the statuses back afterwards.
- `status.md`: `todo` → `generated` (Codex) → `approved` / `redo: …` (owner).
- `images/<id>.png`: Codex's output (gitignored).

Batches 1 and 2 are in `art/new-stories/` and `art/new-stories-2/`.
Instructions for the art agent: `AGENTS.md` in the repository root.
