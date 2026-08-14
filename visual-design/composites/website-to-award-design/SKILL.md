---
name: website-to-award-design
version: 1.0.0
tier: composite
domain: visual-design
status: active
agent: [creative-director]
inputs: [website_screenshot, brand_axioms]
outputs: [redesign_concepts]
requires_skills: []
requires_tools: [generate_image]
requires_kbs: [KB-01]
prompt_library: none
---

# Website to Award Design

## Purpose
This skill transforms an existing website screenshot into an award-winning, high-end design concept. It replaces the platform-locked `fal-redesign` skill, focusing on the design translation capability.

## When to Use This Skill
Trigger this skill when a client requests a visual upgrade or "level-up" of their existing digital presence.

## Inputs Required
- **Website Screenshot:** The current state of the client's website.
- **Brand Axioms:** Retrieved rules for the brand to ensure the redesign stays on-brand.

## Operating Protocol
1. Analyze the input screenshot for layout and content structure.
2. Apply award-tier design heuristics (spacing, typography, visual hierarchy).
3. Call `generate_image` using an image-to-image modality with a premium model endpoint.

## Output Format
Generated design concept image.

## Quality Standards
### NEVER:
- Never lose the core structural intent of the original layout unless explicitly requested.

### ALWAYS:
- Always elevate typography and spacing to premium standards.
