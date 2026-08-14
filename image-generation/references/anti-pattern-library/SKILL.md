---
name: anti-pattern-library
version: 1.0.0
tier: reference
domain: image-generation
status: active
agent: [creative-director, evaluation-agent]
inputs: [none]
outputs: [anti-pattern definitions]
requires_skills: []
requires_tools: []
requires_kbs: []
prompt_library: none
---

# ANTI_PATTERN_LIBRARY.md
**Status:** CANONICAL  
**Version:** 1.0  
**Owner:** Shalom Sutherland  
**Last Updated:** June 2026  
**Decision Reference:** DEC-013 (Taste Filter Stack), DEC-030 (Tier 1 Evaluation Criteria)  
**Role:** Defines RENDR's Anti-Pattern Library — the negative constraint layer of the Taste Filter Stack. Documents all four anti-pattern categories, the full entry structure per pattern, industry cliché tracking, and the management process for maintaining the library over time.

---

## What the Anti-Pattern Library Is

The Anti-Pattern Library is the formal record of what RENDR refuses to produce. It is not a moderation system. It is a taste system — a structured collection of visual patterns, design approaches, and aesthetic failures that the system is trained to recognise, avoid, and flag whenever they appear in generated outputs.

Most AI creative systems learn exclusively from positive examples: study what good work looks like, generate more like it. RENDR's approach is different. Taste is not only knowing what greatness looks like — it is reliably filtering out mediocrity. The Anti-Pattern Library is how RENDR operationalises that filtering.

The library sits inside the Taste Filter Stack as the negative constraint layer. Every generation passes through this formula (DEC-013):

```
Reference Systems + Style Systems + Prompt Systems − Anti-Pattern Systems = Final Output
```

Anti-patterns function as negative prompts, prompt exclusions, and Evaluation Agent flags simultaneously. Some patterns are hard blocks — objective failures that trigger automatic regeneration. Others are soft flags — judgment calls that are surfaced to the admin with a warning and resolved by human review.

The Anti-Pattern Library is a first-class library in RENDR's knowledge architecture. Like the Style Index and Brand Base, it is curated by Shalom through the Admin Dashboard Anti-Pattern Manager and expands over time as new failure modes are identified from client sessions and market trends.

---

## Design Principle

> Every positive pattern should have a corresponding anti-pattern. RENDR should learn not only what high-quality work looks like, but also what generic, overused, low-signal, or AI-derived work looks like — so quality is improved through both attraction and rejection.

References pull generations toward quality. Anti-patterns push generations away from mediocrity. The two constraints work together.

---

## The Four Anti-Pattern Categories

### Category 1 — AI Slop

Common artifacts and failure modes that emerge from AI image generation when left unconstrained. These patterns appear because generative models average toward visual spectacle — they default to dramatic, detailed, complex outputs regardless of whether those qualities serve the brand or subject.

AI Slop patterns are almost always a symptom of insufficient constraint at the prompt level. The Taste Filter Stack is designed to prevent them from being generated in the first place; the Evaluation Agent is designed to catch any that slip through.

**Severity:** Hard block (technical failures) or soft flag (pattern-based), depending on the specific pattern.

---

### Category 2 — Generic Design

Design approaches that are technically competent but visually interchangeable — they could belong to any brand in any industry and communicate nothing specific. Generic design is not about ugliness; it is about absence of signal. A flawlessly executed startup gradient layout is still a failure if the brand it represents has nothing to do with tech.

Generic design erodes brand distinctiveness. RENDR's core value proposition is brand-grounded generation. A generic output is a direct failure of that proposition regardless of how technically clean it is.

**Severity:** Soft flag (judgment required — what is generic for one brand may be appropriate for another in a different context).

---

### Category 3 — Cheapness Signals

Visual traits associated with low-quality production — patterns that signal to a viewer, consciously or not, that the brand lacks investment, attention, or professional credibility. Cheapness signals are the visual equivalent of typos: they undermine trust even when everything else is correct.

