---
name: short-film-generator
version: 2.0.0
tier: composite
domain: video-generation
status: active
agent: ["Agent 7 (Cinematic Director)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_video"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Short Film & Narrative Video Generator

## Purpose
Chains consecutive 15-second scenes with character and lighting continuity hand-offs.

# Transitions, Generation Chaining & Negative Prompt Rules

**Skill Reference:** `rendr-video-analyst-recreator`  
**Purpose:** Rules for seamless video chaining, first-frame anchoring, and negative prompt locking.

---

## 1. Generation Chaining (For Videos > 15 Seconds)

```
Generation 1 (00:00–00:10) — [Mode 1 / Continuous]
  First Frame: [FRAME 1 Brief]
  Last Frame: [Last frame becomes start_image_url for Gen 2]
  Edit Cut: [Whip pan / push-through / match cut]

  ↓ [Seamless Hand-off]

Generation 2 (00:10–00:20) — [Mode 2 / Target End]
  First Frame: [Last frame of Gen 1 uploaded as start_image_url]
  Last Frame Target: [Hero product logo reveal @Element1]
```

### Invisible Cut Points:
1. **Motion Events:** Whip pans, camera pushes through foreground leaf, water splashes.
2. **Match Cuts:** Identical spatial positioning between two contrasting scenes.
3. **Dialogue Coverage:** Alternating lines between Character A and B triggers natural cut coverage.

---

## 2. The Negative Prompt Library

Every Kling generation must include a structured negative prompt:

- **Continuity Locks:** No sudden wardrobe change, no disappearing props, no drifting hair color.
- **Aesthetic Locks:** No harsh fluorescent lighting, no cartoonish oversaturated neon colors, no cheap CGI look.
- **Technical Locks:** No abrupt camera stutter, no stacked camera moves, no warped hands or floating geometry.
- **Mode 2 Locks:** No stopping camera before reaching final composition, no failure to settle on target.

