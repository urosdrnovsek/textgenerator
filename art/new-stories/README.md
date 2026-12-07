# New story pictures

30 pictures for new stories: animals with true-to-life quirks, dwarfs,
fairies, a dragon baker, a sleepy troll and other magical beings. Each
picture gets one story in all 8 languages after the owner approves it.

- `prompts/`: one prompt per picture, made by `make_prompts.py`. To
  change a prompt, edit the list in `make_prompts.py` and run
  `python3 art/new-stories/make_prompts.py`. **Running it resets
  `status.md` to `todo`**, so copy the statuses back afterwards.
- `status.md`: `todo` → `generated` (Codex) → `approved` / `redo: …` (owner).
- `images/<id>.png`: Codex's output. The pictures enter the app only
  when a story is written: converted to 512×512 JPEG in `assets/images/`
  and added to `assets/manifest.json`.

Instructions for the art agent: `AGENTS.md` in the repository root.
