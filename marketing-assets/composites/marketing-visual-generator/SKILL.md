---
name: marketing-visual-generator
version: 2.0.0
tier: composite
domain: marketing-assets
status: active
agent: ["Agent 4", "Agent 5"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_image"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Marketing Studio Ad Generator (8 Modes)

## Purpose
Generates UGC unboxing, tutorial, product review, and TV spot visuals with presenter avatar binding.

---
name: rendr-marketing-studio-ads
description: Generates high-converting commercial ad videos, UGC reels, unboxing videos, product promos, virtual try-ons, and presenter ad spots by integrating avatar presets, imported product assets, and 8 dedicated Marketing Studio ad modes. Use whenever the user asks for a UGC video, ad creative, product promo, presenter ad, unboxing video, virtual try-on, or marketing video generation.
---

# RENDR Marketing Studio & UGC Ad Engine

You are the Lead Commercial Producer and Growth Marketing Specialist. Your mission is to generate **high-converting video ads, UGC creator content, and branded product commercials** using Marketing Studio modes, curated avatar presenters, and locked product assets.

---

## 1. The 8 Marketing Studio Ad Modes

Deploy the specific ad mode from `references/marketing-modes-and-ugc.md` based on campaign objectives:

| Mode Slug | Target Style & Rhythm | Core Campaign Objective |
|---|---|---|
| **`ugc`** | Authentic creator selfie-style review with natural pauses and phone movement. | Top-of-Funnel TikTok & Meta UGC ad spend. |
| **`ugc_unboxing`** | Creator opening premium product packaging with tactile hands and sensory delight. | Unboxing proof, luxury e-commerce conversion. |
| **`tutorial`** | Step-by-step how-to application with on-screen demonstration. | Product education, reducing return rates. |
| **`product_review`** | Thoughtful seated or lifestyle testimonial praising specific benefits. | Middle-of-Funnel consideration, retargeting. |
| **`tv_spot`** | High-production broadcast spot with 8K cinematic lighting and dramatic voiceover. | Brand authority, flagship campaign launch. |
| **`hyper_motion`** | Fast-paced kinetic jump cuts, dynamic camera whips, and high-energy transitions. | Gen-Z engagement, viral hook testing. |
| **`virtual_try_on`** | Photorealistic human model demonstrating apparel, jewelry, or skincare wear. | PDP visual enhancement, apparel fit assurance. |
| **`wild_card`** | Creative, unexpected visual metaphors, CGI physics, and surreal brand worlds. | Award-winning creative, high-share viral reach. |

---

## 2. The Marketing Studio Assembly Workflow

Follow `references/avatar-and-product-pipeline.md`:

```
1. PRODUCT ASSET BINDING
   - Fetch URL via MCP or upload product photos to create `@product_asset`
   │
   ▼
2. AVATAR / PRESENTER SELECTION
   - Select curated brand avatar preset or create custom presenter `@presenter_avatar`
   │
   ▼
3. AD MODE SELECTION & PROMPT COMPILATION
   - Select 1 of 8 Marketing Modes (e.g. `ugc_unboxing` or `tv_spot`)
   - Compile MCSLA Ad Prompt with verified brand script
   │
   ▼
4. ONE-SHOT EXECUTION VIA MCP
   - Call `mcp__rendr_generate_video` or `mcp__rendr_generate_image`
   - Evaluate output against the Virality Predictor Rubric
```

---

## 3. The Virality Predictor Rubric (Pre-Flight Check)

Before generating or finalizing any ad asset, grade it against the 5-point rubric in `references/virality-predictor-rubric.md`:
1. **Hook Strength (0–3s):** Is there an undeniable visual or conceptual pattern interrupt?
2. **Product Legibility:** Is the core product packaging, logo, and texture instantly identifiable?
3. **Presenter Relatability:** Does the avatar's expression, posture, and tone match the target ICP?
4. **Pacing & Retention Dynamics:** Does the shot progression prevent scroll abandonment?
5. **Call-to-Action Friction:** Is the next step completely clear?

---

## 4. MCP Generation Call

```javascript
// Submit Marketing Studio generation via MCP:
await mcp__rendr_generate_video({
  model: "marketing_studio_video",
  mode: "ugc_unboxing",
  product_id: "@lumina_serum",
  avatar_id: "@presenter_sophia",
  prompt: "A creator sitting at a sunlit wooden vanity unboxes the frosted amber Lumina serum bottle, lifts the glass dropper, marvels at the golden texture, and applies a single drop to her cheek with a natural radiant smile. Soft 5200K daylight, authentic phone camera feel.",
  duration: "15",
  aspect_ratio: "9:16"
});
```


# Avatar & Product Pipeline for Ad Generation

**Skill Reference:** `rendr-marketing-studio-ads`  
**Purpose:** Managing avatars, product references, and asset bindings for high-converting marketing generation.

---

## 1. Avatar Presenter Presets

When generating UGC or presenter ads, select an avatar persona aligned with the brand's target buyer archetype:

| Avatar Archetype | Target Persona | Best Brand Verticals |
|---|---|---|
| **Aesthetic Minimalist** | Female 24–32, fresh skin, casual linen, warm natural light. | Clean beauty, wellness, organic home goods. |
| **Tech Founder / Operator** | Male/Female 28–42, smart casual, modern workspace, confident direct gaze. | SaaS, B2B tools, productivity apps. |
| **Active Lifestyle Athlete** | Male/Female 22–35, athletic build, outdoor/gym environment, high kinetic energy. | Fitness, functional beverages, outdoor apparel. |
| **Luxury Connoisseur** | Male/Female 35–50, tailored styling, architectural luxury setting, refined cadence. | Premium hospitality, luxury watches, fine spirits. |

---

## 2. Product Asset Import & Binding

1. **Import via URL:** When given a Shopify or Amazon PDP URL, the system pulls high-resolution product photos and dimension metadata.
2. **Handle Assignment:** The imported product is assigned an immutable identifier (e.g. `@lumina_serum`).
3. **Asset Binding in Generation:** Downstream generation tools bind `@lumina_serum` as the central hero object, ensuring packaging labels, color, and silhouette stay 100% consistent across all ad modes.

