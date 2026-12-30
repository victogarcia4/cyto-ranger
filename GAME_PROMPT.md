# CYTO-RANGER: CELLULAR COMMAND — Build Specification (v2)

This replaces the original draft prompt. It is self-contained: any capable coding LLM can build from it.
Build order and status live in [PLAN.md](PLAN.md) and [HANDOFF.md](HANDOFF.md).

## 0. The task

Build a complete, playable 2D neon arcade game for college Anatomy & Physiology students.

- **Deliverable:** one self-contained `public/index.html` with embedded CSS and vanilla JavaScript. No libraries, external assets, web fonts, network requests or build step. It must also run by double-clicking the file.
- **Player fantasy:** a Microscopic Ranger pilots an enzyme-powered bio-ship inside a human cell, running its core processes and defending them.
- **Core rule:** *the biology is the mechanic.* The player advances by doing the correct step in the correct order. Shooting faster never replaces knowing what comes next.

**When requirements conflict, prioritize:** (1) scientific accuracy, (2) the game can be finished without bugs, (3) responsive controls, (4) visuals, (5) extra features.

## 1. Science source and rules

The course source is the Chapter 3 and 4 lecture outlines for *Hole's Human Anatomy & Physiology* (Welsh, 2024 release), kept locally and **not** in the repository.

1. Use the outlines' terms and numbers by default.
2. Where the outline and current consensus differ, play uses the outline value and the debrief adds a one-line note.
3. Topics absent from the outlines are allowed but carry a small **"Beyond the outline"** tag in the debrief.
4. Write all in-game text fresh. Never paste outline text into the game or repository.
5. Keep every fact, sequence, number and label in one `BIO` data object, so an instructor can review it without reading game code.

### 1.1 Locked facts

**ATP ledger for one glucose** (the Stage 1 win condition):

| Step | Location | Carriers and gas | ATP |
|---|---|---|---|
| Glycolysis | Cytosol; no O₂ required | 2 NADH | −2, then +4 (net +2) |
| Pyruvate → acetyl-CoA (×2) | Mitochondrion | 2 NADH, 2 CO₂ | 0 |
| Citric acid (Krebs) cycle (×2 turns) | Matrix | 6 NADH, 2 FADH₂, 4 CO₂ | +2 |
| Electron transport chain and ATP synthase | Inner membrane (cristae) | 10 NADH × 3, 2 FADH₂ × 2 | +34 |
| Moving glycolytic NADH into the mitochondrion | Membrane | — | −2 |
| **Net** | | 6 O₂ consumed, 6 CO₂ released | **36** (maximum 38) |

Debrief note: *"Your course uses 36 net ATP (38 maximum). Many current estimates are about 30–32, because NADH and FADH₂ yield closer to 2.5 and 1.5 ATP."*

**Genes** (template strand read 3′→5′; mRNA built 5′→3′):

| Gene | DNA template | mRNA | Polypeptide | Use |
|---|---|---|---|---|
| G1 | TAC TTG CAA TCG ATT | AUG AAC GUU AGC UAA | Met-Asn-Val-Ser | Easy |
| G2 | TAC AAA CGT CCG TAA ATT | AUG UUU GCA GGC AUU UAA | Met-Phe-Ala-Gly-Ile | Normal; the "normal gene" for Hard |
| G3 | TAC **T**AA CGT CCG TAA ATT | AUG AUU GCA GGC AUU UAA | Met-**Ile**-Ala-Gly-Ile | Hard: missense |
| G4 | TAC AA**G** CGT CCG TAA ATT | AUG UUC GCA GGC AUU UAA | Met-Phe-Ala-Gly-Ile | Hard: silent |

### 1.2 Corrections to the original draft — do not reintroduce

