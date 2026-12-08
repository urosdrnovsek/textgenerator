# New story pictures, batch 2

30 more pictures for the `fairy_tales` theme: animals with a true-to-life
quirk (a sloth, a hermit crab, a hippo who can't swim, a bowerbird…) and
magical beings (a shy yeti, a little ghost, a water man, the tooth
mouse…). Each picture gets one story in all 8 languages after the owner
approves it.

- `prompts/`: one prompt per picture, made by `make_prompts.py`. To
  change a prompt, edit the list in `make_prompts.py` and run
  `python3 art/new-stories-2/make_prompts.py`. **Running it resets
  `status.md` to `todo`**, so copy the statuses back afterwards.
- `status.md`: `todo` → `generated` (Codex) → `approved` / `redo: …` (owner).
- `images/<id>.png`: Codex's output (gitignored). The pictures enter the
  app only when a story is written: converted to 512×512 JPEG in
  `assets/images/` and added to `assets/manifest.json`.

Batch 1 is in `art/new-stories/`. Instructions for the art agent:
`AGENTS.md` in the repository root.
