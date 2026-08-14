---
name: brand-axiom-generator
version: 2.0.0
tier: atom
domain: brand
status: active
agent: ["Agent 2 (Brand Strategist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_save_brand_data"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Brand Axiom Generator

## Purpose
Generates 15-20 immutable brand axioms across 5 categories and formats for pgvector vectorization.

# Brand Axiom Taxonomy & Vectorization Schema

**Skill Reference:** `rendr-brandscript-axioms`  
**Purpose:** Structural rules and database schema for generating 15–20 atomic Brand Axioms.

---

## 1. Axiom Definition & Formulation Rules

A Brand Axiom is a discrete, single-sentence constraint that can be evaluated as a true/false condition during creative generation.

### Good vs. Bad Axioms:
- ❌ *Bad (Vague):* "Make the photos look nice and modern."
- ✅ *Good (Deterministic):* "All product imagery must feature warm morning side-lighting (5200K) with soft dappled shadows; never use harsh direct camera flash."

---

## 2. The 5 Axiom Categories

### Category 1: `visual` (3–5 Rules)
- Lighting color temperature and directionality.
- Lens focal length and depth of field (e.g., 50mm / 85mm portrait lenses).
- Texture requirements (matte paper, frosted glass, film grain).
- Color palette dominance (60% dominant, 30% secondary, 10% accent).

### Category 2: `voice` (3–5 Rules)
- Sentence cadence (short, punchy vs. flowing editorial).
- Headline structure (lead with active verbs, contrast structures).
- Prohibited vocabulary (no corporate buzzwords like 'synergy', 'disruptive').

### Category 3: `audience` (3–4 Rules)
- Target persona lifestyle anchors and environments.
- Psychological objections to preemptively address.

### Category 4: `positioning` (3–4 Rules)
- Category contrast rules ("We are a creative operating system, not a generic freelancer pool").
- Unique proprietary mechanism naming.

### Category 5: `anti_pattern` (3–5 Rules)
- Prohibited AI visual artifacts (floating objects, plastic skin, lens flares).
- Prohibited industry tropes and cheap stock imagery.

---

## 3. Database Schema (Neon PostgreSQL)

```sql
CREATE TABLE brand_axioms (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  brand_id VARCHAR(64) NOT NULL,
  category VARCHAR(32) NOT NULL CHECK (category IN ('visual', 'voice', 'audience', 'positioning', 'anti_pattern')),
  axiom_text TEXT NOT NULL,
  confidence VARCHAR(16) DEFAULT 'high',
  embedding vector(1536),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Cosine index for RAG prompt injection:
CREATE INDEX ON brand_axioms USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);
```

