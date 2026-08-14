---
name: mcsla-reference
version: 1.0.0
tier: reference
domain: image-generation
status: active
agent: [creative-director]
inputs: [none]
outputs: [MCSLA formula]
requires_skills: []
requires_tools: []
requires_kbs: []
prompt_library: none
---

# RENDER_ENGINE.md
**Status:** CANONICAL  
**Version:** 1.0  
**Owner:** Shalom Sutherland  
**Last Updated:** June 2026  
**Decision Reference:** DEC-008 (AI Positioning), DEC-013 (Taste Filter Stack), DEC-030 (Evaluation Criteria)  
**Role:** Defines the Render Engine — its execution role, prompt assembly architecture (MCSLA), FAL.ai model routing, product fidelity system, iteration workflow, and Evaluation Agent handoff.

---

## 1. What the Render Engine Is

The Render Engine is the execution layer of the RENDR platform. It does not decide strategy or choose which campaigns to run — those choices are handled by the Content Strategy Engine (`CONTENT_STRATEGY_ENGINE.md`). Instead, the Render Engine takes the strategic directives (Content Strategy Blueprints), retrieves the brand's visual identity schemas, and compiles them into structured prompt payloads for image, video, and copy generation.

The Render Engine enforces **Taste as a Positive Constraint** (per DEC-013). By translating style guidelines and brand rules into modular prompt blocks and executing them through specific API integrations, the engine ensures that every output matches the brand's unique identity.

---

## 2. Pipeline Position and Inputs

The Render Engine operates as the core execution block before assets are compiled into the client-facing RenderKit:

```
┌──────────────────────────┐      ┌─────────────────┐      ┌───────────────────┐
│ CONTENT STRATEGY ENGINE  │ ➔    │  RENDER ENGINE  │ ➔    │  EVALUATION AGENT │
│ (Strategy Blueprint)     │      │ (Asset Compile) │      │ (Quality Checks)  │
└──────────────────────────┘      └────────┬────────┘      └───────────────────┘
                                           │
                           Loads: Brand Book + Brand Script + style.json
```

### Data Inputs Consumed
*   **Content Strategy Blueprint:** Defines the target slot, format (Reel/Carousel), campaign topic, hook direction, and CTA parameters.
*   **Brand Script `render_engine_summary`:** Distills tone keywords, target audience demographics, emotional hooks, and transformation parameters.
*   **Brand Base `style.json`:** Visual rules (color palette hex codes, framing styles, lighting, camera angles, typography class).
*   **Memory Layer (PGVector):** Relevant Brand Axioms semantically queried and injected to maintain contextual brand constraints (e.g. "Never uses neon highlights").

---

## 3. Prompt Assembly Architecture

Rather than writing monolithic prompt strings from scratch, the Render Engine uses a modular prompt assembly architecture. It compiles payloads by combining structural variables into a standardized layout.

### Visual Prompt Assembly (MCSLA Formula)
Visual prompts are compiled using the **MCSLA** framework (Model, Camera, Subject, Look, Action):
*   `M` — **Model Selector:** Specifies the target generation model based on format (e.g. `flux-dev`, `kling-video`).
*   `C` — **Camera Angle:** Framing and depth instruction (e.g. `close-up handheld camera, macro lens`).
*   `S` — **Subject Description:** The core physical asset (e.g. `clear glass dropper bottle containing yellow hibiscus oil`).
*   `L` — **Look & Style:** Lighting, temperature, and visual constraints loaded from the brand's `style.json` (e.g. `warm golden hour light, long casting shadows, organic coastal palette`).
*   `A` — **Action Context:** What occurs in the frame (e.g. `placed on dark volcanic sand with palm leaf shadows`).

$$\text{Assembled Visual Prompt} = \text{Camera} + \text{" of "} + \text{Subject} + \text{Action} + \text{", "} + \text{Look} + \text{", "} + \text{Aesthetic Category Guidelines}$$

### Copy Prompt Assembly (Caption Builder)
Copy payloads compile textual elements to ensure voice consistency:
*   *Staging:* `Hook Atom + Body Points + CTA Atom + Hashtag Block`
*   *System Constraints:* The engine appends tone descriptors (from the `render_engine_summary`) and a strict list of `cliches_to_avoid` to prevent AI copywriting patterns:
    ```text
    Generate a caption using a [tone_keywords] voice. 
    Hook: [Hook_Atom]
    Provide: [Body_Points]
    Ending: [CTA_Atom]
    Constraint: Do NOT use any of these words: [cliches_to_avoid]
    ```

---

## 4. Model Selection & FAL.ai Integration

The Render Engine routes image and video generation requests to specialized APIs hosted on **Fal.ai** and RENDR networks:

### Standard Model Routing (MVP)
*   **Static Images & Carousel Slides:** Routed to `fal-ai/flux/dev` or `fal-ai/flux-lora` (for high-fidelity brand product iterations).
*   **Reels & Video Content:** Routed to `fal-ai/kling` (for high-stability kinetic motions) or `fal-ai/luma-dream-machine` (for rapid camera panning).

### API Payload Parameters
```json
{
  "prompt": "[Assembled_Visual_Prompt]",
  "image_size": {
    "width": 1080,
    "height": 1350
  },
  "num_inference_steps": 28,
  "guidance_scale": 3.5,
  "sync_mode": true,
  "enable_safety_checker": true
}
```

