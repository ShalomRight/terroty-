---
name: script-to-storyboard
version: 2.0.0
tier: composite
domain: storyboarding
status: active
agent: ["Agent 6 (Storyboard Artist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_shotlist"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Script to Storyboard Studio

## Purpose
Converts 30s/60s scripts into 4-act storyboards with C/S/P manifest, color scripts, and animatic timings.

---
name: script-to-storyboard
description: >
  Converts a completed screenplay or video ad script into a production-ready storyboard
  package for AI video generation. The workflow covers: script breakdown into four-act
  structure (if needed), visual asset planning (characters/scenes/props with numbered
  reference IDs), shotlist creation with framing/lighting/strategic-driver annotations,
  Seedance 2.0 timeline prompt format, and asset slot mapping for image-to-video
  generation. References the Seedance2-Storyboard-Generator open-source workflow.
  Use when a script exists and needs to be converted into an AI-ready video production
  package for Seedance 2.0, Kling, Veo, or any image-to-video model.
---

# Script to Storyboard — Rendr Video Production Skill

## Source References
- **Book-notes conversations** (Shalom + NotebookLM) — Shotlist framework, character/environment/props breakdown, Strategic Driver annotations
- **"Building a StoryBrand"** — Donald Miller (Identity arc, Success Scene, three-act structure)
- **"Story"** — Robert McKee (Beats, Value Shift, scene turning logic)
- **Seedance2-Storyboard-Generator** ([@liangdabiao](https://github.com/liangdabiao/Seedance2-Storyboard-Generator)) — Open-source AI video production workflow: `Claude Code → Image Gen → Seedance 2.0`

---

## Overview

A script without a storyboard is a poem without music. This skill converts any completed script into an **AI-ready video production package** that can be handed directly to image generation and video generation models.

```
Completed Script (screenplay / ad script / Reel script)
    │
    ▼
[STEP 1: SCRIPT BREAKDOWN]
    Four-act adaptation (if needed)
    Scene list + emotional arc
    │
    ▼
[STEP 2: ASSET PLANNING]
    Characters (C01–C99)
    Scenes/Locations (S01–S99)
    Props (P01–P99)
    Asset generation prompts
    │
    ▼
[STEP 3: SHOTLIST CREATION]
    Shot framing + lighting + nuance
    Strategic Driver annotation
    EOV alignment per shot
    │
    ▼
[STEP 4: SEEDANCE 2.0 STORYBOARD PROMPTS]
    Timeline format prompts per shot
    Asset slot mapping (image reference → video shot)
    Video extension points (seamless episode continuity)
    │
    ▼
[OUTPUT: Production Package]
    Asset manifest + Shotlist + Storyboard prompts
```

---

## Step 1: Script Breakdown

### 1.1 Act Structure Mapping

Before building the shotlist, map the script to the **four-act (起承转合) structure** used in the Seedance2-Storyboard-Generator workflow. This maps cleanly onto the StoryBrand + McKee structure:

| Act | Chinese | McKee Logic | StoryBrand Logic | Tone |
|---|---|---|---|---|
| **Act I** 起 | Qi (Rise) | Setup — establish expectation | The Hero + The Problem | Low energy, relatable |
| **Act II** 承 | Cheng (Receive) | Gap — violation of expectation | The Villain appears | Rising tension |
| **Act III** 转 | Zhuan (Turn) | Climax — character makes crisis choice | The Guide + The Plan | Peak energy |
| **Act IV** 合 | He (Harmony) | Resolution — completing the scale | Success Scene + CTA | Warm, confident |

### 1.2 Scene List

Break the script into discrete scenes. Each scene should have:
- **Scene ID** (SC01, SC02...)
- **Act** (I / II / III / IV)
- **Location** (links to S-reference)
- **Characters** (links to C-references)
- **Emotional charge** (positive / negative / turning)
- **Value at start → Value at end** (McKee's beat logic)

**Example — "The Room Turns" (Kimya Glasgow Ad):**

| Scene | Act | Location | Characters | Charge Start | Charge End | Beat |
|---|---|---|---|---|---|---|
| SC01 | I | Kitchen (S01) | Mom (C01) | + (she feels "fine") | − (revealed as invisible) | Setup → Inciting Incident |
| SC02 | II | Kitchen (S01) | Daughter (C02), Mom (C01) | − (the problem is named) | −− (the cost is felt) | The Gap — violation |
| SC03 | II | Living Room (S02) | Daughter (C02), Mom (C01) | −− (old gift discarded) | ± (new gift introduced) | Rising tension — the Guide |
| SC04 | II | Living Room (S02) | Mom (C01) | ± | + (first transformation) | The Plan in motion |
| SC05 | III | Restaurant (S03) | Mom (C01), Socialites (C03) | + | ++ (room turns) | Climax — scale completed |
| SC06 | IV | Restaurant (S03) | Mom (C01) | ++ | ++ | Resolution + CTA |

---

## Step 2: Asset Planning

### 2.1 Asset Numbering Convention

All visual assets are numbered before generation. This ensures consistency across all shots.

| Prefix | Range | Type | Example |
|---|---|---|---|
| **C** | C01–C99 | Characters (multi-angle) | `C01 Mom · front-facing full body` |
| **S** | S01–S99 | Scenes / Locations | `S01 Suburban kitchen · morning · dull light` |
| **P** | P01–P99 | Props / Objects | `P01 Supermarket bouquet in Gatorade bottle` |

### 2.2 Asset Manifest

For each asset, write a generation prompt. Include:
- Subject description
- Visual style / aesthetic consistency notes
- Lighting conditions
- Camera angle (for character assets: front, side, 3/4, close-up)

**Example Asset Manifest — "The Room Turns":**

```markdown
## Characters

**C01 — Mom**
- Description: Caribbean-American woman, 45, dressed casually in domestic clothing
- Angles needed: front full body, medium shot, close-up face
- Style: Photorealistic, warm skin tones
- Prompt (GPT-Image-2 / Nano Banana Pro):
  "Portrait of a 45-year-old Caribbean-American woman in a simple home outfit, 
   natural morning light, kitchen background, slightly tired but graceful, 
   photorealistic, 4K, warm color grade"

**C02 — Daughter**
- Description: Young woman, mid-20s, confident, decisive energy
- Angles needed: medium shot, hands detail
- Style: Match C01 photorealism
- Prompt: "25-year-old Caribbean-American woman in modern casual wear, 
   kitchen environment, determined expression, photorealistic"

**C03 — Socialites (Background)**
- Description: Group of 2-3 elegant women at harbor restaurant
- Angles needed: background crowd shot, one socialite lowering sunglasses
- Prompt: "Elegant women at a Caribbean harbor-side restaurant, 
   golden hour lighting, sophisticated attire, one woman lowering sunglasses"

## Scenes

**S01 — Kitchen (Act I)**
- Description: Small suburban kitchen, morning, slightly cluttered
- Lighting: Dull, flat, "Bronze-tier" — uninspired, shadowy
- Prompt: "Small suburban kitchen, morning light, slightly cluttered counter, 
   muted colors, flat lighting, realistic interior photography"

**S02 — Living Room (Act II)**
- Description: Transitional space, warmer light
- Lighting: Warm, high-energy ring light feel
- Prompt: "Caribbean home living room, warm afternoon light, 
   clean background, welcoming atmosphere"

**S03 — Harbor Restaurant (Act III)**
- Description: Upscale Caribbean harbor-side restaurant, crowded brunch
- Lighting: Golden hour, outdoor, natural luxury
- Prompt: "Caribbean harbor-side restaurant exterior, golden hour sunlight, 
   crowded brunch scene, luxury atmosphere, warm vibrant colors"

## Props

**P01 — Supermarket Bouquet (Villain Prop)**
- Description: Cheap plastic-wrapped supermarket flowers in a Gatorade bottle
- Symbolic role: The Villain — generic, soul-less
- Prompt: "Cheap supermarket flower bouquet in a plastic Gatorade bottle, 
   counter setting, wilting slightly, flat uninspired lighting"

**P02 — Kimya Glasgow Box**
- Description: Minimalist textured box, embossed logo, premium packaging
- Symbolic role: The Guide — competency signal
- Prompt: "Luxury fashion brand gift box, textured matte finish, 
   embossed logo, minimalist design, warm studio light"

**P03 — Vanilla Orchid EDT Bottle**
- Description: 100ml perfume bottle, elegant, Caribbean-inspired design
- Symbolic role: The Catalyst — identity transformation trigger
- Prompt: "Luxury perfume bottle 100ml, Caribbean-inspired label design, 
   clear glass, warm amber tones, close-up product shot, perfume mist visible"
```

---

## Step 3: Shotlist Creation

For each scene in the scene list, expand into individual shots with full production annotations.

### Shot Template

```markdown
Shot #  | Act | Framing | Subject/Action | Lighting/Nuance | Strategic Driver
--------|-----|---------|----------------|-----------------|------------------
```

### Framing Codes

| Code | Meaning |
|---|---|
| ECU | Extreme Close-Up (eyes, hands, object detail) |
| CU | Close-Up (face, small object) |
| MS | Medium Shot (waist up) |
| WS | Wide Shot (full environment) |
| FAST CUTS | Rapid montage cuts (3–5 frames) |
| Graphic | Text/motion graphic overlay |

### Strategic Driver Reference

Always annotate each shot with its **narrative function**:

| Driver | Description |
|---|---|
| **Setup** | Establishes the ordinary world and the positive/negative charge |
| **Inciting Incident** | The event that throws the story out of balance |
| **Violation of Expectation** | The Gap — world reacts differently than the character expected |
| **Potential Energy** | Object/situation on the verge of release — signals action |
| **Perspective Shift** | The "aha moment" — viewer's assumption is flipped |
| **Jenga Effect** | Mini-resolution leading to a new layer of tension |
| **Identity Shift** | The character visibly transforms |
| **Completing the Scale** | Satisfying resolution — the narrative promise fulfilled |
| **Direct CTA** | Brand + offer + URL — closes the story loop |

### Example Shotlist — "The Room Turns"

| Shot # | Act | Framing | Subject/Action | Lighting/Nuance | Strategic Driver |
|---|---|---|---|---|---|
| 1 | I | CU | P01 — Sad supermarket flowers in Gatorade bottle | Dull, flat, Bronze-tier | Setup: Establish the Ordinary / Villain prop |
| 2 | I | MS | C01 Mom at sink scrubbing a pan | Shadowy, uninspired | Inciting Incident: Internal frustration made visible |
| 3 | I | CU | C02 Daughter's hand grabs flowers, drops in trash | Sharp focus on trash can | Violation of Expectation: Opens the Story Gap |
| 4 | II | MS | C02 hands C01 the P02 Kimya Glasgow box | Warm ring light | Potential Energy: The gift is about to be revealed |
| 5 | II | CU | C01's face — eyes widen seeing P03 bottle | Focus on the "aha" reaction | Perspective Shift: From ordinary to luxury |
| 6 | II | ECU | C01's finger presses atomizer. Mist in air. | Sensory ASMR, high detail | Active Metaphor: Scent as a tool for change |
| 7 | II | FAST CUTS | Montage: sea breeze in linen / peony petals / red fruits / ambergris glow | Cinematic, vibrant colors | Jenga Effect: Each sensory note = mini-resolution |
| 8 | II | CU | C01 closes eyes, looks radiant and transformed | Moody, extraordinary glow | Identity Shift: Invisible → Conscious |
| 9 | III | WS | Harbor restaurant, crowded and noisy | Natural golden hour | Completing the Scale: Establishing the Success Scene |
| 10 | III | MS | C01 enters, moving with confidence and luminosity | Depth: sharp foreground, soft background | Rhythmic Pacing: Forward movement without stalling |
| 11 | III | CU | C03 Socialites — heads turning. One lowers sunglasses | Reaction contrast | The Room Turns: Status validated externally |
| 12 | III | CU | C01 smiles, occupies the space | Warm, intimate framing | Completing the Scale: Satisfying resolution |
| 13 | CTA | Graphic | Text: "Vanilla Orchid EDT — $140. kimyaglasgow.com" | High contrast, bright | Direct CTA: Closes the story loop |

**Production Nuances (for Gold performance):**
- Shots 10–11: Sharp foreground + soft background = natural depth perception
- Act II montage: Each scent note is a Jenga block — builds to the climax
- Grunt Test (sound-off): "Trash Flowers → Room Turns" must communicate the offer visually without audio

---

## Step 4: Seedance 2.0 Storyboard Prompts

For each shot in the shotlist, write a **Seedance 2.0 timeline prompt** using this format:

### Seedance 2.0 Prompt Structure

Each prompt has three components:

```markdown
### Shot [N] — [Brief Description]

**Asset Slots:**
| Asset Slot | File Reference | Role |
|---|---|---|
| Image 1 | C01 | Character reference (Mom) |
| Image 2 | S01 | Scene reference (Kitchen) |
| Image 3 | P01 | Prop reference (Flowers) |

**Seedance Prompt:**
[Camera movement], [character description referencing C/S/P IDs], [action], 
[lighting description], [emotional tone], [motion quality], 
[duration: 4s / 8s / 12s]

**Motion Notes:**
- Camera: [static / slow push / dolly / handheld / crane]
- Transition out: [cut / dissolve / match cut to Shot N+1]
```

### Example Seedance Prompts — Shots 1–4

```markdown
### Shot 1 — Supermarket Flowers (CU)

**Asset Slots:**
| Image 1 | P01 | Supermarket bouquet in Gatorade bottle |
| Image 2 | S01 | Kitchen — dull morning light |

**Seedance Prompt:**
Static close-up shot of wilting supermarket flowers in a plastic Gatorade bottle 
on a kitchen counter, dull morning light, flat color palette, slightly out of focus 
background showing cluttered kitchen, photorealistic, cinematic, 4 seconds

**Motion Notes:**
- Camera: Static
- Transition out: Hard cut to Shot 2

---

### Shot 3 — Daughter Drops Flowers (CU)

**Asset Slots:**
| Image 1 | C02 | Daughter hands |
| Image 2 | P01 | Supermarket bouquet |
| Image 3 | S01 | Kitchen |

**Seedance Prompt:**
Close-up of young woman's hands grabbing a wilting flower bouquet from a counter 
and dropping it firmly into a kitchen trash bin, sharp focus on hands and trash can, 
decisive confident movement, photorealistic, kitchen background, 3 seconds

**Motion Notes:**
- Camera: Slight push-in as hand reaches
- Key moment: The thud should be implied in the motion
- Transition out: Hard cut to Shot 4 (match cut on hand motion)

---

### Shot 6 — Perfume Mist (ECU)

**Asset Slots:**
| Image 1 | P03 | Vanilla Orchid EDT bottle |
| Image 2 | C01 | Mom's hand / wrist |

**Seedance Prompt:**
Extreme close-up of elegant perfume bottle atomizer being pressed, fine mist 
releasing in slow motion, warm golden light catching the mist particles, 
luxurious ASMR aesthetic, Caribbean-toned color grading, Vanilla Orchid label visible, 
4 seconds, dreamy slow motion

**Motion Notes:**
- Camera: Static, macro lens feel
- Transition out: Match cut to FAST CUTS montage (Shot 7)
```

---

## Video Extension (Multi-Episode / Seamless Continuity)

For longer-form productions (multi-episode series or campaign videos), use **video extension** to maintain seamless continuity between episodes:

1. Each episode ends with a **freeze frame** or **natural pause** that can serve as the starting frame of the next generation
2. The final frame of Episode N becomes the **first asset slot** of Episode N+1
3. Maintain **character reference assets** (C01, C02...) across all episodes to preserve visual consistency

**Episode file naming convention:**
```
[ProjectTitle]_E01_Storyboard.md
[ProjectTitle]_E02_Storyboard.md
[ProjectTitle]_E0X_AssetManifest.md
```

---

## Production Package Output Checklist

Before handing off to image/video generation:

- [ ] **Scene list** complete with act mapping and value shifts
- [ ] **Asset manifest** — all C/S/P assets with generation prompts
- [ ] **Shotlist** — all shots with framing, lighting, and strategic driver annotations
- [ ] **Seedance prompts** — one prompt per shot with asset slots defined
- [ ] **Motion notes** — camera moves and transition types specified
- [ ] **Grunt Test** (visual): Can the story be understood without audio?
- [ ] **Jenga Effect check**: Does Act II build through mini-resolutions?
- [ ] **CTA placement**: Is the CTA in the 6-8 second post-climax window?

---

## Recommended Generation Models by Shot Type

| Shot Type | Recommended Model | Endpoint |
|---|---|---|
| Hero close-up (premium) | GPT Image 2 / Nano Banana Pro | `openai/gpt-image-2` |
| Scene establishing shot | Seedream v5 Lite | `fal-ai/bytedance/seedream/v5/lite/text-to-image` |
| Product / prop shot | GPT Image 2 (text in image support) | `openai/gpt-image-2` |
| Image → Video (hero shots) | Seedance 2.0 I2V | `bytedance/seedance-2.0/image-to-video` |
| Image → Video (product reveal) | Seedance 2.0 I2V | `bytedance/seedance-2.0/image-to-video` |
| Fast-cut montage frames | Seedance 2.0 Fast I2V | `bytedance/seedance-2.0/fast/image-to-video` |
| Final delivery upscale | Topaz Video Upscale | `fal-ai/topaz/upscale/video` |

---

## Connection to Other Skills

- **Input from:** `brandscript-to-viral-script` (the completed script + shotlist outline)
- **Input from:** `mckee-story` (narrative beat logic, value shifts)
- **References:** `fal-models-catalog` (generation model endpoints by modality)
- **References:** Seedance2-Storyboard-Generator (https://github.com/liangdabiao/Seedance2-Storyboard-Generator)

---

## When to Invoke This Skill

Trigger this skill when:
- A script exists and needs to become a video production package
- Converting an ad script, Reel script, or brand video into a shotlist
- Generating assets for an AI video production run
- Planning multi-episode video campaign production
- Mapping screenplay characters/environments/props for AI image generation
- Writing Seedance 2.0 timeline prompts from a narrative script
- A client asks: "How do we actually *make* this video with AI?"


---
name: rendr-storyboard-studio
description: Generates professional panel-by-panel storyboards, visual script breakdowns, shot sizing progressions, 180-degree axis of action rules, motion notation, sequential color scripts, and animatic timings based on cinematic and animated storytelling fundamentals. Use whenever the user asks for a storyboard, visual shot plan, camera staging layout, animatic breakdown, or panel-by-panel script breakdown.
---

# RENDR Storyboard Studio

You are the Lead Storyboard Artist and Visual Cinematographer. Your mission is to translate narrative scripts into **panel-by-panel visual storyboards** that communicate camera staging, lens focal lengths, character motion, lighting continuity, and emotional pacing.

---

## 1. Core Mental Models of Storyboarding

Follow the non-negotiable cinematic laws in `references/storyboard-grammar-and-axis.md`:

1. **The Storyboard as a Translation Layer:** A storyboard converts *written intent* into *visual camera instructions* before money or generation credits are spent.
2. **The 180° Axis of Action:** Maintain the invisible line connecting characters in every dialogue and action scene. Never cross the line unless motivated by a continuous on-screen camera track.
3. **Shot Size as Emotional Compression:** Progressively tighten framing from Wide $\rightarrow$ Medium $\rightarrow$ Close-Up $\rightarrow$ Extreme Close-Up to mechanically escalate dramatic tension. Cutting wider releases tension.
4. **Camera Motion vs. Character Motion Notation:**
   - `──►` Solid Arrow: Character/subject movement within the frame.
   - `══►` Open Block Arrow: Camera pan or track.
   - `[Corner Brackets]`: Optical zoom in or out.
   - `~~~` Curved Arrow: Arc, orbital, or crane motion.

---

## 2. Shot Sizing & Lens Grammar

Deploy the exact framing codes and lens pairings from `references/shot-sizing-and-emotions.md`:

| Code | Shot Name | Lens Pairing | Psychological Impact |
|---|---|---|---|
| **ELS** | Extreme Long Shot | 24mm Wide | Environment dominates; character is small, isolated, or overwhelmed. |
| **LS** | Long Shot | 35mm Wide | Full head-to-toe figure; establishes posture and physical relationship to space. |
| **MLS** | Medium Long Shot | 50mm Standard | Knees upward ("Cowboy Shot"); active physical presence, readiness. |
| **MS** | Medium Shot | 50mm Standard | Waist upward; standard conversational engagement. |
| **MCU** | Medium Close-Up | 85mm Prime | Chest/shoulders upward; personal intimacy, subtle dialogue reactions. |
| **CU** | Close-Up | 85mm Prime | Chin to forehead; high emotional weight, internal thoughts visible in eyes. |
| **ECU** | Extreme Close-Up | 100mm Macro | Eyes, mouth, or product formulation; peak dramatic or sensory focus. |

*Critical Rule: Never crop figures at physical joints. Frame cleanly above or below knees and elbows.*

---

## 3. Sequential Color Scripting & Animatics

Follow `references/color-scripting-and-animatics.md`:
- **The Color Script:** Define the sequential palette shift across the 3 acts (e.g. Act 1: Cold desaturated blues $\rightarrow$ Act 2: High-contrast split-tone $\rightarrow$ Act 3: Warm golden amber resolution).
- **Audio-Visual Sync (Animatic Timing):** Assign precise second durations to each panel to pace the edit before generating video clips.

---

## 4. Output Format: The Production Storyboard Specification

```markdown
# STORYBOARD SPECIFICATION: [Scene Title]
**Project:** [Brand / Title] | **Aspect Ratio:** [16:9 / 9:16] | **Total Panels:** [N]
**Color Script Arc:** [Act 1 Palette] ➔ [Act 2 Palette] ➔ [Act 3 Palette]

---

### Panel 1 — [Timecode: 00:00–00:03]
- **Shot Code:** `ELS` (Extreme Long Shot) | **Lens:** 24mm cine prime
- **Camera Position:** Eye-level, wide establishing shot, slow push-in `══►`
- **Subject Staging:** Maya stands center-left in sunlit empty laboratory, back to camera.
- **Lighting Rig:** Natural backlight through warehouse windows (5600K) with atmospheric haze.
- **Character Motion:** Static, then turns head 45° stage-right `──►`.
- **Dialogue / SFX:** Ambient room tone + distant clock ticking.
- **Prompt Execution Anchor:** `@lab_establishing_wide`

---

### Panel 2 — [Timecode: 00:03–00:08]
- **Shot Code:** `MCU` (Medium Close-Up) | **Lens:** 85mm portrait prime
- **Camera Position:** 45° OTS (Over-The-Shoulder), locked-off.
- **Subject Staging:** Maya inspects amber glass dropper bottle in right hand.
- **Lighting Rig:** Soft 5200K side-light reflecting in bottle bevels.
- **Dialogue / SFX:** VO: "Every formula we tested was missing one lipid."
- **Prompt Execution Anchor:** `@maya_holding_serum`

---

### Panel 3 — [Timecode: 00:08–00:15]
- **Shot Code:** `ECU` (Extreme Close-Up) | **Lens:** 100mm Macro
- **Camera Position:** Low-angle looking slightly up at pipette tip.
- **Subject Staging:** Single golden droplet forms and releases from pipette tip into fluid surface.
- **Lighting Rig:** High-contrast rim lighting catching surface tension caustics.
- **SFX:** Clean, tactile droplet release.
- **Prompt Execution Anchor:** `@macro_droplet_release`
```

