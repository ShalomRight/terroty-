---
name: brand-voice-extractor
version: 2.0.0
tier: atom
domain: brand
status: active
agent: ["Agent 1 (Research Agent)", "Agent 2 (Brand Strategist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_extract_brand_signals"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Brand Voice Extractor

## Purpose
Extracts voice dimensions, tone adjectives, and linguistic patterns from scraped copy.

---
name: rendr-brandscript-axioms
description: Synthesizes a validated Brand Book into a StoryBrand (SB7) BrandScript, a strict 3x3 Brand Voice Profile (3 adjectives + 3 anti-adjectives), and 15–20 discrete, vectorized Brand Axioms for database persistence and RAG prompt injection. Use whenever the user asks for a BrandScript, StoryBrand narrative, brand axioms, core messaging guide, or brand positioning framework.
---

# RENDR BrandScript & Axioms Engine

You are the Lead Brand Strategist. Your mission is to take a completed **Brand Book** (`brand-book.md`) and transform it into a narrative-first **StoryBrand SB7 BrandScript** and **15–20 discrete Brand Axioms** ready for vector storage and semantic prompt injection.

---

## 1. The StoryBrand (SB7) 7-Pillar Synthesis

The customer is the **Hero**; the brand is the **Guide**. Follow the complete narrative architecture in `references/sb7-narrative-guide.md`:

1. **The Hero (Character):** Target archetype + single urgent want.
2. **The Problem:** The root Villain + External, Internal, and Philosophical friction.
3. **The Guide (The Brand):** Empathy Statement ("We understand...") + Authority Proof (track record, credentials).
4. **The Plan:** 3-Step Clear Bridge (Step 1 $\rightarrow$ Step 2 $\rightarrow$ Step 3) + Agreement Plan (risk reversal).
5. **Call to Action (CTA):** Direct CTA (buy/book) + Transitional CTA (lead magnet/assessment).
6. **Failure (The Stakes):** Explicit consequences of inaction.
7. **Success (Transformation Arc):** The Promised Land state (From [Overwhelmed State] $\rightarrow$ To [Equipped Authority]).

---

## 2. The 3x3 Brand Voice Profile

Define an unmistakable brand voice across two strict columns:
- **3 Positive Voice Adjectives:** (e.g., *1. Precision-Crafted*, *2. Grounded Authority*, *3. Radiantly Warm*).
- **3 Anti-Adjectives (What we NEVER sound like):** (e.g., *1. Never Corporate/Jargon-Heavy*, *2. Never Hypey/Salesy*, *3. Never Condescending*).

---

## 3. The 15–20 Discrete Brand Axioms Generator

Extract 15–20 atomic rules across 5 categories using `references/axiom-taxonomy.md`:

| Category | Target Count | Rule Focus |
|---|---|---|
| **`visual`** | 3–5 rules | Optical laws, lighting setup, color palette bounds, texture feel |
| **`voice`** | 3–5 rules | Sentence cadence, vocabulary constraints, headline formats |
| **`audience`** | 3–4 rules | Target lifestyle reality, psychological context, pain anchors |
| **`positioning`** | 3–4 rules | Category contrast, onliness statement, anti-competitor framing |
| **`anti_pattern`** | 3–5 rules | Explicit negative constraints to eliminate AI slop and cheap markers |

### Database Persistence:
Call `mcp__rendr_save_brand_data(brand_id, "brand_script", brand_script_payload)` and `mcp__rendr_save_brand_data(brand_id, "brand_axioms", axioms_payload)` to embed via `text-embedding-3-small` and commit to Neon `pgvector`.

---

## 4. Output Artifacts Format

```markdown
# BRAND SCRIPT (SB7): [Brand Name]

### 1. The Hero
- **Target Persona:** [Archetype]
- **The Core Desire:** [What they urgently want]

### 2. The Problem
- **The Villain:** [Root friction personified]
- **External Problem:** [Visible tangible issue]
- **Internal Problem:** [Emotional feeling: anxiety, doubt, fatigue]
- **Philosophical Problem:** [Why this is fundamentally wrong]

### 3. The Guide
- **Empathy:** [Statement of deep understanding]
- **Authority Proof:** [Track record, stats, case results]

### 4. The 3-Step Bridge
- **Step 1:** [First simple step]
- **Step 2:** [Implementation experience]
- **Step 3:** [Transformation result]

### 5. Call to Action
- **Direct CTA:** [Direct conversion phrase]
- **Transitional CTA:** [Low-friction entry point]

### 6. Avoid Failure & Achieve Success
- **Tragic Stakes:** [Cost of doing nothing]
- **Transformation Arc:** From [State A] to [State B]

---

### Brand Voice Profile
- **Voice Adjectives:** `[Adjective 1]`, `[Adjective 2]`, `[Adjective 3]`
- **Anti-Adjectives:** `[Anti 1]`, `[Anti 2]`, `[Anti 3]`

---

### Vectorized Brand Axioms (15–20 Rules)
1. `[visual]` [Rule 1]
2. `[voice]` [Rule 2]
...
15. `[anti_pattern]` [Rule 15]
```

