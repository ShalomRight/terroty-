# Storyboarding Essentials — Reusable Visual Patterns

> A library of canonical storyboarding patterns — each with a problem, solution, structure, and image prompt spec for LLM reproduction or evaluation.

---

## Pattern 001: The Establishing → Master → Coverage Sequence

### Problem
Audiences need spatial orientation at the opening of a new scene before being placed into intimate shots.

### Solution
Open every new scene with a **wide establishing shot**, cut to a **master medium shot**, then proceed to **coverage angles** (OTS, CU, reaction shots).

### Structure
```
[ELS or LS — Establishing]
       ↓
[MS or MLS — Master Shot]
       ↓
[OTS/CU/Reaction — Coverage]
```

### Image Prompt Spec
**Type**: 3-panel scene-opening sequence  
**Scene**: urban apartment exterior, then interior, then character dialogue  
**Subject**: Panel 1 ELS of city block with lit apartment window. Panel 2 MS of two characters at table. Panel 3 OTS CU of one character's face  
**Key details**: establishing panel shows location/time, master orients spatial positions, coverage yields emotion  
**Constraints / what matters**: shot size progression narrows from wide → medium → tight without skipping sizes  
**What it teaches**: fundamental scene-building sequence from wide orientation to intimate detail  

---

## Pattern 002: The Axis-Safe Dialogue Sequence

### Problem
Dialogue scenes with two characters risk spatial confusion if camera positions accidentally cross the 180° line between them.

### Solution
Before boarding any dialogue, draw a **top-down floor plan** marking the line of action. Place all camera icons on the **same side** of the line.

### Structure
```
AXIS:  [CHARACTER A] ─────────────── [CHARACTER B]
         Camera 1 (OTS on B)    Camera 2 (OTS on A)
             ↓                          ↓
      [OTS A—Facing B]   ←→   [OTS B—Facing A]
```

### Image Prompt Spec
**Type**: top-down diagram + 3-panel dialogue sequence  
**Scene**: two characters seated across from each other  
**Subject**: Floor plan showing 180° arc with cameras on safe side; below — OTS sequence panels alternating between characters  
**Key details**: dashed axis line, camera position markers on valid arc, eyeline sightline arrows  
**Constraints / what matters**: every camera marker on same hemisphere; characters' sightlines cross correctly  
**What it teaches**: how to set up a multi-camera dialogue axis before drawing any panels  

---

## Pattern 003: Screen Direction Maintenance in Action Sequences

### Problem
A car or running character changes direction on screen without a visible on-screen turn, creating a jarring screen-direction reversal.

### Solution
Insert a **neutralizing head-on or tail-on shot** in-between to legally reset screen direction.

### Structure
```
[LEFT → RIGHT TRAVEL]
       ↓
[NEUTRALIZING SHOT — Straight toward / away from camera]
       ↓
[RIGHT → LEFT TRAVEL — New direction established]
```

### Image Prompt Spec
**Type**: 3-panel direction transition sequence  
**Scene**: car chase on highway  
**Subject**: Panel 1: sports car driving left-to-right. Panel 2: car heading straight into camera (head-on neutralizer). Panel 3: car driving right-to-left on opposite road  
**Key details**: direction arrows inside each panel, `NEUTRALIZING SHOT` label on center panel  
**Constraints / what matters**: head-on panel establishes no screen direction, allowing reset; no jump-cut flip  
**What it teaches**: using neutralizing shots to legally reverse screen direction  

---

## Pattern 004: The Rack Focus Revelation

### Problem
Two dramatically important subjects exist in the same frame at different depths. The story needs to shift audience attention from one to the other without cutting.

### Solution
Board a **rack focus** — starting with foreground subject in sharp focus (background blurred), then shifting to background subject sharp (foreground blurred).