---

## 5. Product Fidelity System

A major failure mode of generic image generators is the inability to render a client's actual product accurately, often distorting text labels, logo geometry, or packaging shapes. RENDR implements a two-tier product fidelity system:

### Base Tier: Flat Compositing Layer
To keep token costs low and eliminate AI distortion for small businesses, the engine composites pre-approved product cutout assets (transparent PNGs from the DAM) directly onto AI-generated background scenes using HTML canvas overlays or simple compositing pipelines. The AI model generates the background and lighting, and the engine overlays the product with matching drop shadows.

### Pro Tier: LoRA Fine-Tuning and ControlNet
For growth-stage brands demanding high-fidelity realism, the system utilizes custom **Low-Rank Adaptation (LoRA)** models. During onboarding, the system trains a lightweight LoRA model (using 15–20 product photos from multiple angles). When rendering, the engine injects the LoRA trigger keyword into the Fal.ai payload, generating the product directly within the scene with correct reflections, textures, and labels.

---

## 6. Render Mode Routing

The Render Engine determines execution workflows based on the brand's **Brand Maturity Score (BMS)** and pipeline state:

*   **Automated Routing (BMS >= 7):** Prompts are assembled and submitted directly to the generation APIs without manual gate checks, accelerating throughput.
*   **Escalation / Review Routing (BMS <= 2):** If GSB returns low-data or the brand maturity is low, the engine automatically routes assembled prompts to the **Admin Dashboard Prompt Review Queue** for Shalom's validation before initiating API calls.
*   **Error Handoff:** If an API call fails or times out, the engine executes up to 3 retries with exponential backoff before logging a warning and alerting the administrator.

---

## 7. Iteration and Semantic Editing Model

When a client requests an edit to a compiled campaign asset (e.g. "change the visual background but keep the caption"), the engine does not regenerate the entire post:
1.  **Atom Isolation:** The engine identifies the specific target atom changed (Visual Background).
2.  **Payload Reassembly:** Reassembles the MCSLA prompt, replacing only the Look and Action parameters while keeping Model, Camera, and Subject intact.
3.  **Compilation:** Submits the new visual prompt to Fal.ai. Once generated, the engine re-links the asset under `parent_asset_id` to preserve content lineage.

---

## 8. Handoff to the Evaluation Agent

Once Fal.ai or RENDR returns a completed asset URL, the Render Engine suspends the generation workflow and passes the payload to the **Evaluation Agent** (`EVALUATION_AGENT.md`):
*   **Tier 1 Check:** Technical quality validation (visual glitches, extra fingers, text corruption).
*   **Tier 2 Check:** Brand alignment validation (checking color palette consistency and tone compliance).
*   **Handoff Resolution:** If the asset passes, it writes to the client's RenderKit. If it fails, it triggers the **Escalation System** for operator adjustments.

---

## 9. Worked Prompt Assembly Example

### Brand Case Study: "Breeze Island Grill" (Barbados jerk chicken brand)
*   **Campaign Slot:** Educational Carousel Slide 1
*   **Aesthetic Category:** `organic_caribbean` (Warm natural light, unpolished, golden tones)
*   **Target Format:** Carousel image (4:5)

### Visual DNA (from style.json)
*   *Colors:* `#E67E22` (spicy orange), `#27AE60` (lime green), `#F39C12` (golden mango).
*   *Lighting:* Sun-dappled natural outdoor light.
*   *Composition:* Documentary candid, shallow depth of field.

### Assembled Visual Prompt (MCSLA Payload)
> **"Close-up documentary candid photograph of a ceramic plate with smoking hot Bajan jerk chicken slices and a fresh mango garnish, placed on a weathered teak wood table. Natural sun-dappled outdoor light, shallow depth of field, warm golden ochre color tones, organic Caribbean texture feel. 4k resolution, high product fidelity."**

### Assembled Copy Prompt (Caption Builder)
> **"Generate a caption for Breeze Island Grill using an expert, warm, proudly local Bajan tone. Hook: 'Most people over-marinate their jerk chicken. Here is what actually happens to the texture.' Body: Explain the cost of over-marinating (mushy fibers), teach the correct window (12-18 hours max), and provide a simple tip. CTA: 'Save this for your next barbecue weekend.' Cliches to avoid: 'next-level', 'mouth-watering', 'revolutionary'. tone_keywords: ['Bajan', 'Warm', 'Expert', 'Direct'].**

---

## 10. What This Document Does Not Define

*   **Evaluation Score Rubrics:** The detailed criteria used to score visual anomalies and brand alignment are defined in `EVALUATION_AGENT.md`.
*   **Database Asset Schema:** The columns and tags used to persist generated assets are specified in `DAM.md`.
*   **Client Onboarding Forms:** The guided questionnaire mechanics are governed by `ONBOARDING_FLOWS.md`.

---

## 11. Source Citations

*   `rendr-secondary-features.md` — Visual pipelines, modular prompt structures, and iteration models.
*   `03-rendr-ai-architecture.md` — AI agents description and Mastra workflow orchestration.
*   `PIPELINE_V2.md` — Orchestration layers and data pipeline position.
*   `BRAND_SCRIPT_SCHEMA.md` — Reference schemas for the `render_engine_summary` block.