| Draft said | Correct version |
|---|---|
| Clear Stage 1 at "32–34 ATP" | 36 net per glucose; the ETC contributes 34 of it |
| Shoot H⁺ across the membrane to power ATP synthase | Two steps: electron flow powers Complexes I, III and IV to pump H⁺ **matrix → intermembrane space**; H⁺ then flows **back** through ATP synthase |
| (Omitted) | Pyruvate → acetyl-CoA, CO₂ release, and O₂ as final electron acceptor forming water |
| Proteases degrade the mRNA | **RNases** degrade mRNA; **proteases** degrade the polypeptide |
| tRNA for every codon | A stop codon has no matching tRNA; a **release factor** ends translation |
| p53 "shields" | p53 **halts the cycle** for DNA repair, or triggers apoptosis if damage is too severe |
| Defeat "oncogenes" as creatures | Enemies are **growth signals driven by an oncogene** (a mutated proto-oncogene) |
| Skips S phase | S phase is playable: semi-conservative DNA replication |
| Escort separated "chromatids" | Once separated, each is an individual **chromosome** |
| Cytokinesis starts after telophase | It **begins in anaphase** and finishes at the end of telophase |

Known problems in the outlines themselves; do not copy them:
- "Ilu" → use **Ile**.
- "FADH" as the oxidized carrier → use **FAD**.
- Pyruvate entry costing 1 ATP each → omit; it contradicts the outline's own 36 total.
- Missense described as not changing the amino acid → missense **does** change it; **silent** does not.

## 2. Screens and flow

`Game menu → one game's menu → Story → Difficulty → Briefing → Play → Debrief → Game menu`

**Each subject is its own game** (owner request, 2026-12-30). Nothing is locked behind another game, and players never see the word "stage". In this document "Stage 1–4" means game 1–4.

- **Splash:** one button. The first click unlocks browser audio and speech, then CORA introduces herself.
- **Game menu:** one card per game (picture, name, goal, Playable or Coming soon), How to Play, Settings, language.
- **A game's menu:** Play, Practice a phase, How to Play (only that game's pages), High Scores, All games.
- **Briefing:** one sentence of objective plus the controls that matter in this stage. Dismiss with any key.
- **Bio-Fact toast:** one sentence, about 3 seconds, never covers the ship, never pauses play.
- **Debrief:** the completed process table for the stage (location, inputs, outputs), first-try accuracy, score breakdown and notes.
- **Leaderboard:** top 10 per difficulty, 3-letter initials, full runs only. If `localStorage` is unavailable (private mode or an LMS iframe), fall back to memory without errors.
- **Pause:** Esc or P, and automatically when the tab loses focus.
- **On failure:** restart from the current phase with score reduced. Never replay a whole game.

## 3. Controls

| Action | Input |
|---|---|
| Thrust, 360° with slight inertia | WASD or arrow keys |
| Aim | Mouse; with no recent mouse movement, aim follows ship heading with gentle target assist |
| Catalyst Bolt / stage tool | Left click or Space (hold to repeat) |
| ATP Overdrive (0.35 s invulnerable dash) | Shift, right click, **or E** |
| Repeat current instruction | H |
| Voice on/off | V |
| Pause / Mute music and SFX | Esc or P / M |

- The whole game must be completable with **keyboard only**.
- E is required because tapping Shift five times opens Sticky Keys on Windows.
- Prevent page scroll on arrows and Space, and the context menu on the canvas.
- Desktop only. On a touch device with no keyboard, show a polite notice.

## 4. Shared systems

- **Cellular Integrity (health):** 100. Damage comes from hazards and from wrong biological choices.
- **ATP Energy (dash fuel):** 100, regenerates. This is separate from the Stage 1 **ATP Yield** ledger and must look and be labeled differently.
- **Combo:** ×1 to ×8. Rises on correct actions, resets on wrong ones, decays when idle.
- **Wrong-answer feedback:** say *why* in a few words ("T is a DNA base — RNA uses U"). This is the main teaching moment.
- **HUD:** score, combo, integrity, ATP energy, stage and phase, difficulty, current objective, mute state.

| Starting values | Homeostasis (Easy) | Metabolic Stress (Normal) | Pathology (Hard) |
|---|---|---|---|
| Hazard speed | 0.65× | 1.0× | 1.4× |
| Hazard spawn rate | 0.6× | 1.0× | 1.5× |
| Damage taken | 0.6× | 1.0× | 1.4× |
| ATP energy regeneration | 14/s | 9/s | 6/s |
| Target guidance | Always | After 6 s without progress | None |
| Phase timers | None | None | Yes; expiry costs integrity and a retry |
| Score multiplier | 1× | 1.5× | 2.5× |

