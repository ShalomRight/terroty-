---
name: video-shortform
version: 2.0.0
tier: atom
domain: video-generation
status: active
agent: ["Agent 7 (Cinematic Director)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_video"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Short-Form Video Clip Generator (5s - 15s)

## Purpose
Generates single 5-15s continuous motion clips using Kling 3.0 Pro and Seedance 2.0.

# Kling Prompt Mode Guide
## Versions 1.6 · 2.6 · 3.0 — Which Mode, Which Model, What Works

---

## Before You Start: The Three Models

Not all Kling versions support the same prompt structures. Using Mode 3 on a model
that doesn't support multi_prompt is a wasted generation. Know your version first.

| Feature | Kling 1.6 Standard | Kling 1.6 Pro | Kling 2.6 | Kling 3.0 |
|:--------|:-------------------|:--------------|:----------|:----------|
| Max resolution | 720p | 1080p | 1080p | 4K |
| Max duration | 5s | 10s | 10s | 15s |
| Custom duration | Fixed (5s only) | Fixed (5s or 10s) | Fixed (5s or 10s) | Yes — 3–15s |
| First frame | ✓ | ✓ | ✓ | ✓ |
| Last frame | ✗ | ✓ (5s clips) | ✓ | ✓ |
| Multi-shot | ✗ | ✗ | ✗ | ✓ (2–6 shots) |
| Native audio | ✗ | ✗ | ✓ | ✓ |
| Motion Brush | ✓ | ✓ | ✗ | ✗ |
| Elements ref | ✓ | ✓ | ✓ | ✓ |
| Negative prompt | Limited | Limited | ✓ | ✓ |
| Guidance scale | ✗ | ✗ | ✓ (0–100%) | ✓ (cfg_scale) |
| Best for | Fast prototyping, social content | Precise transitions, chaining | Cinematic narrative, audio | Multi-shot sequences, 4K |

---

## The Three Prompt Modes

### Mode 1 — Single Prose Prompt

One continuous paragraph. Camera language in the prose implies all cuts and transitions.
No multi_prompt array needed.

**Works on:** 1.6 Standard · 1.6 Pro · 2.6 · 3.0

**Use when:**
- Single continuous camera move or action with no hard cuts
- Atmosphere, action, or environment shots
- Dialogue sequences with proper character attribution
- Anything describable as one flowing motion

**The core rule:** One camera instruction per beat. Never stack moves.
"Slow dolly in" is valid. "Slow dolly in while panning left and tilting up" breaks the model.

---

### Mode 2 — First Frame + Last Frame

A FRAME image locks the start composition. A target image (bound as @Element) locks the
end composition. The prompt describes the journey between them.

**Works on:** 1.6 Pro · 2.6 · 3.0

**NOT available on:** 1.6 Standard (no last-frame support)

**Use when:**
- The shot must end on a specific composition (poster match, reveal shot)
- Chaining generations — last frame of Gen N becomes first frame of Gen N+1
- A character must arrive in an exact pose or position
- Camera travels from a known start to a known end

**Key rule:** When using a FRAME image as start_image_url, the prompt describes only
the MOTION — never redescribe what's already in the image. Redescribing creates conflict
between the image and the text, and the model tries to reconcile them instead of animating.

---

### Mode 3 — Multi-Shot (multi_prompt array)

An array of individual shot objects, each with its own prompt and duration.

**Works on:** 3.0 ONLY

**Hard limits:**
- Maximum 6 shots in the array
- Each individual shot prompt: 512 characters maximum
- Total generation: 3–15 seconds (sum of all shot durations)
- shot_type must be set to "customize"
- Duration values as strings on FAL ("4"), integers on Replicate (4)
- Replicate requires JSON.stringify(array) — raw array fails

**Use when:**
- Genuinely distinct camera positions with hard cuts between them
- Per-shot duration control matters to the edit
- Anchor-return sequences (whip pan → subject → whip pan back)
- 3+ discrete narrative beats that cannot flow as one motion

**Before committing to Mode 3, ask:** Can implicit cut vocabulary ("then cuts to",
"camera swings to", "whip pan resolves on") replace the array entries in Mode 1 prose?
If yes — use Mode 1. The 512-char ceiling on every entry is the cost of Mode 3.
Only pay it when you genuinely need hard cuts.

---

## Decision Tree

```
Does this shot need a specific START or END composition guaranteed?
  YES → Mode 2 (first frame + last frame)
        1.6 Standard? → Not available. Use Mode 1 + strong prompt.
        All others?   → FRAME image as start_image_url + @Element end target.

  NO  → Does it need HARD CUTS between distinct camera positions?
          YES → Can prose implicit cuts replace the array?
                  YES → Mode 1. Answer to this question was actually NO.
                  NO  → Mode 3. Only on Kling 3.0.
                         Max 6 shots. Count every prompt. All under 512.

          NO  → Mode 1. One prose paragraph. 5 layers. Style tail closes.

SPECIAL CASE — Dialogue:
  Always Mode 1 regardless of version.
  [Character, tone]: "line" → Kling auto-generates coverage cuts.
  Attribution IS the cut. No array needed.
```

---

## Version-Specific Prompting — Kling 1.6

### 1.6 Standard — What Works

1.6 Standard is a simplified model. Feed it a simplified prompt. Complex multi-beat
narratives and layered environments produce inconsistent results.

**Element limit:** 3–4 maximum. More than 4 elements causes overload and unexpected outputs.

**Prompt structure for 1.6 Standard:**

```
[Subject with one specific visual detail] [single clear action with endpoint]
[3-4 environment elements] [one camera move] [lighting type] [style tail]
```

**Example — Atmosphere shot:**

```
A lone lighthouse keeper in a yellow oilskin coat walks the stone
seawall as a storm builds over the Atlantic. Camera tracks alongside
him slowly. Heavy grey sky, white wave spray, the lighthouse beam
sweeping overhead. Documentary feel, Kodak grain.
```

**Example — Product/character:**

```
A woman in a red linen dress sits at a sunlit café table in Lisbon,
espresso and a worn paperback in front of her. Camera slow push-in
from wide to medium close. Warm morning light from the left.
Cinematic, shallow depth of field.
```

**What to avoid on 1.6 Standard:**
- Last-frame targeting (not supported)
- Multi-shot descriptions (model ignores or misreads them)
- More than 4 environmental elements
- Complex physics (water dynamics, crowd behaviour)
- Long sequences — keep under 5 seconds

---

### 1.6 Pro — First + Last Frame

1.6 Pro is where Mode 2 becomes available. The first+last frame workflow on 5-second clips
is one of the cleanest uses of this model — especially for transitions and product reveals.

**Key behaviour:** Upload the same image as both first and last frame to generate a perfect
seamless loop. The model infers a smooth camera path between identical endpoints.

**Mode 2 on 1.6 Pro — Example (5-second transition):**

First Frame: Product on a dark marble surface, camera close, slight left angle.
Last Frame: Same product, camera pulled back to wide, centred.

```
Camera slowly pulls back and centres, revealing the full marble surface
and the product's silhouette against soft studio light. The movement is
smooth and deliberate. No environmental changes. Product stays sharp.
Cinematic, clean commercial feel.
```

**Note:** Only describe the motion. Do not redescribe the product, the marble, or the
lighting in the prompt — it's already in the images. Conflict = degraded output.

**Motion Brush — 1.6 exclusive:**

1.6 is the only version with Motion Brush. Use it when you need specific regions of
the frame to move in a specific direction while others stay static. This is manual
control that no prompt can replicate. Use cases: water rippling in one area, a flag
waving in the upper corner, a person's hand moving while background stays frozen.

---

## Version-Specific Prompting — Kling 2.6

### What 2.6 Adds

2.6 is where prompt adherence becomes reliable enough for professional production.
The model understands complex lighting setups, nuanced expressions, and layered
atmospheric effects that 1.6 would simplify or ignore.

**Element limit:** 5–7 (vs 3–4 on 1.6)

**Native audio:** Include SFX and dialogue descriptions directly in the prompt.
The model generates audio in sync with the video. If audio is off, remove all
SFX language from the prompt — leaving audio descriptions with audio off
produces no benefit and may confuse the model.

**Guidance Scale (0–100%):**
- Low (30–50%): More creative interpretation, atmospheric shots, model fills gaps
- Medium (60–70%): Balanced — good for narrative scenes with specific character actions
- High (80–100%): Strict prompt adherence — use for product shots, specific character poses, poster-match endings

**Named lighting sources on 2.6:**

2.6 responds to specific named light sources, not general lighting descriptors.

| Weak (avoid) | Strong (use) |
|:-------------|:-------------|
| "dramatic lighting" | "neon signs from the left, candlelight from below" |
| "warm lighting" | "amber tungsten practical lamp at mid-right" |
| "interesting light" | "god-rays breaking through storm clouds upper left" |
| "moody atmosphere" | "flickering fluorescent tubes overhead, one dead" |

**Film stock references — 2.6 recognises these natively:**
- `Kodak Vision3 5219 pushed 2 stops` — heavy grain, warm highlight rolloff
- `shot on 35mm film, bleach bypass` — desaturated, high contrast
- `VHS camcorder aesthetic` — chromatic aberration, tape noise, scan lines
- `ARRI Alexa log footage, ungraded` — flat, clean, cinematic latitude
- `Super 8, expired stock` — warm orange cast, heavy grain, light leaks

**2.6 Prompt structure (full):**

```
[Scene: location + time + named light sources]
[Character: one specific clothing item minimum, one physical detail]
[Action: sequential beats with active verbs + motion endpoint]
[Camera: one move per beat]
[SFX: one specific named event]
[Style tail: 4–8 words]
```

**Example — Narrative scene:**

```
Late evening interior of a colonial rum bar in Bridgetown — warm amber
from hanging lanterns, a single neon sign reading OPEN in red behind
the bar, rain audible outside. A man in a charcoal linen suit and
gold chain sits at the bar, a glass of rum in front of him. He raises
the glass slowly, examining it in the light, then sets it down with
deliberate care and turns to look at the door. Camera holds static on
him, then slow dolly right to frame the door behind him as it opens.
SFX: Rain on a tin roof, ice settling in glass, door hinge.
Kodak 5219 grain, warm amber palette, no clean digital look.
```

**Negative prompt on 2.6:**

2.6 supports full negative prompting. Standard effective set:

```
smiling, laughing, cartoonish, bright colours, low resolution,
morphing textures, blurry text, disfigured hands, extra fingers,
artifact on outfit, no shake, no circular motion around object
```

Per-character consistency locks (add when using Elements):

```
[Character name]: stable face, [hair colour/style] intact,
[clothing description] artifact free, no morphing between shots
```

---

## Version-Specific Prompting — Kling 3.0

### What 3.0 Adds

3.0 is a directing tool, not just a generator. The key upgrades over 2.6:
- Multi-shot (2–6 shots in one generation, Mode 3 now available)
- Custom duration per shot (3–15s total, not fixed 5s/10s)
- 4K output
- Stronger identity lock across shots — characters hold between cuts
- Native audio with multilingual dialogue and 3-person lip sync
- AI Director features: guided camera and scene control per shot

### Mode 1 on 3.0 — Temporal Language

3.0 responds to explicit temporal sequencing in prose. Use this structure for
multi-beat shots in Mode 1:

```
First [action A], then [action B], finally [action C].
```

This is parsed as timing instruction, not just description. The model distributes
the clip duration across the three beats.

**Example:**

```
First the camera skims low across dark water toward two galleons in
battle, then threads the gap between them as cannon fire erupts on both
sides, finally rises clear of the smoke into open sky with the full
harbor spreading below. Handheld feel, spray on lens, Kodak 5219 grain.
```

### Mode 2 on 3.0 — cfg_scale by use case

On 3.0 via FAL, cfg_scale controls how literally the model interprets the prompt.
Unlike 2.6's 0–100% guidance scale, cfg_scale on 3.0 is typically 0.0–1.0.

| cfg_scale | When to use |
|:----------|:------------|
| 0.5–0.6 | Atmosphere shots, creative Mode 1 where model interpretation is welcome |
| 0.6–0.7 | Narrative scenes, character action, standard cinematic work |
| 0.7–0.8 | Mode 2 endpoint matching, poster-match finales, precise character arrival |
| 0.8–1.0 | Product shots, strict composition control, exact text rendering |

### Mode 3 on 3.0 — Multi-Shot Best Practices

**The 6-shot cap is hard.** Plan sequences accordingly. More than 6 shots = split across
two generations, chained via first/last frame.

**Shot duration strategy:**

The total video duration is the sum of all shot durations. 3.0 allows any duration
from 3–15s total, distributed across shots.

```
// 10-second sequence, 4 shots:
Shot 1: "3"   — establishing
Shot 2: "3"   — action peak
Shot 3: "2"   — reaction
Shot 4: "2"   — hold / resolve
// Total: 10s ✓
```

**The anchor-return pattern — genuine Mode 3 use case:**

The corridor/anchor system is the clearest legitimate Mode 3 use case. A character
is established as a spatial anchor. The camera whips away. Returns. Whips away again.
Returns. Each whip pan and return is a discrete shot that must hold the anchor's position.

```javascript
multi_prompt: [
  {
    prompt: "Corridor interior, amber lanterns. Man in dark suit left wall,
    dreadlocks back, gold chain, looking left. Camera pads toward him.
    SFX: Footsteps on stone, distant music from both sides.",
    duration: "3"
  },
  {
    prompt: "WHIP PAN LEFT — frame blurs — resolves on alcove: musicians
    around guitarist, warm lantern above. Suit man blurred foreground anchor.
    Camera holds. SFX: Guitar and low drum, full and warm.",
    duration: "3"
  },
  {
    prompt: "WHIP PAN RIGHT — Suit Man snaps to sharp focus mid-frame.
    Camera continues forward drift past him, right alcove ahead.
    SFX: Guitar fades. Corridor acoustic returns.",
    duration: "2"
  },
  {
    prompt: "WHIP RIGHT — Right alcove: man elevated on stone ledge playing
    guitar, eyes half closed, dreadlocks forward. Camera holds.
    SFX: Second guitar, different register. Low voice.",
    duration: "2"
  },
  {
    prompt: "WHIP LEFT back to corridor. Woman from behind, 2m ahead, flowing
    dark dress, natural hair. She TURNS. Beautiful ornate skull face. Direct
    eye contact. Camera begins ZOOM toward her eye socket. Darkness.",
    duration: "5"
  }
]
```

> Note: Each prompt above is well under 512 characters. Always count before submitting.

**Mode 3 compression checklist — when over 512 chars:**

Cut in this order:
1. Adjective stacks on environment ("beautiful", "dramatic", "stunning")
2. Redundant location restating (if said in Shot 1, don't repeat in Shot 3)
3. Character emotion description ("she feels anxious") — show the action instead
4. Third and fourth clothing details — keep one distinctive item only

Never cut:
- Camera instruction (the model defaults to static without it)
- Dialogue verbatim and attribution
- Style tail on the final shot

---

## Implicit Cuts — Mode 1 Vocabulary

These phrases trigger shot changes in prose without a multi_prompt array.
Effective on 2.6 and 3.0. Partially effective on 1.6.

| Phrase | What It Triggers |
|:-------|:----------------|
| `"then cuts to"` | Hard cut to new angle or subject |
| `"camera swings to"` | Fast pan to new subject |
| `"whip pan resolves on"` | Hard lateral with blur, sharp landing |
| `"cut to close-up"` | Immediate MCU/ECU |
| `"camera pulls back to reveal"` | Crane-back or zoom-out reveal |
| `"over-shoulder shot"` | OTS framing, camera repositions |
| `"camera drifts left to find"` | Slow lateral pan to new subject |
| `"punches through"` | Camera passes obstruction (smoke, surface, crowd) |
| `"breaks clear"` | Emerges from obstruction into new context |
| `[Character, tone]: "line"` | Auto-coverage cuts to that character — a free cut |

**Dialogue attribution — the free cut:**

Every attributed dialogue line tells Kling to cover that character. This costs
zero structural overhead. A four-character dialogue scene in Mode 1 with proper
attribution generates natural cutting between all four with correct lip sync.

```
[Suit Man, low and deliberate]: "You came early."
[pause]
[Woman, not looking up from her glass]: "I always do."
```

This produces two coverage cuts automatically. No shot labels. No array. No 512 ceiling.

---

## FRAME Image Rules — All Versions

A FRAME image is the literal first frame Kling animates forward from.
Quality of the FRAME image determines consistency of the entire generation.

**A good FRAME image must contain:**
- Environment fully established — lighting, architecture, atmosphere
- All characters positioned where they start when the shot begins
- The camera angle and framing the video starts from
- The color palette that must hold across the generation

**Writing a FRAME brief:**

Write it as a frozen still. No motion verbs. Name every light source. Place every
character. State the color palette explicitly.

```
28mm, f/2.8, ISO 1600, camera at chest height.
Interior corridor: dark dressed stone walls, low dark beam ceiling,
amber lanterns mounted at intervals casting overlapping pools of light.
FAR END: warm amber glow at the vanishing point.
LEFT WALL, 3m in: Man in dark fitted suit, dreadlocks pulled back,
gold chain at neck, holding a glass of rum, facing LEFT toward alcove.
CENTER, 5m in: Woman side-on, natural hair, looking at an iPad, drink in
right hand. iPad screen casts cool light against warm corridor.
Lighting: practical lanterns only — amber pools, genuine shadow between.
Color: raw umber, amber, deep shadow, single cool anomaly from iPad.
Kodak 5219 grain. 16:9.
```

**When the FRAME image is optional:**

Short single-motion atmosphere shots where no specific composition is required.
Micro prompts where the environment is the character. Mode 1 shots under 5 seconds
where the model can establish the world from the prompt alone.

**When the FRAME image is essential:**

- Chaining generations (last frame of Gen N → start_image_url of Gen N+1)
- Anchor character sequences — model must know exactly where they stand
- Mode 2 endpoint matching (upload target composition as @Element)
- Any shot where character position at frame zero must be precise

---

## FAL API Reference — Correct Structure by Mode

### Mode 1 — Single Prose (all versions via FAL)

```javascript
const result = await fal.subscribe("fal-ai/kling-video/v1-6/pro/image-to-video", {
  input: {
    image_url:       "https://your-cdn.com/frame-image.jpg",  // optional for Mode 1
    prompt:          "Your prose prompt here...",
    duration:        "5",       // "5" or "10" on 1.6/2.6 — string
    aspect_ratio:    "16:9",
    negative_prompt: "smiling, cartoonish, morphing textures, extra fingers"
  }
});
```

**Model strings:**
- `fal-ai/kling-video/v1-6/standard/text-to-video`
- `fal-ai/kling-video/v1-6/pro/image-to-video`
- `fal-ai/kling-video/v2/pro/image-to-video`            // 2.6
- `fal-ai/kling-video/o3/standard/reference-to-video`   // 3.0

---

### Mode 2 — First Frame + Last Frame (1.6 Pro · 2.6 · 3.0)

```javascript
const result = await fal.subscribe("fal-ai/kling-video/o3/standard/reference-to-video", {
  input: {
    start_image_url: "https://your-cdn.com/first-frame.jpg",

    // End-frame target — BOTH fields required, never leave reference_image_urls empty
    elements: [
      {
        frontal_image_url:    "https://your-cdn.com/end-frame-target.jpg",
        reference_image_urls: ["https://your-cdn.com/end-frame-target.jpg"]  // @Element1
      }
    ],

    prompt:          "Camera descends slowly from high above, matching @Element1 final position.",
    duration:        "5",
    aspect_ratio:    "16:9",
    generate_audio:  true,
    negative_prompt: "figure facing camera, cut before full hold, modern elements",
    cfg_scale:       0.72    // higher for precise endpoint matching
  }
});
```

> **Critical:** If elements is present, both `frontal_image_url` AND `reference_image_urls`
> must be populated. An empty `reference_image_urls: []` returns a 422 validation error.
> Reference the bound element as `@Element1` in the prompt — NOT `@Image1`.

---

### Mode 3 — Multi-Shot (3.0 only)

```javascript
const result = await fal.subscribe("fal-ai/kling-video/o3/standard/reference-to-video", {
  input: {
    start_image_url: "https://your-cdn.com/first-frame.jpg",
    image_urls:      ["https://your-cdn.com/style-ref.jpg"],   // @Image1 — colour ref

    // Max 6 shots. Every prompt <= 512 characters.
    multi_prompt: [
      { prompt: "Shot 1 prose here — under 512 chars.", duration: "3" },
      { prompt: "Shot 2 prose here — under 512 chars.", duration: "3" },
      { prompt: "Shot 3 prose here — under 512 chars.", duration: "2" },
      { prompt: "Shot 4 prose here — under 512 chars.", duration: "2" }
    ],

    shot_type:       "customize",   // required for multi_prompt
    generate_audio:  true,
    aspect_ratio:    "16:9",
    negative_prompt: "clean digital look, morphing textures, modern elements",
    cfg_scale:       0.6
  }
});
```

> **Replicate note:** Duration values must be integers, not strings.
> multi_prompt must be passed as JSON.stringify(array) — not a raw array.

---

## Prompting Practices by Use Case

### Atmosphere / Environment Shots

**Best model:** 2.6 or 3.0
**Best mode:** Mode 1

Keep element count at 3–4 even on 2.6/3.0. Name every light source.
Style tail is mandatory. Let the model interpret freely — lower cfg_scale (0.5–0.6).

```
Night surface of a Caribbean harbour, barely lit. The shadow of a
galleon's hull crosses the frame slowly — barnacled timber, a trailing
rope dragging the water. Far right: a single point of orange firelight
on the horizon, small and unexplained. Camera holds completely still.
SFX: Deep hull groan, low resonance of a large vessel, distant water.
Kodak 5219 pushed, no clean digital look.
```

---

### Action / Through-Line Sequences

**Best model:** 3.0
**Best mode:** Mode 1 (implicit cuts handle multiple beats)

Use the dragon rider structure: one continuous paragraph, active verbs, camera
instructions after each major beat, style tail closes.

```
First-person POV from the bow of a pirate sloop driving hard at two
galleons trading cannon fire — spray hitting the lens, hull wakes
past the bow, a cannonball skipping the surface ahead sending a column
of water upward that the camera punches through. Threading the gap
between the ships, both hulls filling left and right, burning rope
dropping past the lens. The sloop clears the ships and the harbor
opens ahead — camera tilts up toward the cliff, the figure already
there at the edge, arms spread wide, the world below him.
Raw handheld feel, spray on lens throughout, Kodak 5219 grain.
```

---

### Dialogue Scenes

**Best model:** 2.6 or 3.0 (native audio)
**Best mode:** Mode 1

Use [Character, tone]: "line" format. Describe the action first, then attach dialogue.
Add Pause or Immediately between lines to control rhythm.

```
Dimly lit corner booth of The Reef — amber lantern above, two rum
glasses on the table. The Suit Man slides a folded map across to her,
leans back, and crosses his arms.
[Suit Man, low and deliberate]: "Every ship in that harbour answers to
someone. You need to know who."
Pause.
[Woman, not looking up, turning the map]: "And if I already do?"
Camera holds on a two-shot, then slow push-in to her face as she looks
up. SFX: Ice in glass, distant music, rain on stone outside.
Kodak 5219 grain, amber light only.
```

---

### Character Arrival / Reveal Shots

**Best model:** 1.6 Pro · 2.6 · 3.0
**Best mode:** Mode 2

Use a FRAME image for the start composition. Bind the target end composition
as @Element1. Write only the motion — not the environment or character description.

```
Camera descends from above, slowing as it settles behind and above him.
As it reaches the final position matching @Element1, he raises both
arms wide and holds. Camera holds. Wind. The sea below.
Five seconds. One continuous downward move into stillness.
```

---

### Product / Commercial Shots

**Best model:** 1.6 Pro or 2.6
**Best mode:** Mode 2 or Mode 1 with high guidance scale

Scale products realistically in both frames. Simple, motivated camera moves only.
Avoid: environmental complexity, multiple moving subjects.

```
Camera slowly orbits the leather bag 90 degrees clockwise from a
three-quarter left angle to a direct front-facing view — maintaining
sharp focus on the stitching and hardware throughout. Studio light
from above right catches the brass clasp. Movement is smooth and
controlled. No background elements shift. Clean commercial feel.
```

---

### Chaining Generations

Works on all versions with last-frame support (1.6 Pro, 2.6, 3.0).

```
Generation 1 → extract last frame → upload as start_image_url for Generation 2

Best edit cut points:
- Motion events: whip pan, explosion, surface break, push into object
- Black frames: end Gen 1 on fade to black, begin Gen 2 from black
- Match cuts: identical composition and character position across the boundary

Never cut on a hold — the model may regenerate differently from the same held frame.
Always cut on motion.
```

---

## Quick Reference — Common Failures and Fixes

| Failure | Cause | Fix |
|:--------|:------|:----|
| 99% hang / generation stall | No motion endpoint in prompt | Add "then settles", "then holds", "and stills" |
| Character drifts mid-clip | No Elements binding | Upload character refs as @Element |
| Wrong number of fingers/hands | Natural limitation | Add to negative prompt: "disfigured hands, extra fingers" |
| Camera doesn't move | No camera instruction | One explicit move per beat: "slow dolly in", "camera holds" |
| Mode 3 422 error | Empty reference_image_urls | Populate both frontal_image_url AND reference_image_urls |
| Mode 3 512 error | Prompt over limit | Cut adjectives and redundant location restating first |
| Shot feels static despite motion prompt | Stacked camera moves | One instruction per beat. Sequence moves, don't stack them |
| Audio out of sync | Audio descriptions without generate_audio: true | Set generate_audio: true whenever SFX or dialogue is in the prompt |
| Characters change between shots | No style lock in negative prompt | Add: "outfit artifact free, stable face, [hair] intact" |
| End composition doesn't match target | cfg_scale too low for Mode 2 | Raise to 0.72–0.80 for endpoint matching |

---

## Pre-Submit Checklist

```
MODE SELECTION
□ Mode 1: prose + implicit cuts where continuous motion works?
□ Mode 2: FRAME image + @Element target where endpoint must be precise?
□ Mode 3: genuinely discrete positions with hard cuts, 3.0 only?

IF MODE 2
□ start_image_url uploaded?
□ frontal_image_url AND reference_image_urls both populated (not empty)?
□ Prompt describes motion only — not the environment or characters in the image?
□ @Element1 (not @Image1) referenced in the prompt?
□ cfg_scale raised to 0.72–0.80 for precise endpoint?

IF MODE 3
□ Using Kling 3.0? (multi_prompt not available on 1.6 or 2.6)
□ Maximum 6 shots in the array?
□ Every individual prompt counted and under 512 characters?
□ shot_type set to "customize"?
□ Duration as STRING on FAL, INTEGER on Replicate?
□ Replicate: multi_prompt wrapped in JSON.stringify()?

PROMPT QUALITY (all modes)
□ 5-layer order: Scene → Character → Action → Camera → Audio/Style?
□ One camera instruction per beat — no stacking?
□ Dialogue: [Character, tone]: "exact verbatim words"?
□ SFX: one specific named event — not a category?
□ Style tail present on final shot: 4–8 words?
□ Motion endpoint specified ("then settles", "and holds")?
□ Named light sources, not generic descriptors?

AUDIO
□ generate_audio: true whenever SFX or dialogue appears?
□ Audio language specified if not English?

NEGATIVE PROMPT
□ Continuity locks: characters must not change between shots?
□ Aesthetic locks: modern elements, wrong lighting character?
□ Technical locks: stacked moves, wrong camera feel?
□ Hands: "disfigured hands, extra fingers" included?
□ Texture: "morphing textures, artifact on outfit" included?

CHAINING
□ Last frame of Gen N extracted and uploaded as start_image_url of Gen N+1?
□ Edit cut point lands on a motion event?
```

---

*Guide covers Kling 1.6 Standard · 1.6 Pro · 2.6 · 3.0 via FAL and Replicate.*
*Multi-shot (Mode 3) is 3.0 only. Last-frame (Mode 2) requires 1.6 Pro, 2.6, or 3.0.*
*512-character limit applies only to individual multi_prompt array entries.*
*Single prose prompts (Mode 1) have no stated character limit — target under 1000.*

