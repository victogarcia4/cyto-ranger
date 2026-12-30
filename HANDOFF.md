# Handoff

Read this first if you are picking up the project in a new app or with a new LLM. **Update it at the end of every work session.**

Last updated: 2026-12-30

## Project in one paragraph

*CYTO-RANGER: CELLULAR COMMAND* is a neon 2D arcade game that teaches college Anatomy & Physiology students cellular respiration, protein synthesis, cell cycle regulation and mitosis. It is one self-contained HTML file in vanilla JavaScript, versioned on GitHub and hosted on Netlify.

## Current state

- **Done:** engine, game menu (each subject is its own independent game), all four games: Cellular Respiration, Protein Synthesis, Cell Cycle and Mitosis (four phases each), recorded original orchestral score, synthesised effects, ship favicon, CORA narrator with captions, How to Play, practice by phase, high scores, settings, logic tests, Spanish version with toggle (English default), full visual redesign (WebGL light, particles, sprite sheets, impact effects).
- **Published:** repository `victogarcia4/cyto-ranger` (branch `main`), site https://cyto-ranger.netlify.app/. Every push to `main` redeploys.
- **Next step:** owner plays the four games and reports on difficulty, length, voice and Spanish terms; then polish (Milestone 9).
- **Checked:** logic tests, and an automated player that finished every built game on all three difficulties, in English and in Spanish, in Chromium using keyboard state.
- **Not checked:** Spanish text by a second reader; the real spoken voice on Windows (tested with a simulated voice), Firefox, Edge, difficulty with human players. `?debug=1` from the spec is not built.
- **Known bugs:** none known.

## Which version is where (2026-12-30)

All four games are on the `main` branch, which Netlify deploys to https://cyto-ranger.netlify.app/. `public/index.html` in the laptop and shared folders and the trial copies (`cyto-ranger-prueba.html`) are the same version. Nothing is waiting to be committed.

The owner approved publishing the three new games before playing Mitosis, so expect feedback on it.

**Owner still has to:** make the repository private and delete the first Netlify deploy (both expose the lecture outlines).

## Files

| File | Purpose |
|---|---|
| `GAME_PROMPT.md` | Full specification; the source of truth for what to build |
| `PLAN.md` | Milestones, checks, risks, deployment steps |
| `HANDOFF.md` | Current state and decisions |
| `.gitignore` | Keeps the lecture outlines out of Git |
| `Welsh_…Chap003…md`, `Welsh_…Chap004…md` | Course source material. Local only; copy them by hand to a new computer |
| `public/index.html` | The game |
| `tests/logic.test.js` | Run with `node tests/logic.test.js` |
| `music/`, `art/favicon.svg` | Sources of the score and the favicon; the game does not load them |
| `netlify.toml`, `README.md` | Deployment settings; how to run |

**Naming:** the owner asked (2026-12-30) for separate games instead of stages. Players never see the word "stage"; code and planning notes still use it (`RespirationStage`, `BIO.stage1`, "Stage 2" = Protein Synthesis, and so on).

**Music:** the score is original. `music/score.py` writes it as MIDI, `music/render.sh` renders it (fluidsynth, ffmpeg, MuseScore_General instruments, see `music/INSTRUMENTS-LICENSE.txt`), and `python3 music/embed.py`, run from the repo root, puts the three MP3s into `public/index.html` as base64 in `<script type="text/plain" id="m-title|m-battle|m-clear">`. Those three lines are about 2 MB: search the file with tools that skip them, and never paste them into a chat. The favicon source is `art/favicon.svg`, embedded as base64.

**Adding a game:** write its content in `BIO`, create a class that extends `Stage` (see `ProteinStage` or `CycleStage` or `MitosisStage`: `setup`, `phases`, `entry`, `spawnAt`, `foe`, `side` = right-hand panel, `results` = final table) with `Phase` subclasses, set `cls` in `Games.list` (menu name, goal, icon), and fill its `BIO.guides` entry. Add every new English string to `ES` (see GAME_PROMPT.md section 7B). Content goes in `BIO.stageN` with the same fields as `BIO.stage2` (`hud`, `crawl`, `objective`, `welcome`, `phases`, `clear`, `note`, `beyond`); the menus, HUD and high scores (`hsN_<difficulty>`; game 1 keeps `hs_`) pick it up from the game number.

