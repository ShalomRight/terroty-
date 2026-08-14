# Audio Editing Workshop — J-Cuts, L-Cuts & Sound Design

## 1. Constructing J-Cuts and L-Cuts

J-cuts and L-cuts are essential audio-visual techniques that disguise hard picture cuts and create natural narrative flow.

### J-Cut Construction (Audio Leads Picture)

```
NLE TIMELINE STRUCTURE:
─────────────────────────────────────────────────────────────────────────────
V1 (Picture):   [────── SHOT A (WIDE) ──────]│[── SHOT B (CLOSE-UP) ──]
                                             ↑ Picture Cut Point
A1 (Dialogue):  [── Audio A ──]│[────────────── Audio B ──────────────]
                               ↑
                         J-Cut Audio Start Point (12–24 frames early)
─────────────────────────────────────────────────────────────────────────────
```

**Step-by-step assembly:**
1. Place Shot A and Shot B on video track V1 with a standard cut.
2. Unlink video and audio tracks (`Cmd+L` / `Ctrl+L`).
3. Drag the left handle of Shot B's audio track (A1) 12 to 24 frames to the left under Shot A's video.
4. Add a short audio cross-fade (2–4 frames) at the audio start point to prevent pops.

### L-Cut Construction (Audio Trails Picture)

```
NLE TIMELINE STRUCTURE:
─────────────────────────────────────────────────────────────────────────────
V1 (Picture):   [── SHOT A (CLOSE-UP) ──]│[────── SHOT B (REACTION) ──────]
                                         ↑ Picture Cut Point
A1 (Dialogue):  [────────────── Audio A ──────────────]│[── Audio B ──]
                                                      ↑
                                L-Cut Audio End Point (18–36 frames late)
─────────────────────────────────────────────────────────────────────────────
```

**Step-by-step assembly:**
1. Cut picture from Speaker A (Shot A) to Listener B (Shot B) while Speaker A is still talking.
2. Extend Speaker A's audio track past the picture edit point over Listener B's reaction shot.
3. Fade out Speaker A's dialogue under Listener B's visual shot.

---

## 2. Managing Room Tone & Eliminating Audio Holes

An "audio hole" occurs when a dialogue track cuts to complete silence between words or takes. Room tone fills these gaps to preserve acoustic continuity.

```
DIALOGUE TRACK WITH ROOM TONE PATCH:
─────────────────────────────────────────────────────────────────────────────
A1 (Dialogue):   [-- Actor Line 1 --] [AUDIO HOLE] [-- Actor Line 2 --]
A2 (Room Tone):  =======================================================
                 (Continuous room tone bed runs under entire scene)
─────────────────────────────────────────────────────────────────────────────
```

### The 4-Step Room Tone Protocol:
1. **Always lay a continuous Room Tone Bed on track A3/A4** spanning the entire scene length.
2. **Apply 2-frame equal-power cross-fades** at every dialogue edit point.
3. **Never leave empty gaps on active audio tracks** — empty space creates room ambience dropouts.
4. **Match room tone levels**: Adjust gain so the room tone bed seamlessly matches the noise floor of the dialogue takes.

---

## 3. Audio Track Organization Standards

Keep your timeline tracks strictly organized across all projects:

| Track ID | Content Description | Formatting / Pan |
| :--- | :--- | :--- |
| **A1** | Primary Dialogue (Host / Actor A) | Center panned |
| **A2** | Secondary Dialogue (Guest / Actor B) | Center panned |
| **A3** | ADR / Voice-Over (V.O.) | Center panned |
| **A4** | Room Tone / Natural Ambience (NATS) | Stereo / Center |
| **A5 / A6** | Sound Effects (SFX / Foley) | Stereo panned left/right |
| **A7 / A8** | Background Music & Score | Stereo panned (-12dB to -18dB under dialogue) |

---

## 4. Audio Cross-Fade Rules

Never leave raw, un-faded audio edit points. Use these standard cross-fade durations:

```
CROSS-FADE DURATION GUIDELINES:
─────────────────────────────────────────────────────────────────────────────
• Dialogue Edit Point:       2–4 frames (Constant Gain / Equal Power)
• Music Track Cut Point:      10–30 frames (Exponential Fade)
• Room Tone Transition:       6–12 frames (Constant Power)
• Fade to Silence (Scene end): 24–48 frames (Logarithmic Fade Out)
─────────────────────────────────────────────────────────────────────────────
```

### Preventing Audio Clipping & Distortion:
- **Dialogue Peak Level**: Target `-6dB` to `-12dB` peak.
- **Background Music Level**: Duck music to `-18dB` to `-24dB` when dialogue is active.
- **Master Output Ceiling**: Set limiter at `-2.0dB` true peak to prevent digital clipping on export.