**Severity:** Soft flag (brand-specific — some brands intentionally cultivate lo-fi or raw aesthetics that could superficially resemble cheapness signals but are deliberate style choices).

---

### Category 4 — Trend Fatigue

Styles or aesthetic approaches that were once distinctive but have become so widely copied that they now register as generic. Trend fatigue follows a predictable lifecycle: a style emerges as innovative → becomes popular → becomes ubiquitous → loses all signal value. The Anti-Pattern Library tracks where specific aesthetic trends are in this lifecycle.

**Severity:** Soft flag (time-sensitive — trends move at different speeds in different markets. A trend that is fatigued in global fashion may still be fresh in Caribbean SMB markets).

---

## Full Entry Structure

Each anti-pattern in the library is a structured object — not just a label or a negative prompt string. This structure makes the library queryable, actionable, and maintainable over time.

```typescript
interface AntiPattern {
  id:                  string              // UUID, system-generated
  name:                string              // short, specific, memorable name
  category:            'ai_slop' | 'generic_design' | 'cheapness_signal' | 'trend_fatigue'
  description:         string              // what the pattern looks like and why it fails
  detection_method:    'evaluation_agent' | 'prompt_exclusion' | 'manual_review' | 'all'
  severity:            'hard_block' | 'soft_flag'
  industry_relevance:  string[]            // industries where this pattern is most damaging
  prompt_exclusion:    string | null       // negative prompt text to append when this pattern is a risk
  replacement:         string | null       // what to do instead
  example_images:      string[]            // Supabase Storage URLs of reference images showing the pattern
  active:              boolean             // can be deactivated without deletion
  source:              'manual_curator' | 'system_detected' | 'client_session'
  created_at:          timestamptz
  last_updated:        timestamptz
}
```

---

## Category 1 — AI Slop: Full Pattern Entries

### AP-001 — Malformed Extremities
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Hands, fingers, feet, or other extremities exhibit distortion, extra digits, fused joints, or physically impossible anatomy. The most common and most visible AI generation artifact. Instantly destroys trust in the image.  
**Detection:** Evaluation Agent (Tier 1 — criterion 1)  
**Prompt exclusion:** `perfect hands, correct anatomy, natural finger count`  
**Replacement:** Crop compositions to exclude hands, or generate hands separately with a dedicated hand-quality prompt.

---

### AP-002 — Garbled In-Image Text
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Text elements within the generated image — labels, signs, packaging, captions — render as incoherent symbol strings or nonsense characters. A hard technical failure that signals AI generation immediately and undermines product credibility.  
**Detection:** Evaluation Agent (Tier 1 — criterion 2)  
**Prompt exclusion:** Avoid requesting readable text in generated images; overlay text in post-processing instead.  
**Replacement:** Generate the base image without text. Add copy as a text layer in the asset delivery pipeline.

---

### AP-003 — Facial Distortion
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Faces exhibit melting features, asymmetric eyes, extra facial elements, or uncanny valley rendering that makes the subject look inhuman or disturbing. Particularly damaging in lifestyle and people-centric content where authentic human connection is the point.  
**Detection:** Evaluation Agent (Tier 1 — criterion 3)  
**Prompt exclusion:** `realistic portrait, consistent facial features, natural expression`  
**Replacement:** Use face-consistency models or inpainting for people-centric shots. For low-maturity Brand Script brands, use product-only compositions to avoid face generation entirely.

---

### AP-004 — Physics-Defying Floating Objects
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Objects appear suspended in the scene with no physical grounding — no shadow, no surface contact, no logic to their position. The image feels constructed rather than captured.  
**Detection:** Evaluation Agent (Tier 1 — criterion 4)  
**Prompt exclusion:** `grounded composition, natural physics, objects on surfaces`  
**Replacement:** Direct compositions explicitly: describe the surface, the relationship between objects, and the ground plane.

---