### Structure
```
FRAME CONTAINS: [Foreground Subject] + [Background Subject]

Panel A → Foreground: SHARP | Background: SOFT (blurred)
Panel B → Foreground: SOFT  | Background: SHARP (revealed)
       ↑
(Arrow with "RACK FOCUS" label connecting A and B)
```

### Image Prompt Spec
**Type**: 2-panel focus transition  
**Scene**: office with detective in foreground and suspect entering door in background  
**Subject**: Panel 1: Detective in focus, suspect blurred. Panel 2: Detective blurred, suspect sharp  
**Key details**: wavy blur lens lines on soft subject in each panel; `RACK FOCUS →` arrow between panels  
**Constraints / what matters**: neither camera position nor frame composition changes between panels; only focus shifts  
**What it teaches**: boarding in-frame attention shifts without an edit  

---

## Pattern 005: Dolly In vs. Zoom In — Tension Escalation

### Problem
Need to escalate intensity on a character's face. Both dolly-in and zoom-in get tighter, but they feel dramatically different.

### Solution
Choose based on emotional intent:
- **Dolly In**: Camera physically moves forward. Creates spatial intimacy and natural depth compression. Feels emotionally immersive.
- **Zoom In**: Optical magnification from fixed position. Creates a mechanical, slightly artificial effect. Amplifies claustrophobic tension (Hitchcock Vertigo effect when combined with dolly out).

### Structure
```
DOLLY IN:   [Wide Setup]  ──camera moves──►  [Tight CU]
ZOOM IN:    [Wide Setup]  ══lens changes══►  [Tight CU]
```

### Image Prompt Spec  
**Type**: comparative 2-panel technique  
**Scene**: character receiving shocking phone call  
**Subject**: Panel A (Dolly In): "DOLLY IN" label with camera track arrow pushing into CU. Panel B (Zoom In): "ZOOM IN" label with corner bracket arrows on frame edges indicating magnification  
**Key details**: track/dolly motion vector arrows vs. frame corner zoom arrows  
**Constraints / what matters**: arrow type clearly distinguishes physical vs. optical movement  
**What it teaches**: visual notation distinction between dolly and zoom; emotional difference in feel  

---

## Pattern 006: The Insert Shot — Object Isolation & Story Emphasis

### Problem
A crucial prop, screen display, or environmental detail must be shown in isolation to ensure audiences register its significance.

### Solution
Board a dedicated **Insert Shot** (or "Cutaway Insert") framing the object in extreme close-up, numbered as a sub-shot (`SHOT 12i` or `SHOT 12.1`).

### Structure
```
[MASTER SCENE CONTINUES — SHOT 12]
       ↓
[INSERT: SHOT 12i — ECU of ticking bomb clock]
       ↓
[RETURN TO MASTER — SHOT 12 continues]
```

### Image Prompt Spec
**Type**: insert panel with surrounding master sequence  
**Scene**: heist scene  
**Subject**: ECU panel of wristwatch counting down, labeled `INSERT SHOT 12i`; surrounded by MS panels of characters  
**Key details**: tight ECU framing on watch face fills entire panel; shot number badge in corner  
**Constraints / what matters**: insert is clearly isolated from master sequence shots; visual contrast from surrounding panels through extreme tight framing  
**What it teaches**: standard insert shot convention for object detail emphasis  

---

## Pattern 007: Dutch Angle Psychological Disruption

### Problem
A scene requires visual indication of psychological instability, threat, or reality-bending without dialogue.

### Solution
Apply a **Dutch angle (Dutch tilt)** — rotating the camera frame 15–45° so the horizon line is diagonal. Reserve this angle for peak moments of crisis; overuse kills impact.

### Structure
```
NORMAL ANGLE → Event/Trigger → DUTCH ANGLE (peak tension) → NORMAL ANGLE (resolution)
```

