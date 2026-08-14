---
name: brand-intelligence-pipeline
version: 2.0.0
tier: pipeline
domain: brand
status: active
agent: ["Pipeline Coordinator", "Agent 1", "Agent 2"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_save_brand_data"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Full Brand Intelligence Pipeline

## Purpose
End-to-end orchestration: Intake -> Background Scraping -> Identity Mirror -> PVP Audience -> SB7 -> Axioms -> Neon DB.

## Complete Pipeline Flow
1. `brand-research` via `rendr_search_web_exa` & `rendr_scrape_website`
2. `brand-maturity-scorer` calculation
3. `brand-book-intelligence` creation
4. `brand-script-intelligence` SB7 synthesis
5. `brand-axiom-generator` pgvector persistence.
