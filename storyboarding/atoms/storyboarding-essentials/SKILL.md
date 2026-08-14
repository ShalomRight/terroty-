---
name: storyboarding-essentials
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

# Storyboarding Essentials (Legacy)

## Purpose
Core camera angles, movement notation, and panel layout.

---
name: storyboarding-essentials
description: "Master cinematic storyboarding, visual storytelling, framing heights, camera angles, movement arrows, 180-degree continuity rules, and script-to-panel translation based on SCAD's Storyboarding Essentials framework by Scad Creative/Benjamin Reid Phillips. Trigger whenever the user mentions storyboarding, shot composition, camera angles, 180-degree rule, animatics, panel sequencing, or visual narrative planning."
---

# Storyboarding Essentials — Visual Narrative & Pre-visualization Skill

Transform written scripts into clear, dynamic, and cinematic visual storyboards. This skill captures the core principles, mental models, decision rules, and visual conventions used by professional storyboard artists in film, animation, and commercial production.

---

## 🧠 Core Mental Models & Frameworks

### 1. The Visual Roadmap Model
- **Storyboards are not final art; they are blueprinted communication.** A storyboard panel's primary job is to communicate **staging, screen direction, depth, framing, and camera movement** to directors, cinematographers, animators, and VFX crews.
- **Form Follows Function**: Rough thumbnail sketches that clearly convey character acting and camera intent beat highly polished drawings with broken continuity.

