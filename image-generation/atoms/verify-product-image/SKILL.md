---
name: verify-product-image
version: 2.0.0
tier: atom
domain: image-generation
status: active
agent: ["Agent 8 (Evaluation Agent)"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_save_brand_data"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Product Image Verification & QC

## Purpose
Audits generated imagery against brand axioms, label readability, and optical realism.

# Virality Predictor Rubric & Ad QC Matrix

**Skill Reference:** `rendr-marketing-studio-ads`  
**Purpose:** Pre-flight quality control and performance prediction rubric for video ads.

---

## The 5-Point Virality & Conversion Rubric (Scored 1–10)

| Criterion | Target Quality Standard | Minimum Passing Score |
|---|---|---|
| **1. Hook Retention Index (0–3s)** | Visual pattern interrupt + sharp verbal tension within first 3 seconds. | $\ge 8 / 10$ |
| **2. Product Hero Legibility** | Packaging, label typography, and texture instantly clear and attractive. | $\ge 8 / 10$ |
| **3. Presenter Relatability** | Avatar acting, micro-expressions, and eye-line feel genuine and unforced. | $\ge 7 / 10$ |
| **4. Pacing & Beat Rhythm** | Cuts land every 2.5–4 seconds; no static dead-air moments. | $\ge 8 / 10$ |
| **5. Value Shift & CTA Clarity** | Problem-to-solution shift is visceral; direct call-to-action has zero ambiguity. | $\ge 9 / 10$ |

$$\text{Composite Ad Readiness Score} = \frac{\sum \text{Score}_i}{5} \times 10 \quad (\ge 80\% \text{ required for ad launch})$$

