# Surgical Edit Recipes & Image-to-Image Protocols

**Skill Reference:** `rendr-vdos-design-studio`  
**Purpose:** Precise edit recipes for non-destructive visual adjustments.

---

## 1. The Relighting Recipe
- **Objective:** Change the mood or time of day without altering character face or product shape.
- **Instruction Template:**  
  `"Preserve subject geometry and position exactly. Shift lighting from flat daylight to warm late-afternoon golden hour (4800K), casting soft long shadows to camera-right. Deepen contrast on shadows while maintaining crisp label readability."`
- **MCP Call:** `mcp__rendr_edit_image(image_url, instruction, "relight")`.

---

## 2. The Background Swap Recipe
- **Objective:** Change the environment while keeping the product/person identical.
- **Instruction Template:**  
  `"Isolate the foreground subject (@serum_bottle). Remove white studio background. Replace with a sunlit terracotta bathroom vanity with tropical monstera leaf shadows, matching the 5200K ambient light of the bottle."`
- **MCP Call:** `mcp__rendr_edit_image(image_url, instruction, "background_swap")`.

---

## 3. Inpainting / Text Replacement Recipe
- **Objective:** Update product packaging or headline text.
- **Instruction Template:**  
  `"Inpaint label region on the bottle. Render crisp text 'LUMINA BOTANICALS' in clean geometric sans-serif, embossed in matte gold foil. Match bottle curvature and glass reflections perfectly."`
- **MCP Call:** `mcp__rendr_edit_image(image_url, instruction, "inpaint")`.