### AP-005 — Impossible Reflections
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Reflective surfaces (glass, water, metal, eyes) contain impossible or physically inconsistent reflections — images that don't match the scene environment, are mirrored incorrectly, or show entirely different content from what the scene contains.  
**Detection:** Evaluation Agent (Tier 1 — criterion 5)  
**Prompt exclusion:** `consistent reflections, natural lighting, physically accurate surfaces`  
**Replacement:** Minimise reflective surfaces in prompt descriptions, or specify non-reflective material alternatives.

---

### AP-006 — Object Boundary Failures
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Objects in the scene are duplicated, partially missing, or merged into surrounding elements — a product with two handles, a logo that bleeds into the background, text that fuses with adjacent surfaces.  
**Detection:** Evaluation Agent (Tier 1 — criterion 6)  
**Prompt exclusion:** `clean object boundaries, distinct elements, no merging`  
**Replacement:** Simplify the scene. Fewer distinct objects in a composition reduces boundary failure probability significantly.

---

### AP-007 — Generation Seams and Tiling Artifacts
**Category:** AI Slop  
**Severity:** Hard block  
**Description:** Visible grid patterns, repeated texture tiles, or obvious seams at image edges where compositing failed or the model tiled content to fill the frame. Immediately reads as machine-generated.  
**Detection:** Evaluation Agent (Tier 1 — criterion 7)  
**Prompt exclusion:** Specify seamless backgrounds or solid colour backgrounds rather than complex patterned environments.  
**Replacement:** Use solid-colour, gradient, or bokeh backgrounds instead of detailed environmental textures.

---

### AP-008 — "Everything Is Epic" Syndrome
**Category:** AI Slop  
**Severity:** Soft flag  
**Description:** Dramatic, cinematic, high-contrast lighting applied indiscriminately to mundane subjects with no brand or product justification. A cup of coffee rendered with the gravity and lighting of a superhero film. The spectacle is disconnected from the subject.  
**Industry relevance:** All industries, especially food & beverage, beauty, wellness  
**Detection:** Evaluation Agent (Tier 1 — criterion 19) + Prompt review  
**Prompt exclusion:** Match lighting description to brand aesthetic category — see Style Index for per-category lighting guidance.  
**Replacement:** Direct lighting from the brand's aesthetic category entry. `organic_caribbean` calls for natural golden hour. `editorial_luxury` calls for controlled studio. Never apply generic "cinematic" lighting without aesthetic category justification.

---

### AP-009 — Meaningless Visual Complexity
**Category:** AI Slop  
**Severity:** Soft flag  
**Description:** Dense texture, pattern, and detail that serves no compositional subject and obscures rather than enhances. The image is visually busy but communicates nothing. A symptom of unconstrained generation where the model fills available pixels with pattern.  
**Industry relevance:** All industries  
**Detection:** Evaluation Agent (Tier 1 — criterion 20)  
**Prompt exclusion:** `clean composition, clear subject hierarchy, intentional detail only`  
**Replacement:** Specify negative space requirements explicitly. Reference the brand's aesthetic category for guidance on appropriate visual density. `minimalism_philosophy` brands should always have explicit negative space prompts.

---

### AP-010 — Zero Brand Specificity
**Category:** AI Slop  
**Severity:** Soft flag  
**Description:** The output could belong to any brand in any industry — it carries no distinguishing signal from the brand's visual identity, aesthetic category, or content strategy. This is the most strategically damaging AI slop pattern because it makes the output worthless as brand content even when it is technically clean.  
**Industry relevance:** All industries  
**Detection:** Evaluation Agent (Tier 1 — criterion 21), Brand Axiom injection failure  
**Prompt exclusion:** Not a prompt exclusion problem — this is a Brand Axiom retrieval failure. Ensure relevant axioms are being injected before flagging prompt.  
**Replacement:** Review the brand's Brand Axiom set. If axiom retrieval is producing zero-specificity outputs, the axiom set may need to be regenerated or the retrieval query refined.

