---
name: product-photography-pipeline
version: 2.0.0
tier: pipeline
domain: image-generation
status: active
agent: ["Agent 4", "Agent 5", "Agent 8"]
inputs: ["Project Brief", "Brand Context"]
outputs: ["Production Output", "Prompt Specification"]
requires_tools: ["rendr-mcp-app", "rendr_edit_product_image"]
endpoint: "https://rendr-mcp-app-dis5.vercel.app/mcp"
---

# Product Photography Generation Pipeline

## Purpose
Executes full loop: Product Spec -> Lighting Rig -> In-Scene Edit -> S3 Upload -> QC Verification.

## Product Photography Pipeline
1. `product-photography-intelligence`
2. `rendr_edit_product_image`
3. `verify-product-image`
4. `rendr_upload_media_asset`
