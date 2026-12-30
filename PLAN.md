# Build Plan

Specification: [GAME_PROMPT.md](GAME_PROMPT.md). Current status: [HANDOFF.md](HANDOFF.md).

Each milestone ends with something runnable, a commit, and an updated HANDOFF.md. Do not start one until the previous one passes its check.

| # | Milestone | Builds | Passes when |
|---|---|---|---|
| 0 | Repository setup ✓ | `git init`, folders, `netlify.toml`, README, placeholder page | `git status` lists no lecture outlines; the page opens locally |
| 1 ✓ | Engine | Game loop, scaling, input, player movement, bolts, dash, particles, HUD, pause | Ship is fun to fly for a minute; works by keyboard only |
| 2 ✓ | Science data and tests | `BIO`, `complement()`, `translate()`, `atpLedger()`, Node tests | Tests pass for all four genes and 36/38 ATP |
| 3b ✓ | Separate games | Game menu, one menu per game, no locks | Owner request 2026-12-30: "Stage N" below means game N |
| 3 ✓ | **Stage 1: Respiration** (awaiting owner review) | All five phases, ledger, briefing, toasts, debrief | Playable start to finish on all difficulties. **Review point** |
| 4 ✓ | Audio, CORA narrator, How to Play | Music scheduler, SFX, mute, volume, voice, captions, instructions | No sound before the first click or key; every step is spoken and captioned |
| 5 ✓ | Stage 2: Protein synthesis | Transcription through mutation call | All four genes playable; stop codon needs the release factor |
| 6 ✓ | Stage 3: Cell cycle | Checkpoints, S phase, boss, apoptosis ending | Checkpoint cannot open with damaged DNA |
| 7 ✓ | Stage 4: Mitosis | PMAT and cytokinesis | Anaphase cannot start until all 4 are attached and aligned |
| 8 | Full game | Title, Campaign, Practice by phase, leaderboard, settings | Campaign completes; scores survive a reload |
| 9 | Polish and balance | CRT and bloom, reduced motion, tuning, performance | 60 FPS in the boss fight; 4–6 minutes per stage on Normal |
| 10 | Release | Full checklist (spec section 10), push to GitHub, Netlify | Live URL plays a full Campaign with no console errors |

**Why Stage 1 comes first:** it uses nearly every shared system (escort, collect, deliver, shoot, ledger). Playing it at the review point settles the game's feel before three more stages copy the pattern.

Milestones 5–7 each include their own CORA lines, How to Play page and Spanish translation.

## Risks

| Risk | Response |
|---|---|
| One file grows large and hard for an LLM to edit | Fixed section order with banner comments; targeted edits, never full rewrites |
| Facts drift as code changes | Facts live only in `BIO`; tests lock sequences and ATP totals |
| Glow effects slow school laptops | Pre-rendered glows, object pools, CRT toggle |
| Learning gets lost in the action | Progress requires the correct step; errors explain why; the debrief shows the process table |
| Voice differs by computer | Automatic US female choice, voice picker, captions always on |
| Publisher material becomes public | Outlines ignored by Git; Netlify publishes `public/` only |

## Deployment (milestone 10)

1. Create a GitHub repository and push.
2. In Netlify: **Add new project → Import an existing project → GitHub**, then pick the repository. `netlify.toml` supplies the settings: no build command, publish directory `public`.
3. Every later push to the main branch redeploys automatically.

## Assumptions to change if wrong

- 36 net ATP is the number your students are tested on.
- Four chromosomes in Stage 4 is an acceptable simplification.
- Desktop only, English and Spanish, scores stored only in each student's browser.
