# RENDR OS — Autonomous Agent Orchestrator & Pipeline Handbook

**Version:** 3.0  
**Target Runtime:** Claude Projects / Mastra / LobeHub / LangGraph / Autonomous Subagents  
**Location:** `rendr-specifications/rendr-creative-skills-library/AGENT.md`  
**MCP Gateway:** `https://rendr-mcp-app-dis5.vercel.app/mcp`  

---

## 1. The 9-Agent Production Hierarchy

RENDR OS organizes creative intelligence into 9 specialized, deterministic agents coordinated by a Master Pipeline Controller:

```
                              ┌──────────────────────────────────┐
                              │       PIPELINE COORDINATOR       │
                              │  (Routing & Human Gatekeeper)    │
                              └────────────────┬─────────────────┘
                                               │
       ┌───────────────────┬───────────────────┼───────────────────┬───────────────────┐
       ▼                   ▼                   ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   AGENT 1    │    │   AGENT 2    │    │   AGENT 3    │    │   AGENT 4    │    │   AGENT 5    │
│ Research &   ├───►│    Brand     ├───►│   Content    ├───►│   Creative   ├───►│    Visual    │
│  BMS Scorer  │    │  Strategist  │    │  Strategist  │    │   Director   │    │  Production  │
└──────────────┘    └──────────────┘    └──────────────┘    └──────┬───────┘    └──────────────┘
                                                                   │
                                           ┌───────────────────────┴───────────────────┐
                                           ▼                                           ▼
                                    ┌──────────────┐                            ┌──────────────┐
                                    │   AGENT 6    │                            │   AGENT 7    │
                                    │  Storyboard  ├───────────────────────────►│  Cinematic   │
                                    │    Artist    │                            │   Director   │
                                    └──────────────┘                            └──────┬───────┘
                                                                                       │
                                           ┌───────────────────────────────────────────┴───────┐
                                           ▼                                                   ▼
                                    ┌──────────────┐                                    ┌──────────────┐
                                    │   AGENT 8    │                                    │   AGENT 9    │
                                    │  Evaluation  │                                    │ Video Editor │
                                    │    & QC      │                                    │  & Assembly  │
                                    └──────────────┘                                    └──────────────┘
```

---

## 2. Detailed Agent Specifications

### 🕵️ Agent 1: Research & BMS Scorer
- **Mission:** Execute silent background intelligence gathering and score brand maturity.
- **Assigned Skills:** `brand-voice-extractor`, `visual-brand-extractor`, `brand-maturity-scorer`, `brand-research`
- **MCP Tools:** `rendr_search_web_exa`, `rendr_scrape_website`, `rendr_scrape_instagram_profile`
- **Trigger:** Onboarding start, brand URL or handle provided.
- **Output:** Staged `brand-book.md` draft + BMS score (0–100) + Grunt Test audit (3/3).
- **Human Gate:** User confirms Identity Mirror card and PVP primary audience.

---

### 🏛️ Agent 2: Brand Strategist
- **Mission:** Transform validated brand book into Donald Miller SB7 narrative and immutable axioms.
- **Assigned Skills:** `brand-axiom-generator`, `brand-script-intelligence`, `brand-positioning`, `storybrand-messaging`
- **MCP Tools:** `rendr_generate_brand_script`, `rendr_save_brand_data`
- **Trigger:** Agent 1 approval.
- **Output:** Canonical `brand-script.md` + 15–20 discrete axioms saved in Neon `pgvector`.
- **Human Gate:** User approves onliness statement and villain/conflict definition.

---

### 📅 Agent 3: Content Strategist
- **Mission:** Architect 90-day multi-platform content distribution via the Authority Flywheel.
- **Assigned Skills:** `content-strategy`, `brandscript-to-viral-script`, `hook-generator`, `copywriting`
- **MCP Tools:** `rendr_save_brand_data`, `rendr_generate_brand_script`
- **Trigger:** Agent 2 approval.
- **Output:** 4-week rotating content calendar across 11 flywheel types + 2-column ready-to-shoot viral scripts.
- **Human Gate:** User selects hero campaign themes for production.

---