### 2. The 180-Degree Line of Action Rule
- **The Axis of Action**: Draw an imaginary line connecting two interacting subjects. All camera setups must remain on ONE side of this 180° line to maintain visual logic and spatial orientation.
- **Crossing the Line Penalty**: Crossing the line flips left-to-right character positions and eye-lines, confusing the audience's spatial awareness.
- **Line Crossing Protocol**: To cross the line safely without disorienting viewers:
  1. Move the camera *on* the line during a continuous shot (tracking/dolly).
  2. Cut to a neutral shot directly on the line (e.g. over-the-shoulder straight down the axis or a bird's eye view).
  3. Cut to a cutaway or reaction shot of an external element before establishing the new side.
  4. Have characters explicitly cross the line in motion within the frame.

### 3. The 30-Degree Camera Shift Rule
- When cutting between consecutive shots of the same subject, change the camera angle by at least **30 degrees** or alter the focal length/framing height significantly (e.g. from Medium Shot to Close-Up).
- **Jump Cut Anti-Pattern**: Cutting between two shots with less than a 30° difference creates an unsettling, unnatural "jump" in position.

### 4. Depth & Staging Layers (Foreground, Midground, Background)
- Flat storyboards kill visual immersion. Every panel must establish depth through three distinct visual planes:
  1. **Foreground (FG)**: Frames the action, adds scale (e.g. over-the-shoulder, doorframe).
  2. **Midground (MG)**: Contains the primary character action and focal point.
  3. **Background (BG)**: Establishes environment, atmosphere, and spatial context.

---

## 🎯 Framing Heights & Camera Angles Matrix

| Framing Height | Abbreviation | Visual Scope | Primary Story Function |
| :--- | :--- | :--- | :--- |
| **Extreme Long Shot** | `ELS` | Distant environment, human figure tiny | Establishes epic scale, isolation, or grand setting |
| **Long Shot / Full Shot** | `LS` / `FS` | Whole body head-to-toe with environment | Establishes physical relationships and full-body movement |
| **Medium Long Shot** | `MLS` / `Cowboy` | Knees to top of head | Classic Western stance; reveals character plus waist weapon/action |
| **Medium Shot** | `MS` | Waist to top of head | Standard dialogue and interaction framing |
| **Medium Close-Up** | `MCU` | Chest/shoulders to top of head | Focuses on emotion while retaining subtle gesture context |
| **Close-Up** | `CU` | Chin to top of head | Emphasizes intense emotion, dialogue nuances, or key decisions |
| **Extreme Close-Up** | `ECU` | Eyes only, detail of object, or hand action | High drama, tension, key prop revelation, or realization |

### Camera Angles & Emotional Language
- **Eye-Level Angle**: Neutral, objective, grounded perspective.
- **Low Angle (Up-Shot)**: Camera looks up at subject → makes subject appear powerful, intimidating, heroic, or imposing.
- **High Angle (Down-Shot)**: Camera looks down at subject → makes subject appear vulnerable, small, weak, or overwhelmed.
- **Dutch Angle / Tilt**: Horizon line is sloped diagonally → signals disorientation, tension, psychological instability, or chaos.
- **Bird’s-Eye View (God’s Eye)**: Directly top-down → spatial layout clarity, tactical overview, or cosmic detachment.
- **Worm’s-Eye View**: Extreme ground-level angle → dramatically exaggerates height and motion.

---

## 🏹 Arrow & Movement Conventions

```
   CHARACTER MOTION              CAMERA PAN / TILT              CAMERA ZOOM / DOLLY
 ┌──────────────────┐          ┌──────────────────┐           ┌──────────────────┐
 │  Solid Arrow ──► │          │ Open Arrow ══►   │           │ Inward / Outward │
 │  Shows character │          │ Indicates pan,   │           │ Frame box lines  │
 │  walking/running │          │ tilt, or crane   │           │ with directional │
 └──────────────────┘          └──────────────────┘           └──────────────────┘
```

1. **Character Motion**: Solid white or black arrows inside the panel indicating direction of character walk/running.
2. **Camera Panning/Tilting**: Open block arrows across panel borders (`══►`).
3. **Zoom In / Zoom Out**: Nested frame boxes with arrows connecting corners to show framing transition.
4. **Track / Dolly**: Arrows leading into or out of the Z-axis (depth).

---

## 🚫 Common Anti-Patterns to Avoid

- ❌ **The Talking Heads Trap**: Relying only on medium two-shots with static framing during long dialogue scenes.
- ❌ **Breaking the 180° Axis**: Flipping screen direction across cuts without a neutralizing shot or moving line.
- ❌ **Flat Grid Staging**: Placing characters parallel to the camera plane without foreground elements or perspective depth.
- ❌ **Ambiguous Movement**: Drawing character motion without directional arrows or screen direction consistency.
- ❌ **Jump Cuts**: Changing camera setup by less than 30° between consecutive cuts.

---

## 📂 Chapter Reference Index

Detailed guides, step-by-step exercises, case studies, and image figure specs are broken down into on-demand chapter reference files:

- [Chapter 1: What is Storyboarding?](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch01-what-is-storyboarding.md)
- [Chapter 2: Interpreting the Written Word & Script Breakdowns](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch02-interpreting-the-written-word.md)
- [Chapter 3: Rendering, Thumbnailing & Compositing](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch03-rendering-and-thumbnailing.md)
- [Chapter 4: Aspect Ratios, Panel Conventions & Insert Shots](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch04-principles-elements-conventions.md)
- [Chapter 5: Continuity, 180° Rule & Building Tension](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch05-continuity-and-the-180-rule.md)
- [Chapter 6: Camera Framing Heights & Angles](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch06-framing-heights-and-camera-angles.md)
- [Chapter 7: Camera Movement, Animatics & Motion Arrow Calls](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch07-camera-movement-and-animatics.md)
- [Chapter 8: Pitching Storyboards & The Martini Shot](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/chapters/ch08-pitching-and-the-martini-shot.md)

---

## 📚 Supporting Resources

- [Glossary of Terms](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/glossary.md)
- [Visual Storyboarding Patterns](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/patterns.md)
- [Quick Reference Cheatsheet](file:///Users/shalomsutherland/Documents/Books2Skill/skills/storyboarding-essentials/cheatsheet.md)