Target length: 4–6 minutes per stage on Normal.

## 5. Stages

Each stage is a sequence of phases. Every phase defines setup, goal, hazards, guidance target, Bio-Fact and win/fail conditions.

### Stage 1 — Cellular Respiration: The Powerhouse Run
Follow **one glucose** from start to finish. The ATP Yield ledger is always visible.

1. **Glycolysis (cytosol).** Two bolts prime glucose, each spending 1 ATP (−2). It splits into two 3-carbon molecules. Process each to pyruvate, collecting 2 ATP and 1 NADH apiece. Hazards: free radicals (ROS).
2. **Conversion (mitochondrial membranes).** Escort 2 pyruvate through the carrier in the inner membrane. Each releases CO₂, yields NADH and becomes acetyl-CoA.
3. **Citric acid cycle (matrix).** Two turns around a ring. Dock acetyl-CoA (2C) to oxaloacetate (4C) to form citrate (6C). Per turn collect 3 NADH, 1 FADH₂ and 1 ATP, and clear 2 CO₂.
4. **Electron transport chain (cristae).** Deliver NADH to **Complex I** and FADH₂ to **Complex II**. Electrons visibly run the chain; Complexes I, III and IV pump H⁺ into the intermembrane space. Every 2 carriers need one O₂ delivered to **Complex IV**, making water (12 carriers, 6 O₂). Without O₂ the chain visibly stalls. Then guide H⁺ back through **ATP synthase** to spin it.
5. **Clear:** the ledger resolves to +34, −2 shuttle, **36 net**.

Peroxisome power-up: neutralizes on-screen ROS.

### Stage 2 — Protein Synthesis: Code to Chain
1. **Transcription (nucleus).** RNA polymerase opens the DNA. Shoot the RNA nucleotide complementary to the highlighted template base. Thymine appears as a decoy.
2. **Export.** Escort the mRNA through a nuclear pore, dodging RNases.
3. **Translation (ribosome on the rough ER).** Intercept the tRNA whose anticodon matches the current codon, starting at AUG (Met). Correct matches add the amino acid with a visible peptide bond. Hazards: RNases attack the mRNA; proteases attack the chain.
4. **Termination.** At UAA, tRNAs are all wrong; load the **release factor**.
5. **Mutation check (all modes).** Compare normal G2 with its two mutated copies, G3 and G4, in random order, and fly through the SILENT or MISSENSE gate. Hard also uses G3 or G4 as the gene to build, and shows a three-codon key instead of the amino acids.

As built: four phases (Transcription, mRNA Export with ribosome assembly, Translation, Stop and Mutation Check). Touching a wrong tRNA costs integrity; a decoy whose anticodon copies the codon gets its own explanation; tRNAs for a synonymous codon are never offered as wrong. An "Inhibitor" replaces the peroxisome as the screen-clearing helper.

Show direction labels: mRNA `5′-AUG-3′`, anticodon `3′-UAC-5′`. Do not play out mRNA processing (cap, tail, splicing); mention it once as "Beyond the outline."

### Stage 3 — Cell Cycle Regulation: Checkpoint Defender
Wave defense around the nucleus, with a cell cycle clock as the centerpiece. A checkpoint opens only when the **cyclin meter is full and DNA damage is zero**.

1. **G₁.** Collect cyclin and dock it to CDK. Scan and repair damaged DNA. Activating p53 holds the checkpoint closed while repairs finish.
2. **S.** Replicate DNA: pair DNA nucleotides (A–T, G–C) on both separated strands. Each result shows one old and one new strand.
3. **G₂.** Verify the copies and repair remaining damage while cyclin builds toward **MPF** (cyclin + CDK1, called cdc2 in the outline).
4. **Boss — Oncogene Surge.** A stuck "divide" signal sends waves of growth signals. Restore p53 at three nodes, then silence the source.
5. **Clear:** MPF activates and the cell enters M phase.

Special failure: if DNA damage reaches maximum, p53 triggers **apoptosis** (caspases, blebbing, packaged fragments) with the message that the cell was sacrificed to protect the tissue. Then restart the phase.

### Stage 4 — Mitosis: PMAT Chromosome Showdown
Uses **4 chromosomes** for clarity; the briefing states that human cells have 46.

