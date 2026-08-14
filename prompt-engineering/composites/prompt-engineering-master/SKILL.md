---
name: prompt-engineering-master
version: 1.0.0
tier: composite
domain: prompt-engineering
status: active
agent: [creative-director]
inputs: [draft_prompt, model_profile]
outputs: [optimized_prompt]
requires_skills: [mcsla-assembler]
requires_tools: []
requires_kbs: []
prompt_library: none
---

# Prompt Engineering Master

## Purpose
This orchestrates the optimization and refinement of prompts. It merges the capabilities of previous fragmented skills (`prompt-master`, `prompt-improver`, `prompt-template-builder`) into a single, unified workflow.

## When to Use This Skill
Trigger this skill when a draft prompt needs to be elevated or adapted for a specific model's parsing quirks.

## Inputs Required
- **Draft Prompt:** The initial text prompt.
- **Model Profile:** The target generation model (e.g., flux-pro, gpt-image-2).

## Operating Protocol
1. Analyze the draft prompt for structure and clarity.
2. Apply model-specific optimizations (e.g., comma separation vs natural language).
3. Ensure MCSLA alignment if applicable.
4. Output the refined prompt.

## Output Format
Optimized text prompt string.

## Quality Standards
### NEVER:
- Never introduce elements not present or implied in the draft prompt.

### ALWAYS:
- Always adhere to the parsing strengths of the target model profile.