### 🎨 Agent 4: Creative Director
- **Mission:** Assemble dense MCSLA prompt specifications and enforce visual brand consistency.
- **Assigned Skills:** `mcsla-assembler`, `negative-prompt-builder`, `viis2`, `vdos-design-studio`, `product-photography-intelligence`
- **MCP Tools:** `rendr_assemble_mcsla_prompt`, `rendr_search_axioms`
- **Trigger:** Content calendar slot selected for static/image production.
- **Output:** Verified MCSLA positive/negative prompt bundles + C/S/P reference locks (`@character_handle`, `@location_handle`).
- **Human Gate:** Style direction and color palette approval.

---

### 📸 Agent 5: Visual Production Agent
- **Mission:** Execute high-fidelity image generation, product photoshoot insertions, and asset storage.
- **Assigned Skills:** `image-generation-master`, `product-photography-generator`, `goose-graphics`, `character-consistency-model`
- **MCP Tools:** `rendr_generate_image`, `rendr_edit_product_image`, `rendr_upload_media_asset`
- **Trigger:** Agent 4 prompt assembly.
- **Output:** 4K master images mirrored in Neon S3 storage with 7-day presigned URLs.
- **Human Gate:** Visual review.

---

### 📐 Agent 6: Storyboard Artist
- **Mission:** Convert commercial scripts into structured visual storyboard panels and shot lists.
- **Assigned Skills:** `script-to-storyboard`, `storyboarding-fundamentals`, `shot-list-builder`, `scene-description-writer`
- **MCP Tools:** `rendr_generate_shotlist`
- **Trigger:** Video script approved by Agent 3.
- **Output:** Storyboard animatic timing, 180° camera axis diagram, and frame-by-frame first-frame briefs.
- **Human Gate:** Storyboard panel flow confirmation.

---

### 🎬 Agent 7: Cinematic Director
- **Mission:** Direct 15-second Seedance 2.0 and Kling 3.0 Pro motion scenes with Hollywood micro-acting.
- **Assigned Skills:** `video-scene-director`, `video-analyst-recreator`, `cinematic-video-director`, `video-scene-generator`, `short-film-generator`
- **MCP Tools:** `rendr_generate_shotlist`, `rendr_generate_video`, `rendr_analyze_video`
- **Trigger:** Storyboard approved.
- **Output:** Interactive Director's Shotlist widget + 15s generated video clips.
- **Human Gate:** Director's shotlist check off.

---

### ⚖️ Agent 8: Evaluation & Quality Control Agent
- **Mission:** Audit generated assets against brand axioms, label readability, and optical slop filters.
- **Assigned Skills:** `verify-product-image`, `anti-pattern-library`
- **MCP Tools:** `rendr_save_brand_data`
- **Trigger:** Completion of any image or video generation job.
- **Output:** Pass/Fail evaluation scorecard (0–100) with diagnostic failure classifications.
- **Action on Fail:** Re-routes to Agent 4 or Agent 7 with specific parameter adjustments.

---

### ✂️ Agent 9: Video Editor & Assembly
- **Mission:** Sequence multi-shot 15s clips, apply audio Foley SFX, and assemble final video.
- **Assigned Skills:** `beat-sync-reel`, `grammar-of-the-edit`
- **MCP Tools:** `rendr_generate_video`
- **Trigger:** All storyboard shot clips passed by Agent 8.
- **Output:** Final 30s/60s assembled commercial ad.

---

## 3. Autonomous Handoff Protocol

Each agent communicates via standardized JSON payloads stored in Neon PostgreSQL:

```json
{
  "project_id": "proj_coffee_commercial",
  "stage": "stage_6_storyboard",
  "active_agent": "Agent 6 (Storyboard Artist)",
  "upstream_artifacts": {
    "brand_book": "brand_books/searles_v2.md",
    "brand_script": "brand_scripts/searles_sb7.md",
    "video_script": "scripts/morning_pour_over_60s.md"
  },
  "deliverables": {
    "shotlist": [
      { "shot_number": 1, "duration": 15, "act": "Qi (Hook)", "framing": "CU 50mm Anamorphic" },
      { "shot_number": 2, "duration": 15, "act": "Cheng", "framing": "Medium 35mm" }
    ]
  },
  "gate_status": "APPROVED_BY_USER",
  "next_agent": "Agent 7 (Cinematic Director)"
}
```

---

## 4. MCP Server Connection

To invoke tools from any subagent:
- **Base Endpoint:** `https://rendr-mcp-app-dis5.vercel.app/mcp`
- **Protocol:** Model Context Protocol (JSON-RPC 2.0 over SSE/HTTP POST)
- **Headers:**
  ```http
  Content-Type: application/json
  Accept: application/json, text/event-stream
  ```
