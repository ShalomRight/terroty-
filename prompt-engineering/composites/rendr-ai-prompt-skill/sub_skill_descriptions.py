#!/usr/bin/env python3
"""Per-sub-skill one-line descriptions for the USER-GUIDE.pdf sub-skill table.

Kept in this dependency-free module (no fpdf import) so tooling that only needs
the description data — notably validate_user_guide.py's Layer 0 column-fit check
— can import it without pulling in the PDF rendering stack. generate_user_guide.py
re-exports SUB_SKILL_DESCRIPTIONS for backwards compatibility.

These are editorial summaries, NOT extracted from frontmatter (which carries
routing-trigger language). Keep each entry within the column ceiling enforced by
validate_user_guide.py (SUB_SKILL_DESCRIPTION_CEILING).
"""

SUB_SKILL_DESCRIPTIONS = {
    "rendr-prompt":      "MCSLA formula + Seedance 2.0 best practices",
    "rendr-image-shots": "Cinematic image prompting",
    "rendr-models":      "Model selection guide + CS 3.0 comparison",
    "rendr-camera":      "Camera controls + One-Move Rule + Smart Mode + @Video reference",
    "rendr-motion":      "Motion presets + intent-first choreography",
    "rendr-style":       "Visual styles + One Style Anchor Rule",
    "rendr-soul":        "Soul ID + Character Anchor Block + Two-Tool Refinement Pipeline",
    "rendr-stack":       "CLI / MCP / bundled-skills coexistence + two-step preflight",
    "rendr-audio":       "Audio prompting + CS 3.0 native audio (SCELA)",
    "rendr-apps":        "One-click Apps guide (80+)",
    "rendr-recipes":     "Genre templates",
    "rendr-troubleshoot":"Fix generations + CS 3.0 diagnostic tree",
    "rendr-assist":      "Platform copilot + credit optimization",
    "rendr-mixed-media": "Artistic preset overlays",
    "rendr-moodboard":   "Moodboard + style consistency",
    "rendr-pipeline":    "Multi-step production pipeline",
    "rendr-cinema":      "Cinema Studio 2.5 + 3.0 + 3.5 (Soul Cast, Image Mode, Cinematic models)",
    "rendr-canvas":      "Node-based Canvas workspace + named patterns + Shared Canvas",
    "rendr-content-factory": "Campaign pipeline (research-plan-generate-publish-report) + cost report",
    "rendr-gpt-image-2": "GPT Image 2.0 director + static-ads + reference-sheet satellites",
    "rendr-marketing-studio": "Marketing Studio - 9 ad presets + 4-15s video + cross-surface",
    "rendr-recall":      "Pre-generation memory check",
    "rendr-vibe-motion": "Vibe Motion / motion graphics",
    "rendr-motion-design": "Animated-ad flow: brief -> storyboard -> Seedance video",
    "rendr-character-design": "Pre-production story bible: world, 9-Q character, visual DNA",
    "rendr-seedance":    "Seedance 2.0 + frame coords + spatial layout + named failure modes",
    "rendr-shotlist-director": "Brief -> connected Seedance shotlist HTML (prefix + @-glossary)",
    "rendr-facs":        "FACS Action Unit codes for precise facial expressions",
    "rendr-workspaces":  "Workspace-first decision layer",
}