---

## Category 2 — Generic Design: Full Pattern Entries

### AP-011 — Stock Photo Aesthetic
**Category:** Generic Design  
**Severity:** Soft flag  
**Description:** Output reads as a stock photograph — generic model, generic setting, no brand-specific product or environment, interchangeable with any brand in the same industry. The image has no identifying signal that connects it to a specific business.  
**Industry relevance:** All industries, especially food & beverage, beauty, wellness, professional services  
**Prompt exclusion:** Include product description, brand environment, and specific visual style in every prompt. Stock photo aesthetics result from prompts that describe the subject category without specifying brand context.  
**Replacement:** Every prompt must contain: product specificity, environment specificity, and aesthetic category specificity. Generic prompts produce generic images.

---

### AP-012 — Overused Startup Gradient Aesthetic
**Category:** Generic Design / Trend Fatigue  
**Severity:** Soft flag  
**Description:** Purple-to-pink or blue-to-teal gradients applied as a background or as the primary visual element, with no brand justification. Associated with 2017–2022 SaaS and tech startup branding. Now signals generic digital-first branding regardless of the actual industry.  
**Industry relevance:** All industries — most damaging for food, fashion, and wellness brands with no tech affiliation  
**Detection:** Evaluation Agent (Tier 1 — criterion 18)  
**Prompt exclusion:** Specify background and colour approach from the brand's colour palette directly.  
**Replacement:** Reference `brand_books.color_palette` for brand-specific colour. Flag the appropriate aesthetic category for colour guidance.

---

### AP-013 — Copy-Paste Social Media Template Feel
**Category:** Generic Design  
**Severity:** Soft flag  
**Description:** Output appears to be generated from a standard social media template — predictable layout, centre-aligned product on solid background, generic CTA placement. Looks identical to thousands of other brands' content, especially prevalent on Canva-generated content.  
**Industry relevance:** Food & beverage, beauty, retail, fashion  
**Prompt exclusion:** Specify composition approach from the brand's Creative Direction Framework category rather than allowing default centred layout.  
**Replacement:** Reference the brand's `aesthetic_category` composition dimension from `CREATIVE_DIRECTION_FRAMEWORK.md` to direct non-standard layout choices.

---

## Category 3 — Cheapness Signals: Full Pattern Entries

### AP-014 — Cluttered Composition
**Category:** Cheapness Signal  
**Severity:** Soft flag  
**Description:** Too many visual elements competing for attention with no clear hierarchy. The viewer's eye has no single entry point. Reads as lack of creative direction or last-minute asset assembly.  
**Industry relevance:** All industries, especially food, retail, events  
**Prompt exclusion:** Specify a single primary subject and a clear subject-environment relationship.  
**Replacement:** Apply the brand's negative space guidance from their aesthetic category. For `organic_caribbean` and `editorial_luxury`, generous negative space is standard.

---

### AP-015 — Inconsistent Typography in Composites
**Category:** Cheapness Signal  
**Severity:** Soft flag  
**Description:** Within a single composite image, multiple typefaces are used without system or reason — or the same typeface appears at different weights, sizes, or colours without visual logic. Signals lack of design system.  
**Detection:** Evaluation Agent (Tier 1 — criterion 15)  
**Replacement:** Typography in composites should use a maximum of two typeface roles: one for hierarchy, one for body or accent. Colour and weight variations must follow a system.

---

### AP-016 — Random Colour Relationships
**Category:** Cheapness Signal  
**Severity:** Soft flag  
**Description:** Colours within the image have no relationship to each other or to the brand's colour palette — they appear assembled randomly rather than selected with intent. Signals lack of brand system.  
**Detection:** Evaluation Agent (Tier 1 — criterion 16)  
**Prompt exclusion:** Specify the brand's colour palette explicitly in every prompt. Never use generic colour descriptions ("blue", "red") — always use brand-specific palette references or hex approximations.  
**Replacement:** Every prompt must reference `brand_books.color_palette`. If the brand has no confirmed palette (low-maturity score), use Brand Base industry defaults as a constrained set.

