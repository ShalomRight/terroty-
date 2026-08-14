---
name: script-to-video
version: 2.0.0
tier: pipeline
domain: video-generation
status: active
agent: ["Agent 6", "Agent 7", "Agent 9"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_generate_video"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Script to Video Production Pipeline

## Purpose
Script -> Storyboard -> FRAME Image Briefs -> 15s Seedance/Kling Clips -> Final Assembly.

## Script to Video Pipeline
1. `rendr_generate_brand_script`
2. `rendr_generate_shotlist`
3. `rendr_generate_image` (First Frame Brief)
4. `rendr_generate_video` (Motion Chaining).
