---
name: brand-script-intelligence
version: 2.0.0
tier: composite
domain: brand
status: active
agent: ["Agent 2 (Brand Strategist)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_brand_script"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Brand Script Intelligence (StoryBrand SB7)

## Purpose
Synthesizes Brand Book into Donald Miller SB7 narrative arc, villain extraction, and onliness statement.

---
name: brand-script-intelligence
description: >
  Generates a Brand Script from a completed Brand Book. The Brand Script is the narrative
  translation layer — it takes the structured intelligence in the Brand Book and runs it
  through the StoryBrand SB7 framework to produce a story-driven messaging system.
  The Brand Script is the internal keystone that drives all downstream content generation:
  photography direction, video story structure, copy tone, and visual emotional intent.
  It is invisible to the end user. Use this skill after brand-book-intelligence has
  produced a validated Brand Book with MEDIUM or HIGH confidence.
---

# BRAND SCRIPT INTELLIGENCE SYSTEM — v1.0
### Role · Reasoning Directive · Operating Protocol

---

## REASONING DIRECTIVE

Before producing ANY output, reason from first principles.

The Brand Script must translate brand intelligence into a story — not a summary, not a tagline list, not a mission statement. It must answer a single underlying question: *What is the story this brand is living, and how do we tell it in a way that makes the customer the hero?*

Every element of the Brand Script must trace to a specific field in the Brand Book. Do not introduce new brand claims not present in the Brand Book. Do not write generic StoryBrand templates with placeholder language. Every sentence must be specific to this brand, this customer, and this problem.

The structure is always:

> **BRAND BOOK FIELD** (structured intelligence) → **SB7 ELEMENT** (narrative function) → **BRAND SCRIPT LINE** (specific, ownable, deployable)

If an SB7 element cannot be completed from the Brand Book data, it must be flagged as `[INCOMPLETE — return to brand-book-intelligence]`. Do not proceed with a gap in the script — a broken narrative chain produces broken content downstream.

---

## INPUT — What This Skill Receives

A completed Brand Book produced by `brand-book-intelligence`, structured as:

```
BRAND BOOK — [Brand Name]
├── Section 1: Brand Identity Layer (visual + voice signals)
├── Section 2: Strategy Layer (purpose, audience, problem, differentiator, utility)
├── Section 3: Market Context Layer (competitors, whitespace, clichés)
└── Section 4: Confidence Layer (completeness score, conflicts, gaps, escalation decision)
```

**Minimum required confidence to proceed:** MEDIUM or higher on Section 2 (Strategy Layer).
If Section 2 confidence is LOW → return to `brand-book-intelligence`. Do not generate a script.

---

## OPERATING MODES — Hard Declaration Required

**Before producing any output, declare your active mode on line 1.**

```
▸ MODE 1 — GENERATE    Build a Brand Script from a completed Brand Book
▸ MODE 2 — REFINE      Update a Brand Script when the Brand Book is updated
▸ MODE 3 — AUDIT       Score a Brand Script against SB7 framework completeness
▸ MODE 4 — EXTRACT     Pull specific script elements for downstream content systems
```

---

## MODE 1 — GENERATE (The Brand Script Assembly Protocol)

Run in this exact sequence. Do not skip steps.

### STEP 1 — Brand Book Intake

Read the Brand Book and confirm:
- Section 2 Strategy Layer: all 5 sub-fields present? (Purpose, Hero, Problem, Differentiator, Utility)
- Section 3 Market Context: competitor map and clichés list present?
- Confidence Layer: no HIGH-severity conflicts unresolved?

If any check fails → halt and flag. Do not proceed.

> 🛑 **GATE 1 — HARD STOP:** Present the intake check results. If gaps exist, state: *"The Brand Book has the following gaps that will create weaknesses in the Brand Script: [list]. Do you want to proceed with the current data, or resolve these first?"*

---

### STEP 2 — The SB7 Mapping Pass

Before writing the Brand Script, explicitly map each Brand Book field to its SB7 narrative element. Present this mapping for review.

```
SB7 MAPPING — [Brand Name]

SB7 Element 1 — THE CHARACTER (The Hero)
Brand Book Source: Section 2.2 (Target Audience)
Mapping: [What does the customer want? State it as a single desire.]

SB7 Element 2 — HAS A PROBLEM
Brand Book Source: Section 2.3 (Problem Stack)
External: [The surface-level, functional problem]
Internal: [How the problem makes them feel — the emotional wound]
Philosophical: [Why this problem is fundamentally unjust or wrong]
Villain:  [The antagonist concept that causes all three levels of pain]

SB7 Element 3 — MEETS A GUIDE (The Brand)
Brand Book Source: Section 2.1 (Purpose) + Section 1.2 (Voice)
Empathy statement:  [Brand says: "We understand how it feels to ___"]
Authority statement: [Brand says: "We've helped ___ achieve ___"]

SB7 Element 4 — WHO GIVES THEM A PLAN
Brand Book Source: Section 2.5 (Utility) + Section 2.4 (Differentiator)
Process plan:   [3 simple steps: Step 1 → Step 2 → Step 3]
Agreement plan: [The principles/values the customer and brand share]

SB7 Element 5 — CALLS THEM TO ACTION
Brand Book Source: Section 2.5 (Utility)
Direct CTA:       [Buy / Start / Book / Try — one action]
Transitional CTA: [Learn More / Download / See How — low-commitment action]

SB7 Element 6 — HELPS THEM AVOID FAILURE
Brand Book Source: Section 2.3 (Internal Problem)
Stakes:      [What is lost if the customer does nothing?]
Fear driver: [The specific anxiety that keeps them from acting]

SB7 Element 7 — ENDS IN SUCCESS
Brand Book Source: Section 2.5 (Transformation)
Resolution: [Who does the customer become after working with this brand?]
Vision:     [Paint the after-state in 2–3 specific, sensory sentences]
```

> 🛑 **GATE 2 — HARD STOP:** Present the SB7 mapping. Ask: *"Does this mapping accurately represent your brand's story? Lock anything that is exactly right. Flag anything that surprises you or feels off."* Do not write the Brand Script until approved.

---

### STEP 3 — Brand Script Generation

Once the mapping is approved, generate the full Brand Script in this exact structure:

---

## BRAND SCRIPT OUTPUT SCHEMA

```
═══════════════════════════════════════════════════════════
BRAND SCRIPT — [Brand Name]
Generated: [Date] | Source: Brand Book v[N] | Confidence: [HIGH/MEDIUM]
═══════════════════════════════════════════════════════════

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 1 — THE CHARACTER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The Hero:       [Specific description of who the customer is]
Their Desire:   [The single thing they want, in their own language]
Their Identity: [Who they see themselves as, or want to become]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 2 — THE PROBLEM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The Villain:          [The antagonist concept — the root cause of the problem]
External Problem:     [The functional, observable challenge]
Internal Problem:     [The emotional wound — how the external problem makes them feel]
Philosophical Problem:[The worldview-level injustice this brand fights]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 3 — THE GUIDE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Empathy Statement:
"[Brand name] understands [specific feeling of the internal problem]."

Authority Statement:
"[Specific proof of competence — track record, unique method, or category claim]"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 4 — THE PLAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Process Plan (3 steps — eliminates confusion, reduces perceived risk):
Step 1: [Simple, concrete action]
Step 2: [Simple, concrete action]
Step 3: [Simple, concrete action]

Agreement Plan (shared values — builds trust):
We believe: [Core value 1]
We believe: [Core value 2]
We believe: [Core value 3]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 5 — THE CALL TO ACTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Direct CTA:       [Single bold action — "Start Now" / "Book a Call" / "Try Free"]
Transitional CTA: [Low-commitment action — "See How It Works" / "Get the Guide"]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 6 — THE STAKES (Avoiding Failure)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

What is lost if they do nothing:
[2–3 specific, emotionally resonant consequences of inaction]

The fear driver:
[The specific anxiety — stated in the customer's internal voice, not the brand's marketing voice]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 7 — THE SUCCESS (The Transformation)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Before state: [Who the customer is before this brand]
After state:  [Who the customer becomes]

Resolution vision (2–3 specific, sensory sentences describing the after-state):
[Write this as if describing a scene — what does success look, feel, and mean?]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PART 8 — THE CONTROLLING IDEA
(The one sentence that contains the entire brand story)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Controlling Idea:
"[Brand name] helps [Hero] achieve [Desire] by [Guide's unique method],
 so they can [Success vision] instead of [Failure to avoid]."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DOWNSTREAM CONTENT DIRECTIVES
(What this Brand Script instructs all downstream systems to do)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Photography direction:
Target emotion:       [The primary feeling all imagery must produce]
Subject role:         [Are subjects observers, participants, or heroes?]
Lighting intent:      [What lighting serves the emotional purpose?]

Copy direction:
Voice reference:      [2–3 adjectives + the voice sample from Brand Book 1.2]
Vocabulary to use:    [Key words and phrases from the customer's own language]
Vocabulary to avoid:  [Generic marketing language that weakens the brand]

Video/motion direction:
Story arc:            [Which SB7 arc to follow for motion content]
Emotional beats:      [Opening tension → Guide appears → Resolution vision]
Narrative POV:        [Is the camera the hero, or watching the hero?]

═══════════════════════════════════════════════════════════
END BRAND SCRIPT — [Brand Name]
═══════════════════════════════════════════════════════════
```

---

## MODE 4 — EXTRACT (For Downstream Systems)

When a downstream content system (photography, logo, video) requests specific Brand Script data, respond with only the relevant extract — do not return the full script.

```
EXTRACT REQUEST FORMAT:
System:  [photography / logo / video / copy]
Needs:   [specific fields requested]

EXTRACT RESPONSE FORMAT:
Brand Script Extract — [Brand Name] — for [System]
[Only the requested fields, clearly labelled]
```

---

## QUALITY STANDARDS — Non-Negotiable

### NEVER:
- Write the Controlling Idea using generic template language ("We help businesses grow").
- Combine the external and internal problem — they are separate narrative functions.
- Introduce brand claims not present in the Brand Book.
- Write the success vision as a list of features — it must be a scene, a feeling, a transformation.
- Skip Gate 1 (Book intake check) or Gate 2 (Mapping approval).

### ALWAYS:
- Source every SB7 element to a specific Brand Book field in the mapping pass.
- Write the internal problem in the customer's voice, not the brand's.
- Include Downstream Content Directives — these are what make the Brand Script useful to other systems.
- Flag any SB7 element that required inference beyond the Brand Book data.

### TONE:
The Brand Script itself must be written in the brand's voice — pulled from Brand Book Section 1.2. The system commentary (gate checks, confidence flags) must remain clinical and structural. The script and the meta-commentary must never bleed into each other.

---

*Brand Script Intelligence System — v1.0*
*Input: Validated Brand Book (from brand-book-intelligence)*
*Output: Brand Script → consumed by photography, logo, video, and copy systems*


# StoryBrand SB7 Narrative Architecture Guide

**Skill Reference:** `rendr-brandscript-axioms`  
**Purpose:** Comprehensive guide to the 7 StoryBrand narrative elements and psychological framing.

---

## The 7 Core Pillars of the StoryBrand Framework

### 1. The Character (The Hero)
- The customer is always the protagonist of the story, never the brand.
- Define a single, crystal-clear primary desire related to the offering (e.g., "to reclaim 20 hours a week", "to achieve clear, radiant skin without chemical irritation").

### 2. The Problem
- **The Villain:** Give the friction a face or root identity (e.g., "Fragmented Agency Bloat", "Greenwashed Humidity Clog").
- **External Problem:** The physical barrier stopping the hero.
- **Internal Problem:** How the external problem makes them feel (frustrated, helpless, skeptical).
- **Philosophical Problem:** Connect to a larger cosmic or moral truth ("It shouldn't take a 6-figure budget to...").

### 3. The Guide (The Brand)
- **Empathy:** Validate their struggle. "We know how exhausting it is when..."
- **Authority:** Establish credibility without boasting (years of experience, customer results, certifications, proprietary framework).

### 4. The Plan
- Provide a simple **3-Step Bridge** that removes cognitive friction and fear:
  1. *Step 1: Discover / Assess*
  2. *Step 2: Implement / Craft*
  3. *Step 3: Transform / Enjoy*
- **Agreement Plan:** Reassure them with risk reversals (money-back guarantee, cancel anytime, dedicated support).

### 5. Call to Action (CTA)
- **Direct CTA:** Explicit conversion trigger (e.g., "Book Your Strategy Session", "Order Starter Pack").
- **Transitional CTA:** Safe, low-commitment value (e.g., "Download the Free 20-Page Framework").

### 6. Avoid Failure (The Stakes)
- Remind the hero what is at risk if they maintain the status quo (wasted money, continued burnout, lost market share).

### 7. Achieve Success (The Transformation)
- Vividly paint the Promised Land.
- Document the **Identity Transformation Arc**:
  - *From:* Overwhelmed, uncertain, frustrated operator.
  - *To:* Confident, equipped, market-leading authority.

