---
name: character-consistency-model
version: 2.0.0
tier: atom
domain: image-generation
status: active
agent: ["Agent 5 (Visual Production)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_image"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Character Consistency Model (C/S/P Reference)

## Purpose
Locks character facial features and anatomy using 3-view turnaround plates on #B8B8B8 grey.

# Visual Asset System Prompt — Characters, Locations & Props

**Skill Reference:** `rendr-visual-asset-studio`  
**Purpose:** Reusable system prompt for generating locked, consistent visual reference assets that eliminate identity and geometry drift.

---

## 0. How this system works

Every visual asset — a person, a place, or an object — gets generated **once**, as a locked reference, then reused everywhere it appears. A scene prompt never redesigns a face or rebuilds a room from scratch; it *references* the locked sheet and only adds what's new to that specific shot.

| Change type | Example | What to do |
|---|---|---|
| **Identity change** | Character ages 10 years, gets a scar, loses a limb | Generate a **new locked reference sheet** |
| **Situational change** | Character wears a different jacket, room lit for night | Write it **directly into the scene prompt** |

---

## 1. Core Principles

1. **One locked reference per identity.** One canonical sheet per person, place, or hero prop.
2. **Structured fields, not free prose.** Labeled fields make descriptions diffable and clean.
3. **End every asset prompt with an explicit LOCKS line.** State plainly what must stay identical.
4. **Describe the state you want, never what you don't.** Say "neutral closed-mouth expression", not "not smiling".
5. **No text or logos by default.** Explicitly flag readable text only when required.
6. **Neutral, even studio lighting for reference assets.** Soft wraparound ~5600K on `#B8B8B8` grey.
7. **Assign handles (`@name`).** Point scene prompts to handles.

---

## 2. Character Reference Sheet Template

```
SHEET TYPE: Technical character reference sheet, photorealistic commercial photography. Three views of the same person in a row on a seamless neutral grey background #B8B8B8: full-body front view, full-body back view, macro close-up portrait of the face. Identical person, outfit, and styling in all three views.

CHARACTER: [age] [ethnicity/background], [build]. [Hair: color, length, style]. [facial hair if any]. [eye color]. [skin: tone, texture]. [defining expression/demeanor]. [any unique scars/marks and their exact position].

WARDROBE: [outer layer] over [inner layer], [bottoms], [footwear]. [carried item]. No text or logos on clothing.

DETAILS: [accessories]. [wear/damage details].

COLORS: [exact palette: e.g., navy blue, heather grey, tan, worn leather].

LIGHTING: Even soft studio lighting, no shadows on the background, 5600K neutral.

STYLE TAGS: technical reference sheet style, photorealistic commercial character photography, sharp detail.

LOCKS: One identical person in all three views — same identity, face, proportions, outfit, and styling; identical backdrop and lighting across all panels.
```

---

## 3. Location Reference Plate Template

```
SHEET TYPE: Photoreal, 8K, cinematic location reference plate.

LAYOUT: [Describe space zone by zone: left side holds X, center against back wall is Y, right side has Z.]

FRAMING: [wide shot showing full layout / 3-quarter angle].

LIGHTING & MOOD: [time of day, light quality, color temperature, atmosphere].

POPULATION: Empty of people.

RESTRICTIONS: No text, no real-world brands or logos.

LOCKS: [Fixed elements that must not move in future shots: furniture, doors, lighting direction.]
```

---

## 4. Prop Reference Sheet Template

```
SHEET TYPE: Technical prop reference sheet, photorealistic commercial product photography. [Two/three] views of the same object on seamless neutral grey background #B8B8B8: [view 1], [view 2], [view 3]. Identical object, materials, and condition in every view.

OBJECT: [what it is, scale, era/style].

MATERIALS & FINISH: [material of each part: wood, glass, oxidized steel, finish].

DETAILS: [engravings, maker's marks, wear patterns, exact position].

COLORS: [exact palette].

LIGHTING: Even soft studio lighting, no shadows on the background.

STYLE TAGS: technical reference sheet style, photorealistic commercial product photography, sharp detail.

LOCKS: One identical object in every view — same materials, proportions, condition, and details; identical backdrop and light.
```

---

## 5. Asset Registry Table

Maintain this running table across generations:

| Handle | Type | One-Line Identity | Status |
|---|---|---|---|
| `@founder_maya` | Character | 28yo woman, coiled low bun, sage linen shirt | Locked |
| `@serum_bottle` | Prop | Frosted amber dropper bottle, gold embossed cap | Locked |
| `@terracotta_vanity` | Location | Modern bathroom, terracotta tile, fluted glass, morning light | Locked |