## Decisions and reasons

| Decision | Reason |
|---|---|
| Single HTML file, no libraries or build step | Owner requirement; easy to move between tools |
| Game lives in `public/`, the only published folder | Keeps notes and course material off the live site |
| Lecture outlines never committed | Publisher material that includes answer keys |
| 36 net ATP (38 maximum), with a note on 30–32 | Matches the course outline while being honest about newer estimates |
| Genes come from the outline's own worksheet problems | Direct tie to coursework; sequences were checked by script |
| p53, oncogenes, checkpoints, RNase and similar tagged "Beyond the outline" | They are not in the supplied outlines |
| E also triggers the dash | Repeated Shift opens Sticky Keys on Windows |
| Browser speech for CORA instead of recordings | Keeps one file with no assets; the exact voice varies by computer |
| Instructions plus a card before each phase | Owner requires readable instructions; players get time to read |
| Own WebGL shaders instead of Phaser, PixiJS or Three.js | Same effects without a 500 KB+ library; the game stays one file |
| Stage 1 is built first, then reviewed | Settles the game's feel before the other stages |

## Rules for whoever continues

1. Follow GAME_PROMPT.md. Section 1.2 lists science errors already corrected; do not bring them back.
2. Change facts only in the `BIO` object, and run the tests afterward.
3. Make targeted edits to `public/index.html`; do not regenerate the whole file.
4. Finish and check one milestone at a time. Give the owner a trial copy **with this file updated**, and wait for approval before any commit, push (a push to a PR branch updates its preview) or deploy.
5. Keep `netlify.toml` and `public/` at the repository root; do not upload the enclosing folder. Never commit the lecture outlines (the first web upload included them because GitHub's web upload ignores `.gitignore`). Check `git status` before each commit.
6. Ask the owner before changing the ATP total, adding a dependency, or collecting any student data.

## Message to paste into a new LLM

> You are continuing an existing project in this folder. Read HANDOFF.md, then PLAN.md, then GAME_PROMPT.md. If `public/index.html` exists, skim its section banners before editing. Tell me the current milestone and what you will do next, then continue from there. Follow the "Rules for whoever continues" and update HANDOFF.md before you stop.

If the new tool cannot read files, attach those three documents plus `public/index.html`, and the two outlines if science questions come up.

## Session log

| Date | Tool | What happened |
|---|---|---|
| 2026-12-30 | Claude Code (Opus 5.6) | Built the Mitosis game (`MitosisStage`: prophase, metaphase, anaphase, telophase and cytokinesis) in English and Spanish. Published Protein Synthesis, Cell Cycle and Mitosis at the owner's request |
| 2026-12-30 | Claude Code (Opus 5.6) | Built the Cell Cycle game (`CycleStage`: G1 checkpoint, S phase replication, G2 checkpoint and MPF, oncogene surge, apoptosis ending) in English and Spanish. Trial only, together with Protein Synthesis |
| 2026-12-30 | Claude Code (Opus 5.6) | Published the game menu version. Built the Protein Synthesis game (transcription, export, translation, stop and mutation check) in English and Spanish; shared rules moved to `Stage`. Trial only |
| 2026-12-30 | Claude Code (Opus 5.6) | Turned stages into separate games with a menu, recorded orchestral score, ship favicon, fixed a molecule that could get stuck out of reach beside the membrane. Approved and deployed |
| 2026-12-30 | Claude Code (Opus 5.6) | Added the space-opera style and original orchestral score. The owner wants to try each version before any commit or deploy |
| 2026-12-30 | Claude Code (Opus 5.6) | Redesigned visuals, animation and sound; see GAME_PROMPT.md section 6 |
| 2026-12-30 | Claude Code (Opus 5.6) | Added the Spanish version and language toggle |
| 2026-12-30 | Claude Code (Opus 5.6) | Added the narrator and instructions to the spec; built and tested Stage 1 |
| 2026-12-30 | Claude Code (Opus 5.6) | Reviewed the outlines and draft prompt; wrote the specification, plan and handoff |
