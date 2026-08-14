---
name: product-photography-generator
version: 1.0.0
tier: composite
domain: product-photography
status: active
agent: [creative-director]
inputs: [product_reference, brand_axioms]
outputs: [product_images]
requires_skills: [product-photography-intelligence, mcsla-assembler]
requires_tools: [generate_image, save_asset]
requires_kbs: [KB-01, KB-02]
prompt_library: none
---

# Product Photography Generator

## Purpose
This skill generates professional product photography, replacing the old `rendr-product-photoshoot` skill. It uses premium models (like GPT Image 2 or Flux Pro) to produce high-fidelity studio or lifestyle shots of physical products.

## When to Use This Skill
Trigger this skill when the campaign brief requires visual assets featuring the brand's physical products.

## Inputs Required
- **Product Reference:** The source images of the physical product (if image-to-image).
- **Brand Axioms:** Retrieved rules for the brand.

## Operating Protocol
1. Call `product-photography-intelligence` to determine the correct Aristotelian setup (lighting, staging).
2. Call `mcsla-assembler` to build the final prompt.
3. Call `generate_image` using the premium endpoint profile.
4. Call `save_asset` for the generated result.

## Output Format
List of generated image asset IDs.

## Quality Standards
### NEVER:
- Never use draft-tier models for product photography.
- Never deform the product's core silhouette or branding.

### ALWAYS:
- Always enforce lighting consistency with the brand's visual axioms.