1. **Prophase.** Condense chromatin into chromosomes made of paired sister chromatids. Centrosomes move to opposite poles, the spindle forms, and the nuclear envelope and nucleolus break down.
2. **Metaphase.** Attach spindle fibers from **both** poles to each chromosome, then tow it to the metaphase plate. The spindle checkpoint blocks progress until all 4 are attached and aligned.
3. **Anaphase.** Fire the separase beam at each centromere. Escort 4 chromosomes to each pole. The cleavage furrow starts to form here.
4. **Telophase and cytokinesis.** Envelopes and nucleoli reform and the spindle breaks down. Fire along the furrow to tighten the contractile ring until two genetically identical daughter cells separate.

## 6. Visual design (redesigned at the owner's request, 2026-12-30)

- **Two layers:** the scene is drawn on an offscreen 2D canvas and passed through `Post` (raw WebGL shaders) for the animated background, bloom, shock waves, colour fringing and damage glow. Text and HUD go on a separate top canvas so they stay sharp.
- **No library.** Phaser, PixiJS and Three.js were considered. The shaders give the same effects and keep the game one self-contained file.
- **Impact:** use `Game.punch(shake, hitstopSeconds, zoom)` and `Game.boom(x, y, colour, size)`. Hitstop is 30–50 ms. `kick(object)` gives any object a squash-and-stretch spring.
- **Sprites:** animated sheets are drawn in code at start-up (`buildSprites`). Molecules are ball-and-stick models with correct carbon counts (`MODEL`).
- **Easing:** bars, score, banners, collected items and menus move with `EASE` or CSS curves, never linearly.
- **Space-opera style** (owner request, 2026-12-30): stars and nebulae, the nucleus as a planet, a hyperspace jump into each phase (`warp`), an opening story crawl (`BIO.crawl`, `UI.crawl`, narrated and skippable), twin laser beams, and CORA as a hologram. Do not use Star Wars names, logos, characters, ships, lettering or music.
- **Scenery must fit the place:** organelles and nucleus only in the cytosol; inner-membrane folds only inside the mitochondrion.
- **Parallax:** soft organelles, vesicles and foreground blur move at different speeds.
- One consistent colour per molecule type, always with a text label. Text at least 14 px with contrast of at least 4.5:1.
- **Comfort:** Settings has light effects, scanlines, screen shake and **reduced motion** (follows the OS preference). Full-screen flashes are limited to fewer than 2 per second.
- **Slow computers:** the game drops to simpler light effects by itself (and restores them if that does not raise the frame rate, as on a screen capped at 30 FPS), and works without WebGL.

## 7. Audio (Web Audio API: embedded score, synthesized effects)

- **Original orchestral score** (owner request, 2026-12-30: epic space opera, no copyrighted music). Composed in `music/score.py`, rendered with recorded instruments and embedded as MP3. `CUES` maps `title`, `crawl`, `victory` and `battle` to parts of the files; `battle` starts at a different section in each phase, and `clear` plays when a phase ends. Never quote or imitate a melody from an existing film score.
- Low integrity adds a heartbeat drum. Loops are seamless.
- Create or resume the context on the first user gesture. Suspend it when paused or hidden.
- Each sound varies slightly in pitch and is panned to where it happens; correct actions rise in pitch with the combo; music gains layers with the combo; visuals pulse with the beat (`beat()`).
- SFX: bolt, ATP chime, correct, wrong, spindle latch, checkpoint fanfare, damage alarm, stage clear.
- Mute persists between visits.

## 7A. Narrator and instructions (owner requirement, 2026-12-30)

**Narrator: CORA, an "android" female US voice.** She announces and narrates the whole game, step by step.

- Uses the browser's built-in speech (`speechSynthesis`), so the game stays one file with no recordings. Prefer a US English female voice installed on the computer; never pick a known male voice when a female one exists.
- Android character: lowered pitch plus a synthesized chirp before each announcement. Music ducks while she speaks.
- **She must announce:** the welcome, each stage and phase with its goal, **every step's instruction**, each wrong action with the reason, damage, failure, and the stage result.
- New instructions interrupt old ones. Minor remarks are skipped if she is already talking. If the player is stuck on Easy or Normal, she repeats the step.
- Everything she says appears as a caption. With no usable voice, captions alone must be enough to finish the game.
- Every spoken line lives in `BIO`. `sayable()` converts symbols (NADH, H⁺, CO₂) into words a voice reads correctly.
- Settings: on/off, voice picker, speed, volume, test button.

