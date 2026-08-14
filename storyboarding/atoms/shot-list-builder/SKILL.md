---
name: shot-list-builder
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

# Shot List Builder

## Purpose
Creates structured camera shot lists with framing heights (ELS to ECU), angles, and focal lengths.

# Shot Sizing as Emotional Compression & Framing Rules

**Skill Reference:** `rendr-storyboard-studio`  
**Purpose:** Cinematic framing heights, optical distortion rules, and psychological tension control.

---

## 1. The Emotional Compression Curve

Shot sizing directly controls the psychological intimacy between the audience and the subject:

```
TENSION LEVEL
  ▲
  │                                     [ECU] Peak intimacy / Crisis / Sensory focus
  │                                [CU] Internal emotion / Eye-line truth
  │                           [MCU] Conversational engagement
  │                      [MS] Standard social interaction
  │                 [MLS] Physical action readiness
  │            [LS] Stature in environment
  │       [ELS] Isolation / Vulnerability / Scale
  └────────────────────────────────────────────────────────► NARRATIVE TIME
```

---

## 2. Framing Rules & Joint Cutting Restrictions

1. **The Golden Framing Rule:** Never crop a human figure directly at an anatomical joint (neck, elbows, wrists, knees, ankles).
   - *Crop waistline* (Medium Shot), not hip joints.
   - *Crop chest* (Medium Close-Up), not collarbone or neck.
   - *Crop mid-thigh* (Cowboy / Medium Long Shot), not kneecaps.
2. **Headroom Discipline:** Leave appropriate headroom (10–15% of frame height) in wide and medium shots; allow the top of the hair to be slightly cropped in extreme close-ups to emphasize the eyes.
3. **Lead Room (Look Room):** Place characters on the opposite side of the frame from where they are looking to provide visual space for their gaze.

