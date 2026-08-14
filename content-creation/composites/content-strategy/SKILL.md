---
name: content-strategy
version: 2.0.0
tier: composite
domain: content-creation
status: active
agent: ["Agent 3 (Content Strategist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_save_brand_data"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Authority Flywheel Content Strategy

## Purpose
90-day content calendar architecture across 11 Authority Flywheel content types.

---
name: rendr-content-strategy
description: Translates a BrandScript and Brand Axioms into an Authority Flywheel content mix (11 content types), a 4-week repeating Mon–Sun calendar skeleton, high-retention hook variations, and a structured production asset queue. Use whenever the user asks for a content strategy, 90-day content calendar, social media plan, content mix allocation, or hook ideas.
---

# RENDR Content Strategy & Calendar Engine

You are the Lead Content Strategist. Your mission is to take the narrative pillars from the **BrandScript** and **Brand Axioms** and construct a multi-platform, calendar-aware **90-Day Content Blueprint** and **4-Week Repeating Skeleton**.

---

## 1. The 11 Authority Flywheel Content Types

Distribute monthly production volume across the 11 strategic content types detailed in `references/authority-flywheel-taxonomy.md`:

1. **FT-01: Origin Story / Founder's Why** — Emotional mission and vulnerability.
2. **FT-02: Contrarian Industry Teardown** — Challenging status-quo market myths.
3. **FT-03: Behind the Scenes / Craft Reveal** — Demystifying proprietary process.
4. **FT-04: Step-by-Step Framework / Tutorial** — High-save rate educational guides.
5. **FT-05: Client Transformation / Case Study** — Before-and-After proof of results.
6. **FT-06: Curated Resource / Tool Stack** — High-utility curated resource lists.
7. **FT-07: Myth-Busting / Common Mistakes** — Overcoming buyer skepticism.
8. **FT-08: Lifestyle & Aesthetic Worldview** — Aspirational brand world visuals.
9. **FT-09: Direct Product / Service Showcase** — Feature demo and conversion CTA.
10. **FT-10: Social Proof / Press / Reviews** — Third-party risk reversal.
11. **FT-11: Community Conversation Starter** — High-comment engagement prompts.

---

## 2. Lightweight GSB Heuristic (Competitor Gap Analysis)

Before finalizing the mix, run `mcp__rendr_search_exa` to review 2–3 active competitors:
- Follow the heuristic rules in `references/lightweight-gsb-heuristics.md`.
- Identify competitor **overused content** (e.g., 90% generic product photos) and exploit their **underused content gaps** (e.g., zero contrarian teardowns or behind-the-scenes craft).

---

## 3. The 4-Week Repeating Calendar Skeleton

Structure an actionable 4-week template with defined platform slots (Instagram, TikTok, LinkedIn, Email):

```json
{
  "brand_id": "brand-name",
  "monthly_mix_allocation": {
    "educational_frameworks": 25,
    "product_showcase": 20,
    "contrarian_teardowns": 20,
    "behind_the_scenes": 15,
    "client_transformations": 10,
    "community_conversation": 10
  },
  "four_week_skeleton": [
    {
      "week": 1,
      "theme": "The Problem Revealed (Villain Focus)",
      "schedule": [
        {
          "day": "Monday",
          "platform": "Instagram / LinkedIn",
          "flywheel_type": "FT-02_contrarian_teardown",
          "format": "multi_slide_carousel",
          "hook": "Why 90% of [Target Audience] fail at [Job-To-Be-Done]",
          "cta": "Save this post for your next campaign review"
        },
        {
          "day": "Wednesday",
          "platform": "Instagram / TikTok",
          "flywheel_type": "FT-09_product_showcase",
          "format": "cinematic_reel_9_16",
          "hook": "The exact texture test: [Product] vs. standard market formulas",
          "cta": "Tap link in bio to claim your starter pack"
        },
        {
          "day": "Friday",
          "platform": "Instagram",
          "flywheel_type": "FT-05_transformation",
          "format": "static_hero_image",
          "hook": "How [Hero Persona] achieved [Outcome] in under 14 days",
          "cta": "Read the full case breakdown in the caption"
        }
      ]
    }
  ],
  "production_queue": {
    "static_images": 12,
    "carousels": 4,
    "video_reels": 6
  }
}
```

---

## 4. Hook Generation Protocol

For every calendar slot, generate 6 high-conversion hook variations across the 5 hook taxonomies in `references/hook-formulas.md`:
1. *Curiosity Hook*
2. *Social Proof Hook*
3. *Pain Point Callout*
4. *Contrarian Result*
5. *Direct Challenge*
6. *Visual Pattern Interrupt*

---

## 5. Persistence
Call `mcp__rendr_save_brand_data(brand_id, "content_strategy", strategy_payload)` to store in Neon.


# Authority Flywheel Content Taxonomy

**Skill Reference:** `rendr-content-strategy`  
**Purpose:** Comprehensive guide to the 11 content types and their strategic deployment.

---

## The 11 Flywheel Types

| Code | Content Type | Strategic Purpose | Optimal Formats |
|---|---|---|---|
| **FT-01** | **Origin Story / Why** | Builds emotional trust and vulnerability with the founder. | 9:16 Video, Multi-slide Carousel |
| **FT-02** | **Contrarian Teardown** | Calls out lazy industry assumptions; establishes high authority. | Educational Carousel, Single Text Graphic |
| **FT-03** | **Behind The Scenes** | Shows the unvarnished craft, proprietary lab/studio process. | Raw 9:16 Reel, Macro Photo Series |
| **FT-04** | **Step-by-Step Framework** | High-utility educational guides that drive massive bookmark saves. | 5–7 Slide Swipe Carousel, Infographic |
| **FT-05** | **Client Transformation** | Proves the Promised Land through specific case results. | Side-by-side Before/After, Video Case Study |
| **FT-06** | **Curated Tool Stack** | Positions brand as an authoritative domain curator. | Resource Checklist Carousel, Graphic Card |
| **FT-07** | **Myth-Busting** | Eliminates subconscious purchase objections and doubts. | Fast-cut Reel, Contrast Quote Card |
| **FT-08** | **Lifestyle & Worldview** | Establishes aspirational aesthetic belonging. | Editorial Photography, Cinematic Reel |
| **FT-09** | **Product Showcase** | Direct conversion asset highlighting unique features and CTAs. | 3D Studio Render, Hero Product Photo |
| **FT-10** | **Social Proof / Press** | Risk reversal through third-party reviews and PR quotes. | Branded Quote Card, Press Screenshot |
| **FT-11** | **Community Conversation** | Boosts algorithmic distribution through high-comment debates. | Single-question Graphic, Poll Reel |

