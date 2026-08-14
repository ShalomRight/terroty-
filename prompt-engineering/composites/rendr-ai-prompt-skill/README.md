[![Version](https://img.shields.io/badge/version-3.17.0-blue)](https://github.com/OSideMedia/rendr-ai-prompt-skill)
[![Specs snapshot](https://img.shields.io/badge/specs%20snapshot-2026--06--22-informational)](specs/MODEL-SPECS.md)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Claude%20Cowork%20%7C%20Claude%20Code-purple)](https://github.com/OSideMedia/rendr-ai-prompt-skill)

# RENDR AI Prompt Skill

A comprehensive Claude skill library for generating high-quality prompts on
[RENDR OS Studio](https://rendr-mcp-app-dis5.vercel.app) — the cinematic video and image generation platform.

## What This Skill Does

Transforms natural language requests into production-ready RENDR prompts using:
- The **MCSLA formula** (Model · Camera · Subject · Look · Action)
- Named camera controls and motion presets the platform recognizes
- Model selection guidance across Kling 3.0 / 3.0 Omni / 3.0 Motion Control, Sora 2, Veo 3.1, Wan, Seedance 2.0, Minimax Hailuo, RENDR Cinema Director, and more
- Genre recipe templates for action, horror, romance, sci-fi, product ads, and more
- RENDR Soul (GPT Image 2) character consistency guidance + Character Sheet creation
- Troubleshooting for failed or poor generations
- **Cinema Studio 2.5** advanced features: GPT Image 2 Character Casting AI actors, built-in color grading, 3D Mode (Gaussian Splatting), Grid Generation, Resolution Settings, Frame Extraction Loop, Object & Person Insertion, Per-Character Emotions, Clustering, Five-View Location Reference Sheet, Reference Sheet Types (Motion / Outfit / Palette), Elements System with library surface (5 source tabs × 6 element categories)
- **Cinema Studio 3.0** (Business/Team plan): native dual-channel stereo audio, Smart shot control, 15s max duration, 7 genres, @ reference patterns, GPT Image 2 Character Casting 3.0
- **Cinema Studio 3.5**: three-pill main UI (Genre / Style / Camera), Style Settings panel (8 Color Palette / 6 Lighting / 9 Camera Moveset Style + Manual Style mode), Camera Settings four-axis panel (3 Camera Body / 5 Lens / 5 Focal Length including new 75mm / 3 Aperture), Image Mode with four Cinematic models picker (GPT Image 2 (Cinematic) default, Cinematic Characters, Cinematic Locations, Cinematic Cameras with 2.5 vocabulary)
- **Seedance 2.0 prompting best practices** — Intent over Precision, Genre Router, I2V Gate, Anti-Slop, Physics Language, SCELA audio, Reference-Based / Continuation / Expand Shot / Edit Shot / Transformation prompt modes, Continuation Prompt Formula, the Iteration Rule
- **GPT Image 2.0 prompt director** — three-format taxonomy (structured JSON for UI mockups / infographics / reference sheets, dense cinematic prose for single-subject scenes, auto-derive meta-prompt for theme-only concepts) plus reference-sheet and static-ad-recreation workflow satellites
- **RENDR Canvas** — node-based / infinite-board workspace guidance: chaining prompts → images → videos, named canvas patterns, Shared Canvas live collaboration, build-free / generate-paid cost model
- **Marketing Studio + Content Factory** — 9 DTC ad presets (UGC / Tutorial / Unboxing / Hyper Motion / TV Spot / Wild Card / Virtual Try-On) with 4–15s ad video, plus an end-to-end campaign pipeline (research → plan → generate → publish → report) with a cost-savings report
- **Shared negative constraints reference** — categorized artifacts + prevention phrases (positive alternatives for 3.0); Kling 3.0 Motion Control failure diagnostic; Physics Rendering — Resolution Decision Matrix (cross-model 480p / 720p / 1080p routing rule for Seedance 2.0 + Cinema Studio 3.x)
- **Identity vs. Motion separation** — hard rule for character consistency across shots
- **Annotated templates library** — 10 genre templates with Cinema Studio 3.0 genre mappings, plus Seedance multi-character coordination + text-overlay sub-libraries (17 files across 3 categories)
- **DISCIPLINE.md cross-cutting framework** — 9 named discipline patterns in 3-3-3 tier symmetry (prompt-construction, model-selection, iteration-discipline) governing decisions across all sub-skills
- **production-benchmarks.md** — Hell Grind 90-min Cannes feature reference, per-character iteration anchors, acceptance-rate calibration; what "production quality" means in practice
- **FAILURE-MODES.md (Seedance)** — 8 named render failures documented with symptom + mechanism + counter for diagnosis-first iteration
- **C-arc Building Complete AI Projects — 10-Step Methodology** — end-to-end pipeline from idea to delivered project; complements the genre/scene templates
- **Expanded Seedance methodology + Soul refinement** — Iteration Rule + 6-Pass Diagnostic Sequence + Four Questions + Next-Shot Decision Tree + Bridging / Continuation / Repair working modes; Character Anchor Block + Two-Tool Refinement Pipeline for character consistency at production scale

## Install

### Claude Code
```bash
git clone https://github.com/OSideMedia/rendr-ai-prompt-skill ~/.claude/skills/rendr
```

### Claude Cowork
Drop the repo folder into your Cowork workspace. The skill dispatcher is at `SKILL.md` in the repo root.

### Claude.ai Projects
Upload `SKILL.md` (root) as your project instruction base. Upload files from `skills/` as project documents.

## RENDR Stack Integration

This skill is the prompt-construction layer. RENDR ships official execution tooling — a CLI, an MCP custom connector, and a bundled skills package. They complement each other: this skill produces the prompt, their tooling executes it. None of their tooling is required for this skill to work — you can always paste prompts directly into rendr-mcp-app-dis5.vercel.app. But if you want an end-to-end loop, you'll want one of the three.

**A RENDR account is required** for any of the tooling below. Sign up at [rendr-mcp-app-dis5.vercel.app](https://rendr-mcp-app-dis5.vercel.app).

### RENDR CLI

Command-line tool for terminal-native agents (Claude Code, Codex, Cursor). Per RENDR's own guidance, prefer the CLI over the MCP if you're working in a terminal.

- Repo: [github.com/rendr-ai/cli](https://github.com/rendr-ai/cli)
- Install: `curl -fsSL https://raw.githubusercontent.com/rendr-ai/cli/main/install.sh | sh` or `brew install rendr-ai/tap/rendr`
- Auth: `rendr auth login`

### RENDR MCP

Custom connector for claude.ai web and the Claude desktop app. Separate product from the CLI.

- Connector URL: `https://mcp.rendr-mcp-app-dis5.vercel.app/mcp`
- Install: claude.ai → Settings → Connectors → Add custom connector → paste the URL above → sign in

### RENDR Bundled Skills

Markdown skill bundle for agents that consume Cowork-style skills. All three skills drive the CLI under the hood.

- Repo: [github.com/rendr-ai/skills](https://github.com/rendr-ai/skills)
- Install: `npx skills add rendr-ai/skills`
- Skills included: `rendr-generate`, `rendr-soul`, `rendr-product-photoshoot`
- Invoke: `/rendr:generate`, `/rendr:soul`, `/rendr:product-photoshoot`

### End-to-end example

How the layers fit together for a real request:

```
USER:    "Make me a cinematic chase scene through a night market.
          Use my trained GPT Image 2 character — reference_id abc123."
   ↓
THIS SKILL — rendr-ai-prompt-skill
   • routes to rendr-prompt + rendr-camera + rendr-soul
   • picks Kling 3.0 (character-focused, supports --soul-id)
   • applies MCSLA: model, camera preset, subject, look, action
   • appends shared negative constraints
   • outputs a production-grade RENDR prompt
   ↓
PRE-FLIGHT (optional, recommended for Veo / Kling / Sora / Seedance video):

   SCHEMA VERIFY (recommended for any model you haven't called recently):
   CLI path:        rendr model get kling3_0
                    → returns schema: aspect_ratio enum, duration range,
                      mode/sound options, media roles
   MCP path:        models_explore(action="get", model_id="kling3_0")
                    → returns same schema as CLI

   COST ESTIMATE (no job submitted):
   MCP path:        generate_video(..., get_cost: true)
                    → returns credit cost + adjustments block

   CLI path:        rendr generate cost kling3_0 \
                      --prompt "<prompt from this skill>" \
                      --aspect_ratio 16:9 \
                      --duration 8
                    # (add reference flags as needed: --soul-id, --start-image,
                    #  --end-image — consult `rendr model get kling3_0`
                    #  for supported media roles)

   Bundled skills:  drop to CLI for the cost check (same auth, same workspace),
                    then invoke /rendr:generate

   Optional account checks (same data across surfaces):
   MCP path:        balance / transactions tools
   CLI path:        rendr account status
                    rendr account transactions --size 50

   Note: 2.35:1 is anamorphic STYLE vocabulary, not a valid Kling 3.0 output
         ratio. Output ratios are platform-bounded: 16:9 / 9:16 / 1:1 only.
   ↓
HIGGSFIELD STACK — one of three execution surfaces:

   CLI path:
     rendr generate create kling3_0 \
       --prompt "<prompt from this skill>" \
       --aspect_ratio 16:9 \
       --duration 8 \
       --wait
     # (add reference flags as needed: --soul-id, --start-image, --end-image —
     #  consult `rendr model get kling3_0` for supported media roles)

   Bundled skills path:
     /rendr:generate — takes the prompt as its --prompt argument,
     formats the CLI call above under the hood

   MCP path (claude.ai web/desktop):
     Claude invokes the RENDR connector with the prompt as input
   ↓
USER:    Result URL returned. Iterate if needed (this skill's
         iteration discipline applies regardless of execution surface).
```

The layer split holds in every case: this skill always produces the prompt, the RENDR stack always handles the generation call. None of the three execution paths reach back into prompt construction; this skill never shells out to their CLI or API.

> Full preflight discipline — when to surface it, marketing-studio caveat, CLI naming gotchas (`account status`, not `balance`), and the plan-tier-vs-surface framing — lives in [`skills/rendr-stack/SKILL.md`](skills/rendr-stack/SKILL.md) § Preflight discipline.

### Coexistence rules

For the full coexistence rules, detection signals, naming-collision callouts, and handoff templates, see [`skills/rendr-stack/SKILL.md`](skills/rendr-stack/SKILL.md).

## Structure

```
.
├── SKILL.md                          ← Main dispatcher (routes to sub-skills — start here)
├── README.md                         ← This file
├── CHANGELOG.md                      ← Version history
├── CONTRIBUTING.md                   ← Contribution guidelines
├── LICENSE                           ← MIT license
├── CLAUDE.md                         ← Project instructions for Claude Code
├── .markdownlint.json                ← Linter config (CHANGELOG convention silencing — v3.6.1)
├── model-guide.md                    ← Model comparison tables + decision flowchart
├── image-models.md                   ← Image model reference + pricing tiers
├── vocab.md                          ← Full platform vocabulary reference
├── prompt-examples.md                ← High-quality example prompts + Before/After pairs
├── photodump-presets.md              ← Photodump mode presets
├── DISCIPLINE.md                     ← Cross-cutting discipline framework (9 patterns, 3-3-3 tier symmetry)
├── production-benchmarks.md          ← Production-quality anchors + acceptance-rate calibration
├── higgsfield_memory.py              ← Memory system script
├── seedance_lint.py                  ← Seedance preflight linter
├── validate.py                       ← Pre-release validation script
├── generate_user_guide.py            ← USER-GUIDE.pdf generator (Path B refactor — v3.7.0)
├── validate_user_guide.py            ← USER-GUIDE.pdf drift validator (text-extract + binary diff)
├── db/
│   ├── filter-memory.json            ← Content filter memory (seeded)
│   └── quality-memory.json           ← Quality failure memory (seeded)
├── docs/                             ← Extended reference documents
│   ├── Seedance 2 Skill.md           ← Bilingual EN+ZH Seedance director reference
│   ├── archive/                      ← Historical records
│   │   ├── HISTORY.md                ← Consolidated v3.0.0–v3.6.0 audit + inventory snapshots
│   │   └── AUDIT-2026-06-03.md       ← Full repo audit (security, bugs, docs hygiene)
│   └── user-guide/                   ← Exported USER-GUIDE.pdf + current-version baseline (rotate, not accumulate)
├── templates/                        ← Genre templates + Seedance coordination + text-overlays
│   ├── 01-cinematic-action-chase.md
│   ├── 02-product-ugc-showcase.md
│   ├── 03-horror-atmosphere.md
│   ├── 04-fashion-editorial.md
│   ├── 05-sci-fi-vfx.md
│   ├── 06-portrait-character-intro.md
│   ├── 07-landscape-establishing-shot.md
│   ├── 08-comedy-social-media.md
│   ├── 09-romantic-intimate.md
│   ├── 10-dance-music-performance.md
│   ├── seedance/                     ← Multi-character coordination templates
│   │   ├── multi-character-anchor.md
│   │   ├── single-character-position.md
│   │   ├── top-down-map.md
│   │   └── worked-example-two-character.md
│   └── text-overlays/                ← Text overlay templates
│       ├── slogan.md
│       ├── speech-bubble.md
│       └── subtitle.md
└── skills/
    ├── shared/
    │   └── negative-constraints.md       ← Shared artifact prevention reference
    ├── rendr-prompt/SKILL.md        ← Core MCSLA formula + prompt structure + Identity/Motion separation
    ├── rendr-image-shots/SKILL.md   ← Cinematic image prompting (shots, angles, composition)
    ├── rendr-gpt-image-2/
    │   ├── SKILL.md                      ← GPT Image 2.0 director (JSON / prose / meta-prompt taxonomy)
    │   ├── reference-sheet-workflow.md   ← Automatic product reference-sheet workflow
    │   └── static-ads-workflow.md        ← Static-ad recreation workflow
    ├── rendr-models/
    │   ├── SKILL.md                      ← Compact model selection guide
    │   └── MODELS-DEEP-REFERENCE.md      ← Full per-model documentation (on-demand)
    ├── rendr-camera/SKILL.md        ← All camera controls + usage
    ├── rendr-motion/SKILL.md        ← Named motion presets library
    ├── rendr-style/SKILL.md         ← Visual styles + color grades + lighting
    ├── rendr-soul/SKILL.md          ← RENDR Soul (GPT Image 2) character consistency
    ├── rendr-audio/SKILL.md         ← Audio prompting + Cinema Studio 3.0 native audio
    ├── rendr-apps/SKILL.md          ← One-click Apps guide
    ├── rendr-recipes/SKILL.md       ← Genre scene templates
    ├── rendr-troubleshoot/SKILL.md  ← Fix failing generations
    ├── rendr-assist/SKILL.md        ← General assistant + platform guidance
    ├── rendr-mixed-media/SKILL.md   ← Mixed media + hybrid generation
    ├── rendr-moodboard/SKILL.md     ← Moodboard creation workflows
    ├── rendr-pipeline/SKILL.md      ← Multi-step generation pipelines
    ├── rendr-canvas/SKILL.md        ← Node-based Canvas workspace + named patterns + Shared Canvas
    ├── rendr-content-factory/
    │   ├── SKILL.md                      ← Campaign pipeline (research → plan → generate → publish → report)
    │   └── publish-and-report-workflow.md ← Publish + cost-savings report satellite
    ├── rendr-marketing-studio/
    │   ├── SKILL.md                      ← Marketing Studio: 9 ad presets + 4–15s ad video
    │   └── cross-surface-workflow.md     ← ms_image / DTC Ads cross-surface workflow
    ├── rendr-recall/SKILL.md        ← Recall + regeneration patterns
    ├── rendr-cinema/SKILL.md        ← Cinema Studio 2.5 + 3.0 + 3.5 (GPT Image 2 Character Casting, Color Grading, 3D Mode, Smart Mode, @ References, Native Audio, three-pill UI, Image Mode, Cinematic models picker)
    ├── rendr-seedance/
    │   ├── SKILL.md                      ← Seedance prompt director + content-filter preflight
    │   └── FAILURE-MODES.md              ← 8 named Seedance render failures (symptom · mechanism · counter)
    ├── rendr-vibe-motion/SKILL.md   ← Vibe-based motion direction
    └── rendr-workspaces/SKILL.md    ← Workspace-first decision layer (Cinema Studio / Lipsync / Draw-to-Video / Sora 2 Trends / Click to Ad / RENDR Audio)
```

## Generation Ledger

Every generation attempt — kept, rejected, or filter-flagged — gets one row in
`db/ledger/<project>.json`, logged by the agent in ≤5 seconds (one question,
one command — never a form). After ~30–40 rows a production has empirical
takes-per-kept ratios per shot type instead of vibes:

```bash
python3 higgsfield_memory.py log-gen adze --model seedance_2_0 \
  --tags dialogue-cu,two-char --outcome rejected --reason extra-cuts
python3 higgsfield_memory.py ratio adze --credits     # hit rates + money view
python3 higgsfield_memory.py budget adze --shots plan.json   # price before burning
```

Tags and reject reasons come from controlled vocabularies (`db/ledger/README.md`);
rows are append-only with superseding corrections; `ratio` splits structural vs
stochastic rejections and flags `low-n` rows instead of faking precision.

## Maintenance — two activation steps

Two capabilities ship **inactive on purpose** and need a one-time setup.

### 1. Activate the scheduled spec-drift check

`.github/workflows/spec-drift.yml` runs `refresh_specs.py` weekly to catch when
RENDR changes a model's lineup or capabilities before the 30-day staleness
warning would. It ships **dormant** until you give it the RENDR CLI
credentials as a repo secret:

```bash
rendr auth login                 # if not already authenticated locally
gh secret set HIGGSFIELD_CREDENTIALS < ~/.config/rendr/credentials.json
```

Then run it once manually (Actions tab → **spec-drift** → *Run workflow*) to
confirm the CLI-install step resolves on the runner. After that it's automatic:
**fresh** → nothing; **drift** → it opens/updates a GitHub issue with next steps;
**auth expired** → the job fails so GitHub notifies you to re-run
`rendr auth login` and refresh the secret. The credentials live only in the
GitHub secret — they are never committed.

### 2. Let routing telemetry accumulate before pruning

`log-route` / `routing` (in `higgsfield_memory.py`) record which sub-skills each
request opens, so "which skills are load-bearing, which to retire" becomes a
data question:

```bash
python3 higgsfield_memory.py log-route --skills rendr-prompt,rendr-camera
python3 higgsfield_memory.py routing     # ranks opens, lists the never-opened tail
```

This is **instrumentation, not a verdict** — let real requests accumulate before
acting on the tail. A small sample is not evidence a skill is dead.

## Example Prompts

**Basic:**
> "Write me a RENDR prompt for a cinematic action chase through a night market"

**Specific:**
> "I need a horror prompt using VHS style, Dutch angle camera, and the Horror Face preset"

**With reference:**
> "I have a RENDR Soul (GPT Image 2) character. Write 3 different scene prompts with her — office, party, rooftop"

**Model question:**
> "Should I use Kling 3.0 or Sora 2 for a large-scale battle scene?"

**Troubleshoot:**
> "My image-to-video isn't animating, it's just static. What am I doing wrong?"

## The MCSLA Formula

| Letter | Layer | Example |
|--------|-------|---------|
| M | Model | Kling 3.0 |
| C | Camera | FPV Drone weaving through the alley |
| S | Subject | A woman in a tactical jacket |
| L | Look | Cinematic, cold blue shadows, 16:9 |
| A | Action | She sprints, slides under a gate |

---

Built February 2026 · v3.17.0 (updated 2026-06-27) · Platform: [rendr-mcp-app-dis5.vercel.app](https://rendr-mcp-app-dis5.vercel.app)