---

### AP-017 — Third-Party Watermarks
**Category:** Cheapness Signal  
**Severity:** Soft flag  
**Description:** Visible watermarks, logos, or brand marks from third-party stock libraries, platforms, or tools appearing in the generated or composed image. Signals unlicensed asset usage.  
**Detection:** Evaluation Agent (Tier 1 — criterion 17)  
**Replacement:** All visual assets must be generated or cleared for commercial use. No stock library watermarks are acceptable in any client deliverable.

---

## Category 4 — Trend Fatigue: Pattern Entries

### AP-018 — Vaporwave Overuse
**Category:** Trend Fatigue  
**Severity:** Soft flag  
**Description:** The pastel-purple-pink-teal vaporwave palette applied as a default aesthetic rather than as a specific brand direction. Was fresh in 2018–2020; now registers as a generic nostalgia aesthetic applied without intent.  
**Industry relevance:** High impact in wellness, food, beauty where organic authenticity is expected  
**Active:** True (still frequently appearing in AI-generated content)

---

### AP-019 — Grain-on-Everything Lo-Fi Simulation
**Category:** Trend Fatigue  
**Severity:** Soft flag  
**Description:** Film grain or noise applied to images as an automatic "authenticity" signifier, regardless of whether the brand's aesthetic actually calls for it. Grain as default rather than grain as deliberate style choice.  
**Industry relevance:** Fashion, food, lifestyle  
**Note:** Grain is appropriate for `retro_analogue`, `organic_caribbean`, and some `handcraft_artisan` aesthetics. It is a cheapness signal or trend fatigue signal for `editorial_luxury`, `luxury_premium`, and `glassmorphism_ui`.

---

### AP-020 — Glassmorphism as Background Default
**Category:** Trend Fatigue  
**Severity:** Soft flag  
**Description:** Frosted glass blur panels applied as a universal background treatment regardless of brand context. Peaked in 2021–2022 as a UI trend; now signals derivative design when used as the default rather than as a specific aesthetic direction.  
**Industry relevance:** Most damaging for non-tech brands — food, retail, wellness, Caribbean SMBs  
**Note:** Glassmorphism remains appropriate for `glassmorphism_ui` aesthetic category brands. Flag only when applied to brands in other aesthetic categories.

---

## Industry Cliché Lists

Industry clichés are specific to how anti-patterns manifest in particular verticals. They are stored as `brand_books.industry_cliches` on each brand record — extracted during the Research Layer phase from the brand's category and onboarding context.

These are generated programmatically from Brand Base industry intelligence, not managed as individual anti-pattern entries. Examples by industry:

| Industry | Common Clichés to Flag |
|---|---|
| Hair & Beauty | "Transform your look", "Because you're worth it", golden-backlit hair bounce shots, shampoo-commercial colour saturation |
| Food & Beverage | Fork-piercing-food composition, generic rustic wood surface, "farm to table" language in any caption |
| Fashion | White-background floating product with shadow, generic model pose on white cyclorama, "elevate your style" |
| Wellness | Sunrise-silhouette photography, "journey", "holistic", candles-and-pebbles compositions |
| Professional Services | Generic handshake image, blue-gradient backgrounds, "results-driven", "strategic partnership" |
| Caribbean SMB (general) | Carnival colours applied to non-carnival contexts, "paradise" language, resort hotel aesthetic applied to local brands |

---

## The Anti-Pattern System in the Taste Filter Stack

The Anti-Pattern Library interacts with the generation system at three levels:

**Level 1 — Prompt Prevention**  
Anti-patterns with `detection_method: 'prompt_exclusion'` contribute negative prompt text to every generation prompt via the Taste Filter Stack. The Render Engine assembles these exclusions before generation begins.