**Instructions.** *How to Play* opens from the title, the briefing, pause and the failure screen. Tabs: Goal (how to succeed), Controls, Score, and one per stage with its goal, phases, numbered steps and tips. Each page has a "Read this page aloud" button. A card before each phase lists its goal, steps and tip and waits for the player. During play, the current step is always on screen.

Each new stage must supply `goal`, `tip`, `fact` and `steps[{goal, say}]` for every phase.

## 7B. Languages (owner requirement, 2026-12-30)

- English is the default. A toggle on the opening screen, title, pause and Settings switches to Spanish at any time, including mid-game. The choice is remembered.
- Everything switches: menus, HUD, molecule labels, instructions, captions and CORA's voice. In Spanish she uses a female voice, US Spanish first, then Mexican, then any other. With no Spanish voice installed, she uses captions only; an English voice never reads Spanish.
- English text is the source. `ES` maps each English string to Spanish; `ES_PAGES` holds the How to Play pages. Use `tr()` for fixed text and `tf()` for text with `{0}` values. Changing an English string means updating its key in `ES`.
- Numbers and biology must be identical in both languages; the tests check this.

## 8. Architecture

ES6 classes in clearly commented sections of the one file, in this order:

`CONFIG` (tuning) → `BIO` (facts) → `ES` (Spanish) → `Storage` → `Input` → `AudioEngine` → `Narrator` → `ParticleSystem` → `Entity`, `Player`, `Enemy`, `Collectible`, `Projectile` → `Stage` base class → `RespirationStage`, `ProteinStage`, `CellCycleStage`, `MitosisStage` → `StageManager` → `Renderer` → `UI` → `Game`

- **Pure logic apart from drawing.** `complement()`, `translate()`, `atpLedger()` and scoring must run without a DOM so Node can test them.
- **Loop:** fixed 60 Hz update with interpolation-safe rendering; clamp long frames.
- **World:** 1280×720 logical units, letterboxed to the window; cap `devicePixelRatio` at 2.
- **Performance:** pre-render glows to offscreen canvases rather than using live `shadowBlur`; pool particles and projectiles. Target 60 FPS on an ordinary student laptop.
- **Menus:** real HTML buttons over the canvas, keyboard navigable with visible focus.
- **Debug:** `?debug=1` shows FPS and hitboxes and enables phase skip. Debug runs never save scores.

## 9. Repository and deployment

```
public/index.html      the game, and the only thing Netlify publishes
tests/                 zero-dependency Node tests
netlify.toml           publish = "public", no build command
README.md              what it is, how to run, how to deploy
GAME_PROMPT.md  PLAN.md  HANDOFF.md  .gitignore
```

- The lecture outlines are publisher course material. Keep them out of Git and out of `public/`.
- Do not send headers that block iframes, so instructors can embed the game in an LMS.
- No analytics, accounts, cookies or student data collection.

## 10. Definition of done

- [ ] All 4 stages can be completed on all 3 difficulties, in Campaign and Practice.
- [ ] A full run works with keyboard only.
- [ ] Automated tests pass: script syntax, all four genes, and ledger = 36 net / 38 maximum.
- [ ] CORA narrates every step in a US female voice in Chrome and Edge; captions match; the game is playable with voice off.
- [ ] Full Campaign works in English and Spanish with no untranslated text (`CR.MISSING` in the console lists gaps).
- [ ] How to Play covers every playable stage.
- [ ] Zero console errors during a full Campaign run in Chrome, Edge and Firefox.
- [ ] No network requests beyond the page itself; opening the file directly works.
- [ ] Every item in section 1.2 verified in the running game.
- [ ] 60 FPS in the busiest scene (Stage 3 boss).
- [ ] An instructor has reviewed the `BIO` text.
- [ ] Netlify serves the game, and `git ls-files` shows no lecture outlines.
