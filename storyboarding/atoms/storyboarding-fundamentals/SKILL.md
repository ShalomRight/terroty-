---
name: storyboarding-fundamentals
version: 2.0.0
tier: atom
domain: storyboarding
status: active
agent: ["Agent 6 (Storyboard Artist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_shotlist"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Storyboarding Fundamentals (180° Rule & Shot Grammar)

## Purpose
Enforces the 180° Axis of Action, shot sizing as emotional compression, and motion arrow notation.

---
name: storyboarding-fundamentals
description: >
  Professional storyboarding skill built from "Storyboarding Essentials" by
  Dave Harland Rousseau. Covers visual script breakdown, shot sizing, the 180°
  axis rule, camera movement notation, animatics, and pitch technique.
  All figure descriptions are vision-generated and caption-grounded from 409
  original book illustrations.
version: 2.0
source_book: "Storyboarding Essentials — Dave Harland Rousseau"
source_file: "books/Filmmaking e-Books/Storyboarding Essentials.epub"
image_count: 409
previous_skill: storyboarding-essentials
---

# Storyboarding Fundamentals

A complete, image-grounded storyboarding skill. Storyboarding is the art of translating a written screenplay into a panel-by-panel visual plan that communicates camera setup, character staging, movement, and emotional tone to every member of a film or animation production team.

This skill differs from its predecessor (`storyboarding-essentials`) in one critical way: **every figure specification is grounded in the book's real extracted image crops and text captions**, not written from memory. Use `chapters/` files to look up specific figures by their actual filename.

---

## Core Mental Models

These five concepts carry the entire discipline. Master them before studying anything else.

### 1. The Storyboard as a Translation Layer
A storyboard converts *written intent* into *visual instruction*. The storyboard artist's job is not to draw beautifully — it is to make production decisions (camera position, lens, framing height, movement) visible before they cost money.

### 2. The 180° Axis of Action
Every scene with two or more characters has an invisible line connecting them — the **line of action**. All cameras must stay on the same side of this line. Crossing it reverses character positions on screen, disorients the viewer, and destroys spatial logic. This rule applies to dialogue scenes, action sequences, and single-character scenes with strong movement vectors.

### 3. Shot Size as Emotional Compression
Shot size is not decorative — it controls how much information and emotional weight the viewer receives. Progressively tightening from ELS → LS → MS → MCU → CU → ECU across a sequence escalates tension mechanically. Cutting to a wider shot releases it. Every shot size decision is an emotional decision.

### 4. Camera Motion ≠ Character Motion
These must be notated separately in every panel. A solid arrow (`──►`) means the character moves. An open block arrow (`══►`) means the camera pans. Corner brackets on the frame mean zoom. Confusing these on a production board causes expensive misunderstandings on set.

### 5. Thumbnailing Before Drawing
Never draw a final panel without first sketching 4–6 small 2×3" thumbnail alternatives. The thumbnail pass is where composition, depth, and staging problems are solved cheaply. The final drawing pass is only for communication — the problem should already be solved.

---

## Quick Reference Tables

### Shot Sizes
| Code | Name | Framing |
| :--- | :--- | :--- |
| ELS | Extreme Long Shot | Environment dominates; character tiny or absent |
| LS | Long Shot | Full head-to-toe figure |
| MLS | Medium Long Shot | Knees upward ("Cowboy Shot") |
| MS | Medium Shot | Waist upward |
| MCU | Medium Close-Up | Chest/shoulders upward |
| CU | Close-Up | Chin to forehead |
| ECU | Extreme Close-Up | Eyes, mouth, or single object detail only |

> **Never crop at joints.** Cut above or below knees and elbows — not on them.

### Camera Angles & Emotional Subtext
| Angle | Position | Emotional Effect |
| :--- | :--- | :--- |
| Eye-Level | At subject's eye height | Neutral, objective |
| Low Angle | Below eye, looking up | Power, dominance, heroism |
| High Angle | Above eye, looking down | Vulnerability, weakness |
| Dutch Angle | Camera rolled 15–45° | Unease, danger, instability |
| Bird's Eye | Directly overhead | God-like, observational |
| OTS | Behind character's shoulder | Conversational intimacy |
| POV | At character's eye position | Subjective identification |

### Motion Arrow Notation
| Arrow | Meaning |
| :--- | :--- |
| `──►` Solid | Character / subject movement |
| `══►` Open block | Camera pan (horizontal) |
| `↕` Open vertical | Camera tilt (up/down) |
| `[frame corners]` | Zoom in / Zoom out |
| `~~~` Curved | Camera arc / crane / orbital |

---

## Chapter Index

> Load a chapter file when you need detail on that topic. Each chapter contains real figure specifications sourced from the book's 409 illustrations.

| Chapter | Title | Core Topics |
| :--- | :--- | :--- |
| [ch01](chapters/ch01-what-is-storyboarding.md) | What Is Storyboarding? | Definition, types, production workflow |
| [ch02](chapters/ch02-interpreting-the-written-word.md) | Interpreting the Written Word | Script breakdown, spec vs shooting scripts |
| [ch03](chapters/ch03-rendering-and-thumbnailing.md) | Rendering & Thumbnailing | 3-tone values, thumbnail process, VFX compositing |
| [ch04](chapters/ch04-principles-elements-conventions.md) | Principles, Elements & Conventions | Aspect ratios, panel anatomy, insert shots |
| [ch05](chapters/ch05-continuity-and-the-180-rule.md) | Continuity & the 180° Rule | Axis of action, screen direction, neutralizing shots |
| [ch06](chapters/ch06-framing-heights-and-camera-angles.md) | Framing Heights & Camera Angles | Shot sizes, angle subtext, headroom rules |
| [ch07](chapters/ch07-camera-movement-and-animatics.md) | Camera Movement & Animatics | Pan/tilt/dolly/zoom/crane, rack focus, animatics |
| [ch08](chapters/ch08-pitching-and-the-martini-shot.md) | Pitching & the Martini Shot | Pitch performance, sequence audit, portfolio |

---

## Supporting References

- [cheatsheet.md](cheatsheet.md) — Quick-reference tables, pro checklist, panel labeling format
- [glossary.md](glossary.md) — Full A–Z term definitions sourced from the book's own text
- [patterns.md](patterns.md) — Canonical storyboarding patterns with real figure anchors

---

## Image Coverage

- **Total figures extracted**: 409
- **Tier 1 figures (full spec)**: 329
- **Tier 2 figures (brief spec)**: 76
- **Tier 3 figures (decorative, skipped)**: 14
- **Vision pass failures**: 0

---

## Validation Status

- [x] `validate_image_refs.py` passed with 0 broken references
- [x] Image reference coverage verified
- [x] All chapter files link to real figure images in `images/`


# Storyboard Grammar, The 180° Rule & Motion Notation

**Skill Reference:** `rendr-storyboard-studio`  
**Purpose:** Foundational visual grammar and camera staging principles grounded in Rousseau's *Storyboarding Essentials*.

---

## 1. The 180° Axis of Action (Line of Action)

In any scene with two or more interacting characters or a moving subject:
1. Draw an invisible axis line between Character A and Character B.
2. Place all cameras strictly on **one side of the line**.
3. Crossing the line causes **jump cuts and reverse eye-lines**, making it appear that characters have switched places in space.
4. **How to cross legally:** Only cross if the camera moves across the line on screen in a continuous dolly shot, or if an neutral cutaway shot (e.g. extreme wide or direct overhead bird's eye) is inserted between cuts.

---

## 2. Camera Motion vs. Subject Motion Notation

Every storyboard panel must distinguish what is moving:

| Symbol | Meaning | Example Application |
|---|---|---|
| `──►` Solid Arrow | **Subject Movement** | Character walks from left to right across frame. |
| `══►` Open Arrow | **Camera Pan / Track** | Camera moves laterally to follow character. |
| `[ ⬚ ]` Frame Brackets | **Camera Zoom / Push** | Framing pushes in from MS to tight CU. |
| `~~~` Curved Arrow | **Arc / Crane / Orbital** | Camera swoops around product in 3D space. |
| `↕` Vertical Open | **Camera Tilt / Pedestal** | Camera cranes upward from floor to ceiling. |

---

## 3. Thumbnailing Workflow

Before generating finalized image prompts:
1. Sketch out 4–6 fast thumbnail options to solve composition, balance, and negative space.
2. Verify eye-line vectors and third-lines.
3. Lock the visual beats before committing to full high-resolution generation.

