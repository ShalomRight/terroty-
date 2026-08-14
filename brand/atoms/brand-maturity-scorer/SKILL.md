---
name: brand-maturity-scorer
version: 2.0.0
tier: atom
domain: brand
status: active
agent: ["Agent 1 (Research Agent)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_save_brand_data"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Brand Maturity Scorer (BMS)

## Purpose
Calculates the 8-dimension Brand Maturity Score (0-100) and executes Donald Miller Grunt Test audit.

# Brand Maturity Score (BMS) Rubric & Grunt Test

**Skill Reference:** `rendr-onboarding-brandbook`  
**Purpose:** 8-dimension quantitative evaluation of brand clarity and maturity.

---

## 1. The 8 BMS Dimensions (Scored 1–10)

| Dimension | Evaluation Focus | High Score Indicators (8–10) |
|---|---|---|
| **1. Visual Identity Clarity** | Logo, typography, color palette, design systems | Explicit HEX codes, font hierarchy, consistent style tokens |
| **2. Brand Voice Consistency** | Cadence, tone, vocabulary, style guidelines | Clear 3x3 voice profile, explicit prohibited vocabulary |
| **3. Social Presence Depth** | Post frequency, engagement quality, channel mix | Consistent posting rhythm, strong community interactions |
| **4. Content Quality Score** | Production value, cinematography, composition | High visual hierarchy, custom imagery, zero cheap AI artifacts |
| **5. Audience Definition** | ICP specificity, pain point resonance, jobs-to-be-done | Quantified demographic and psychographic persona profile |
| **6. Positioning Clarity** | Onliness statement, category contrast, edge definition | Crystal-clear category contrast vs. status-quo alternatives |
| **7. Asset Completeness** | Product renders, founder photos, mockups, b-roll | Rich library of high-resolution reference assets |
| **8. Market Differentiation** | Proprietary mechanism, unique IP, defensible moat | Demonstrable unique value proposition that cannot be copied |

$$\text{BMS Composite Score} = \frac{\sum_{i=1}^{8} \text{Dimension}_i}{8} \times 10 \quad (\text{Scale: } 0 - 100)$$

---

## 2. The 5-Second Grunt Test Diagnostic

A foundational diagnostic to ensure zero cognitive load for the buyer:

1. **What do you offer?** (Must be answerable in $\le 5$ words).
2. **How will it make my life better?** (Clear personal benefit/outcome).
3. **What do I need to do to buy it?** (Frictionless, obvious direct CTA).

*If any question fails, flag the specific pillar for sharpening in Stage 2 (Brand Strategist).*