**Level 2 — Evaluation Agent Enforcement**  
Anti-patterns with `detection_method: 'evaluation_agent'` are enforced by the Evaluation Agent's Tier 1 criteria list. Hard blocks trigger automatic regeneration. Soft flags surface to admin review.

**Level 3 — Manual Curation**  
Anti-patterns with `detection_method: 'manual_review'` are not automatically detectable — they require Shalom's judgment during session review. These are the subtle taste failures that automation cannot reliably catch: a technically clean image that nonetheless feels generic, derivative, or inconsistent with the brand's voice.

Full specification of how anti-patterns are assembled into prompts: `TASTE_FILTER_STACK.md`

---

## Management Process

The Anti-Pattern Library is a living system. New patterns emerge as AI generation technology evolves, as new aesthetic trends peak and fatigue, and as client session reviews identify failure modes not previously captured.

### Adding a New Pattern

A new anti-pattern can be added when:
- A pattern appears repeatedly in Evaluation Agent escalations (automatic signal)
- Shalom identifies a failure mode during manual session review (curated signal)
- A trend crosses the threshold from "common" to "fatigued" based on market observation

All new patterns are added through the Admin Dashboard Anti-Pattern Manager with status `active: true`.

### Retiring a Pattern

Patterns can be retired (set to `active: false`) when:
- A trend that was fatigued has become rare enough to no longer require exclusion
- An AI model update makes a previously common artifact extremely unlikely
- A pattern was too broadly defined and was flagging appropriate stylistic choices

Retired patterns are never deleted — they are archived with `active: false` for historical reference.

### Per-Brand Exemptions

Brands in certain aesthetic categories may have anti-patterns that don't apply to them. A `handcraft_artisan` brand should not have `AP-009 — Meaningless Visual Complexity` applied — visual richness is part of the category. A `retro_analogue` brand should not have `AP-018 — Vaporwave Overuse` applied if vaporwave IS their stated aesthetic.

[SUGGESTED — reasoning: Per-brand anti-pattern exemption logic needs to be defined in `TASTE_FILTER_STACK.md` once the Creative Direction Framework is confirmed. The exemption rules will follow from the aesthetic category specifications.] `[SUGGESTED — pending DEC-031 confirmation]`

---

## What This Document Does Not Define

- How anti-patterns are assembled into generation prompts as negative constraints — see `TASTE_FILTER_STACK.md`
- The Evaluation Agent's full two-tier evaluation logic and scoring outcomes — see `EVALUATION_AGENT.md`
- The SQL schema for storing anti-pattern records in the admin system — this is managed through the Admin Dashboard Anti-Pattern Manager, see `ADMIN_DASHBOARD.md`
- The Brand Base's role in providing industry cliché defaults when a brand has not been individually researched — see `BRAND_BASE.md`

---

## PENDING DECISION TRACKER UPDATE

| ID | Document | Section | Gap | Suggestion | Tag |
|---|---|---|---|---|---|
| PD-001 | ANTI_PATTERN_LIBRARY.md | Per-brand anti-pattern exemptions | Exemption logic not fully specified — needs Creative Direction Framework to complete | Define exemption rules in TASTE_FILTER_STACK.md after DEC-031 Creative Direction Framework is confirmed | [SUGGESTED — pending DEC-031 confirmation] |

---

## Source Citations

Primary: `rendr-media-kits.md` — Anti-Pattern Library concept, four category definitions (AI Slop, Generic Design, Cheapness Signals, Trend Fatigue), anti-pattern object structure, Taste Filter formula, manual + automatic classification approach, design principle (attraction + rejection)  
Decision reference: `DECISIONS.md` DEC-013 (Taste Filter Stack formula), DEC-030 (Tier 1 hard block and soft flag criteria lists — cross-referenced for specific pattern entries)  
Evaluation context: `EVALUATION_AGENT.md` — Tier 1 Universal Quality Gate criteria; soft flag and hard block definitions used for severity classification  
