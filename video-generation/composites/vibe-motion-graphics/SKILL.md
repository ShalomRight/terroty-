---
name: vibe-motion-graphics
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

# Vibe Motion Graphics & Kinetic Typography

## Purpose
Directs typography motion, graphic transitions, and branded overlays.

# VDOS Engine Specifications & Deconstruction Schema

**Skill Reference:** `rendr-vdos-design-studio`  
**Purpose:** Technical specifications for the 6 VDOS reverse-engineering engines.

---

## 1. Engine 1: Deconstruction Protocol (`vdos-deconstruct`)

When an image/flyer is uploaded, produce this structured deconstruction:

```markdown
### VDOS Deconstruction Report:
1. **Genre & Aesthetic Classification:** [e.g., Swiss Minimalist / Modern Botanical]
2. **Color Palette:**
   - Dominant (60%): #HEX (Function: Background)
   - Secondary (30%): #HEX (Function: Midground / Subject)
   - Accent (10%): #HEX (Function: CTA / Highlight)
3. **Layer Stack (Back to Front):**
   - Layer 0: Matte warm concrete background with soft vertical shadow falloff.
   - Layer 1: Frosted glass pedestal at center-bottom third.
   - Layer 2: Amber glass dropper bottle reflecting key light.
   - Layer 3: Typography overlay ("LUMINA") in bold grotesque sans-serif.
4. **Global Lighting Rig:** Single key light at 45° stage-left, warm 5200K, soft scrim diffusion, no hard specular burn.
5. **Texture Breakdown:** Tactile grain (Portra 400), micro-condensation on glass, matte paper texture.
6. **Compositing Secrets:** Subtle shadow gradient behind text to preserve readability without heavy banners.
7. **Variable List:**
   - LOCKED: Layer 0, Layer 1, Lighting Rig, Palette ratios.
   - CHANGEABLE: Product bottle packaging, headline copy string.
```

---

## 2. Engine 3: Recomposition Protocol (`vdos-recompose`)

To recreate an ad for a new brand:
1. Lock all variables from the deconstruction report.
2. Replace only the changeable elements with the target brand's Brand Book assets.
3. Output the compiled MCSLA prompt.