### Image Prompt Spec
**Type**: 3-panel arc demonstrating Dutch angle use  
**Scene**: character receiving threatening letter  
**Subject**: Panel 1: Eye-level MS (normal). Panel 2: Extreme MCU Dutch tilt (camera rolled 25°, horizon diagonal). Panel 3: Return to eye-level CU (resolution/decision)  
**Key details**: Panel 2 horizon line is clearly diagonal; `DUTCH ANGLE` label; 25° roll callout  
**Constraints / what matters**: Dutch angle is isolated to peak tension moment, not applied to every panel  
**What it teaches**: strategic use of Dutch angle to visualize psychological disruption  

---

## Pattern 008: Thumbnail Exploration Grid (Pre-Drawing Protocol)

### Problem
The storyboard artist or director is unsure which camera angle, composition, or staging best serves a scene beat.

### Solution
Draw a **thumbnail exploration grid** of 4–9 small 2×3" sketches testing multiple compositions before committing to a final panel.

### Structure
```
┌─────┬─────┬─────┐
│  1  │  2  │  3  │  ← Low angle ELS / MS / ECU options
├─────┼─────┼─────┤
│  4  │  5  │  6  │  ← Different staging axes / depths
└─────┴─────┴─────┘
        ↓
  SELECTED: Option 3 (Most dynamic)
```

### Image Prompt Spec
**Type**: thumbnail exploration grid sheet  
**Scene**: fight sequence encounter — 6 composition alternatives  
**Subject**: 6 small gestural panels: various camera heights, angles, distances  
**Key details**: option number under each thumbnail; selected option circled in red with `→ FINAL` annotation  
**Constraints / what matters**: loose, rough line quality (not clean linework); shows rapid visual problem-solving  
**What it teaches**: pre-drawing thumbnail exploration as a standard professional workflow step  

---

## Pattern 009: POV Shot — Subjective Audience Alignment

### Problem
The story requires placing the audience directly inside a character's perspective to generate identification, suspense, or first-person discovery.

### Solution
Board a **POV Shot** — camera occupies the exact eye position of the character. Preceded by a **look shot** (character looking off-screen) and followed by an **eyeline match** (what they see).

### Structure
```
[SHOT A: Look Shot — Character looks off-screen right]
       ↓
[SHOT B: POV — Camera at character's eye height, seeing what they see]
       ↓
[SHOT C: Reaction — Character's face responds to what they saw]
```

### Image Prompt Spec
**Type**: 3-panel POV sequence  
**Scene**: character opens door to reveal unexpected room  
**Subject**: Panel 1: MCU of character looking right. Panel 2: POV looking through doorway into room (wide). Panel 3: CU of character's surprised face  
**Key details**: `POV` label on center panel; eyeline sightline arrow connects panel 1 direction to panel 2  
**Constraints / what matters**: POV panel must match the exact eyeline height and direction of panel 1 look  
**What it teaches**: three-panel POV structure for subjective audience alignment  

---

## Pattern 010: Wide → Tight Escalation (Emotional Compression)

### Problem
A scene's emotional tension must build through editing without relying on dialogue, music, or SFX alone.

### Solution
Use **shot size escalation** — progressively tightening the framing from wide to tight across sequential panels as tension peaks.

### Structure
```
[ELS: Scene context] → [LS: Character in environment] → [MS: Character body] → [MCU: Face] → [ECU: Eyes / Detail]
         ↑ Each cut is physically tighter — removing environment, focusing on emotion
```

### Image Prompt Spec
**Type**: 5-panel emotional escalation sequence  
**Scene**: character awaiting dangerous phone call  
**Subject**: 5 panels progressively tightening: ELS of room → LS of character → MS → MCU of sweating face → ECU of trembling hands  
**Key details**: directional arrow across top of all 5 panels labeled `TENSION ESCALATION`; progressive frame tightening visually obvious  
**Constraints / what matters**: each panel is strictly tighter than the previous; no cutaways or reverses within the sequence  
**What it teaches**: using shot size progression to build emotional intensity through visual compression  
