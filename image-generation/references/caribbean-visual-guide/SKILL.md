---
name: caribbean-visual-guide
version: 1.0.0
tier: reference
domain: image-generation
status: active
agent: [creative-director, evaluation-agent]
inputs: [none]
outputs: [visual style specs]
requires_skills: []
requires_tools: []
requires_kbs: []
prompt_library: none
---

# CREATIVE_DIRECTION_FRAMEWORK.md
**Status:** SUGGESTED  
**Version:** 1.0  
**Owner:** Shalom Sutherland  
**Last Updated:** June 2026  
**Decision Reference:** DEC-031 (Creative Direction Framework Structure)  
**Role:** Establishes the 8-dimension visual styling system for the RENDR platform — detailing the specifications for the 5 priority Caribbean aesthetic categories, placeholder templates for the remaining 37 categories, and explaining how these rules feed the Render Engine.

---

> [!IMPORTANT]
> **[SUGGESTED — specs for priority categories pending DEC-031 confirmation]**  
> The 8-dimension styling matrix and the specific values for the 5 Caribbean priority categories are proposed standards. They are subject to change once Shalom Sutherland reviews and confirms DEC-031.

---

## 1. What the Creative Direction Framework Is

The Creative Direction Framework is RENDR's visual translation layer. It bridges the gap between high-level brand identity (such as tone, voice, and target audience) and the pixel-level execution of the Render Engine. 

Without this framework, image generation models produce generic, uncontrolled visual styles. RESCALING an image or appending generic tags like "photorealistic" or "high-resolution" does not establish brand alignment. The Creative Direction Framework decomposes any visual style into **eight distinct structural dimensions**, allowing the system to enforce strict, predictable, and repeatable aesthetic standards for every generated image.

---

## 2. The 8 Dimensions of Visual Styling

RENDR evaluates and controls every visual asset across an eight-dimension matrix. These dimensions form the basis of the prompts sent to generation pipelines and are used by the Evaluation Agent to score output compliance:

| Dimension | Technical Definition | Controlled Parameters & Range |
|---|---|---|
| **Composition** | The geometric arrangement of visual elements within the frame. | Centered · Rule of thirds · Asymmetric · Diagonal/dynamic · Documentary candid · Editorial grid |
| **Camera Energy** | The physical presence, movement, and capturing style of the camera. | Static/tripod-composed · Handheld documentary · Action motion-forward · Drone aerial |
| **Lighting** | The source, quality, temperature, and direction of light. | Natural golden hour · Soft diffuse window · Studio controlled · Saturated artificial · Dappled botanical |
| **Color Approach** | The primary color palette, saturation levels, and chromatic relationships. | Warm earth + tropical pop · Saturated carnival palette · Saturated lush greens · Monochromatic · Ivory/gold/charcoal luxury |
| **Texture & Materiality**| The physical surfaces, tactile details, and materials present in frame. | Smooth product glass · Organic raw stone/wood · Handcrafted woven fiber · Vivid metallic · Imperfect clay/earth |
| **Negative Space** | The ratio of empty/breathing room to active subject detail. | Generous (60%+) · Balanced (40–60%) · Dense/layered (<40%) |
| **Depth of Field** | The focus depth and degree of background blur (bokeh). | Shallow (isolating subject) · Deep (all in focus) · Layered (foreground framing elements blurred) |
| **Subject-Environment** | The contextual relationship between the product and its surroundings. | Product-led (minimalist backdrop) · Lifestyle-led (community/action) · Concept-led (abstract/symbolic) |

---

## 3. Caribbean Market Priority Categories

While the `STYLE_INDEX.md` contains 42 aesthetic categories across 8 super-families, the MVP prioritizes **five core categories** that represent the vast majority of Caribbean consumer brands, artisan businesses, and hospitality services.

---

### 3.1 `organic_caribbean` [SUGGESTED]
*   **Target Domain:** Local food, beverage, skincare, and lifestyle brands focusing on natural ingredients and community roots.
*   **Styling Specification:**
    *   *Composition:* Documentary candid. Subjects are framed naturally, captured in mid-action rather than formally posed.
    *   *Camera Energy:* Handheld, caught-not-composed look. Creates a sense of direct participant observation.
    *   *Lighting:* Natural golden hour. Mimics the warm, directional light of early morning or late afternoon Caribbean sun.
    *   *Color Approach:* Warm earth tones (terracotta, sand, wood) accented by tropical highlights (mango yellow, papaya orange).
    *   *Texture & Materiality:* Natural materials, handcrafted surfaces, rough wood, raw linen, weathered clay.
    *   *Negative Space:* Balanced (40–60%). The frame feels clean but populated with context.
    *   *Depth of Field:* Shallow focus, keeping the primary subject sharp while background community details drift into a warm blur.
    *   *Subject-Environment:* Lifestyle-led. The product is shown in active use within local environments.

---

### 3.2 `editorial_luxury` [SUGGESTED]
*   **Target Domain:** High-end hospitality, boutique resorts, luxury rum, and premium accessories.
*   **Styling Specification:**
    *   *Composition:* Precise editorial grid, formal symmetry, strong horizontal and vertical alignment.
    *   *Camera Energy:* Static, tripod-composed, highly controlled. Zero hand-held shake or dynamic angles.
    *   *Lighting:* Studio clean, directional, high-contrast. Crisp shadows highlighting product edges.
    *   *Color Approach:* Neutral luxury palette. Dominated by ivory, warm whites, dark charcoal, and subtle gold highlights.
    *   *Texture & Materiality:* Smooth premium surfaces, polished marble, fine glass, brushed gold, crisp paper.
    *   *Negative Space:* Generous (60%+). The product has ample breathing room, signaling exclusivity.
    *   *Depth of Field:* Shallow. The product is isolated sharply, with background architectural lines blurred.
    *   *Subject-Environment:* Product-led. Minimalist backdrops where the environment serves as a clean canvas.

---

### 3.3 `bold_island` [SUGGESTED]
*   **Target Domain:** Festivals, street food, beachwear, event promotion, and youth-oriented beverage brands.
*   **Styling Specification:**
    *   *Composition:* High-energy, dynamic diagonal lines. Implies motion and active participation.
    *   *Camera Energy:* Motion-forward, action angles, low-perspective tilts.
    *   *Lighting:* Saturated natural sunlight or vibrant artificial neon. Strong, direct illumination with high contrast.
    *   *Color Approach:* Saturated carnival palette. Saturated turquoise, hot coral, vivid yellow, and royal blue.
    *   *Texture & Materiality:* Bold plastic patterns, reflective glass, wet condensation droplets, vivid fabrics.
    *   *Negative Space:* Dense (<40%). The frame is packed with color, action, and layers.
    *   *Depth of Field:* Deep focus. Both the subject and the surrounding environment are sharp to capture full energy.
    *   *Subject-Environment:* Lifestyle-led. Celebratory, party, and festival contexts where the product is part of the energy.

---

### 3.4 `tropical_island` [SUGGESTED]
*   **Target Domain:** Eco-tourism, organic products, juice bars, botanical beauty, and beachfront dining.
*   **Styling Specification:**
    *   *Composition:* Immersive botanical. Subject is framed or partially enveloped by natural foliage.
    *   *Camera Energy:* Documentary or controlled editorial.
    *   *Lighting:* Dappled natural light. Sunlight filtering through leaves, creating complex patterns of light and shadow.
    *   *Color Approach:* Botanical palette. Dominated by lush palm greens, deep turquoise water, and soft coral.
    *   *Texture & Materiality:* Organic, woven, natural fibers, palm leaves, coarse sea sand, glass.
    *   *Negative Space:* Balanced (40–60%).
    *   *Depth of Field:* Layered depth. Leaves in the extreme foreground are blurred, the product is sharp, and the background forest or sea is softly blurred.
    *   *Subject-Environment:* Environment-led. The product sits embedded within the natural Caribbean ecosystem.

---

### 3.5 `handcraft_artisan` [SUGGESTED]
*   **Target Domain:** Small-batch pottery, woven goods, coffee roasters, local chocolate makers, and hand-stitched apparel.
*   **Styling Specification:**
    *   *Composition:* Intimate close-ups, process-focused layouts showing hands or crafting tools.
    *   *Camera Energy:* Handheld, close proximity, tactile feel.
    *   *Lighting:* Warm window light or soft, indirect natural morning light.
    *   *Color Approach:* Earthy warm, muted tones. Brown, ochre, soft olive, cream, and copper.
    *   *Texture & Materiality:* Tactile, rough, imperfect materials, textured clay, spun yarn, unpolished metals, raw paper.
    *   *Negative Space:* Balanced (40–60%).
    *   *Depth of Field:* Shallow. Tactile textures in the direct workspace are sharp, other elements fall off rapidly.
    *   *Subject-Environment:* Process-led. Focused on the act of creation and the materials rather than just the final object.

---

## 4. Remaining 37 Categories

The remaining 37 categories defined in the `STYLE_INDEX.md` (e.g., `minimalist_scandi`, `vaporwave_neon`, `industrial_loft`) utilize a standardized placeholder configuration. When an onboarding client requires a category outside the initial 5, Shalom builds out the specific 8-dimension styling rule inside the Admin Dashboard, which is then saved to the system database.

```markdown
Category ID: [Category Name]
- Composition: [Value]
- Camera Energy: [Value]
- Lighting: [Value]
- Color Approach: [Value]
- Texture & Materiality: [Value]
- Negative Space: [Value]
- Depth of Field: [Value]
- Subject-Environment: [Value]
```

---

## 5. Integration: Feeding the Render Engine

The Render Engine reads the client's assigned category from the database and maps the 8 dimensions into a structured prompt instruction block.

```
                   Client Brand Profile (e.g. organic_caribbean)
                                        │
                                        ▼
             Look up organic_caribbean in Creative Direction Framework
                                        │
                                        ▼
             Assemble 8-dimension prompt values:
             - "documentary candid style"
             - "handheld camera aesthetic"
             - "natural golden hour lighting"
             - "warm earth and mango yellow tones" ...
                                        │
                                        ▼
             Render Engine generates final prompt string:
             "Close-up photograph of [product], mango hot sauce bottle.
              Style: documentary candid style, handheld camera aesthetic.
              Lighting: natural golden hour lighting, long warm shadows.
              Colors: warm earth and mango yellow tones.
              Background: textured wood surface..."
```

By structuring the prompt variables, RENDR avoids erratic model interpretations and guarantees that every generated image strictly aligns with the brand's designated visual superfamily.

---

## 6. What This Document Does Not Define

*   **Platform Image Dimensions:** The actual aspect ratio crops mandated by individual social channels (→ `PLATFORM_BEHAVIOR_MODELS.md`).
*   **The Full List of 42 Categories:** The naming, categorization, and superfamily organization of all visual styles (→ `STYLE_INDEX.md`).
*   **Evaluation Score Thresholds:** The scoring boundaries used to accept or reject images based on these style rules (→ `EVALUATION_AGENT.md`).

---

## 7. Source Citations

*   [style-index-taxonomy-v2.md](file:///Users/shalomsutherland/Documents/rendr-scafold/render_system_docs/supporting%20docs/style-index-taxonomy-v2.md) — Source list of all 42 categories and the database mappings.
*   [STYLE_INDEX.md](file:///Users/shalomsutherland/Documents/rendr-scafold/render_system_docs/RENDR_Documentation_Session/STYLE_INDEX.md) — The active canonical reference for aesthetic categories.
*   [DECISIONS.md](file:///Users/shalomsutherland/Documents/rendr-scafold/render_system_docs/RENDR_Documentation_Session/DECISIONS.md#L456-L493) — The suggested decision definition for DEC-031.


---


# STYLE_INDEX.md
**Status:** CANONICAL  
**Version:** 1.0  
**Owner:** Shalom Sutherland  
**Last Updated:** June 2026  
**Decision Reference:** DEC-020 (Admin Dashboard manages Style Index), DEC-013 (Taste Filter Stack)  
**Role:** The complete aesthetic category taxonomy for RENDR. Defines all 42 categories across 8 super-families — each with its visual signature, prompt seed, dictionary style coverage, and category pairings. The Style Index is the primary aesthetic classification system used by the Render Engine, the Taste Filter Stack, the Brand Book aesthetic assignment, and the Admin Dashboard Style Index Manager.

---

## What the Style Index Is

The Style Index is RENDR's aesthetic intelligence layer. It organises all visual styles into a structured taxonomy that agents can read and reference to produce brand-consistent creative outputs.

The Style Index does two things simultaneously. It is a classification system — every brand is assigned a primary `aesthetic_category` during the Brand Book phase, and this category drives how the Render Engine interprets creative direction. It is also a reference library — the Admin Dashboard exposes the full Style Index as a curated, manageable knowledge base that Shalom maintains and expands over time.

The taxonomy covers 42 categories mapped across 8 super-families. Each category covers one or more entries from the Design Style Dictionary (83 styles total). Super-families scope similarity searches at query time — they are derived at read time, never stored on the brand record. The primary `aesthetic_category` slug is what is stored.

An important property of super-family E (Principles & Attitudes): these six categories are cross-cutting design philosophies, not movement-specific styles. A brand can hold a primary aesthetic category from any other super-family AND one or more principle categories simultaneously. The `design_principles[]` array on the style profile accommodates this dual classification.

---

## Coverage Summary

| Super-family | Letter | Categories | Dictionary Styles Covered |
|---|---|---|---|
| Natural / Organic | A | 9 | 13 |
| Urban / Cultural | B | 7 | 9 |
| Digital / Screen | C | 10 | 14 |
| Historical / Art Movement | D | 10 | 22 |
| Principles & Attitudes | E | 6 | 9 |
| **Total** | — | **42** | **83** |

---

## Super-family A — Natural / Organic

Categories in this family share warmth, natural materials, organic textures, and human-scaled environments. They are the primary aesthetic super-family for Caribbean market brands at MVP launch.

---

### `organic_caribbean`
**Display name:** Organic Caribbean  
**Visual signature:** Golden-hour natural light · earthy + tropical palette · lo-fi authentic production · shallow documentary framing · handcrafted materials  
**Prompt seed:** `warm golden light, tropical setting, organic textures, authentic documentary feel`  
**Dictionary styles covered:** Organic Caribbean *(primary)*  
**Pairings:** `tropical_island`, `handcraft_artisan`, `bohemian_eclectic`

---

### `cottagecore_pastoral`
**Display name:** Cottagecore / Pastoral  
**Visual signature:** Soft florals · muted sage + cream + dusty rose · golden diffuse light · handmade craft · rural idyll nostalgia  
**Prompt seed:** `pastoral warmth, soft natural light, wildflowers, handmade textures, muted earthy tones`  
**Dictionary styles covered:** Cottagecore  
**Pairings:** `handcraft_artisan`, `bohemian_eclectic`, `retro_analogue`

---

### `scandinavian_minimal`
**Display name:** Scandinavian Minimal  
**Visual signature:** Light wood · neutral white + warm grey · generous negative space · hygge warmth · functional simplicity  
**Prompt seed:** `clean nordic light, light wood surfaces, minimal composition, warm neutral palette`  
**Dictionary styles covered:** Scandinavian  
**Pairings:** `minimalism_philosophy`, `wabi_sabi`, `timeless_classic`

---

### `biophilic_luxe`
**Display name:** Biophilic Luxe  
**Visual signature:** Living greens integrated with architecture · stone + water + moss · premium natural materials · editorial calm  
**Prompt seed:** `lush botanical environment, natural materials, architectural integration, serene luxury`  
**Dictionary styles covered:** Biophilic Design  
**Pairings:** `luxury_premium`, `wabi_sabi`, `solarpunk_utopian`

---

### `wabi_sabi`
**Display name:** Wabi-Sabi / Japanese Minimal  
**Visual signature:** Imperfect surfaces · monochromatic muted earth · deliberate negative space · asymmetric composition · hand-crafted imperfection  
**Prompt seed:** `imperfect beauty, muted earth tones, empty space, handmade texture, asymmetric framing`  
**Dictionary styles covered:** Japanese Minimalism (Wabi-Sabi), Zen / Contemplative  
**Pairings:** `scandinavian_minimal`, `minimalism_philosophy`, `handcraft_artisan`

---

### `tropical_island`
**Display name:** Tropical / Island  
**Visual signature:** Turquoise + coral + palm green · high-saturation sunlight · botanical prints · rattan + woven textures · escapist mood  
**Prompt seed:** `vivid tropical light, lush botanical setting, turquoise and coral palette, relaxed island aesthetic`  
**Dictionary styles covered:** Tropical / Island  
**Pairings:** `organic_caribbean`, `expressive_vibrant`, `bohemian_eclectic`

---

### `rustic_industrial`
**Display name:** Rustic Industrial  
**Visual signature:** Exposed brick + concrete + metal · raw unfinished surfaces · warm neutral + charcoal · utilitarian framing · authentic wear  
**Prompt seed:** `raw industrial materials, warm directional light, utilitarian composition, authentic patina`  
**Dictionary styles covered:** Rustic, Industrial, Textured *(partial)*  
**Pairings:** `handcraft_artisan`, `timeless_classic`, `brutalist_raw`

---

### `bohemian_eclectic`
**Display name:** Bohemian / Eclectic  
**Visual signature:** Layered global textiles · warm jewel tones + earthy base · free-spirited mix of patterns · curated visual abundance · no rigid grid  
**Prompt seed:** `layered eclectic warmth, global textile patterns, jewel and earthy tones, free-spirited composition`  
**Dictionary styles covered:** Bohemian (Boho), Eclectic, Maximalist *(partial)*  
**Pairings:** `cottagecore_pastoral`, `tropical_island`, `maximalism_philosophy`

---

### `handcraft_artisan`
**Display name:** Handcraft / Artisan  
**Visual signature:** Visible human touch · sketchy irregular lines · organic imperfect detail · warmth of making · tactile surface quality  
**Prompt seed:** `handmade textures, artisanal imperfection, visible craft process, warm organic detail`  
**Dictionary styles covered:** Handcrafted / Hand-drawn, Textured *(partial)*  
**Pairings:** `cottagecore_pastoral`, `rustic_industrial`, `wabi_sabi`

---

## Super-family B — Urban / Cultural

Categories in this family carry cultural identity, community narrative, subcultural energy, or urban environment as their primary visual driver.

---

### `street_editorial`
**Display name:** Street / Editorial  
**Visual signature:** Bold graphic framing · high-contrast palette · candid documentary energy · typographic presence · urban environment  
**Prompt seed:** `bold graphic composition, urban setting, high contrast, editorial framing, street energy`  
**Dictionary styles covered:** Street Art / Graffiti, Bold *(partial)*  
**Pairings:** `subculture_punk`, `pop_art_bold`, `flat_bold_editorial`

---

### `afrofuturist`
**Display name:** Afrofuturist  
**Visual signature:** Jewel tones + metallics + kente-inspired pattern · cultural heritage fused with sci-fi · bold geometry · empowerment narrative  
**Prompt seed:** `rich jewel tones, bold cultural pattern, metallic accents, futuristic heritage aesthetic`  
**Dictionary styles covered:** Afrofuturism  
**Pairings:** `cyberpunk_neon`, `solarpunk_utopian`, `expressive_vibrant`

---

### `caribbean_heritage`
**Display name:** Caribbean Heritage  
**Visual signature:** Sun-bleached warmth · earthy craft materials · community storytelling · proud local identity · natural environment  
**Prompt seed:** `sun-bleached warmth, local craft materials, community feel, proudly Caribbean`  
**Dictionary styles covered:** *(Regional application of organic_caribbean with community-first framing)*  
**Pairings:** `organic_caribbean`, `handcraft_artisan`, `tropical_island`

---

### `kawaii_pastel`
**Display name:** Kawaii / Pastel  
**Visual signature:** Pink + lavender + mint palette · rounded forms · large expressive eyes · innocent playful energy · high-key lighting  
**Prompt seed:** `soft pastel palette, rounded cute forms, playful innocent energy, high-key soft light`  
**Dictionary styles covered:** Kawaii, Playful *(partial)*  
**Pairings:** `y2k_chrome`, `memphis_maximalist`, `expressive_vibrant`

---

### `dark_academia`
**Display name:** Dark Academia  
**Visual signature:** Oxblood + dark brown + forest green · candlelight + window light · old books + classical architecture · melancholy intellectual  
**Prompt seed:** `moody scholarly atmosphere, dark rich tones, candlelight, classical textures, intellectual gravitas`  
**Dictionary styles covered:** Dark Academia  
**Pairings:** `gothic_ornate`, `period_revivalism`, `surreal_psychedelic`

---

### `solarpunk_utopian`
**Display name:** Solarpunk / Utopian  
**Visual signature:** Lush green + solar gold + sky blue · living architecture · community + sustainability narrative · optimistic futurism  
**Prompt seed:** `lush green architecture, solar warm light, utopian community aesthetic, sustainable materials`  
**Dictionary styles covered:** Solarpunk  
**Pairings:** `biophilic_luxe`, `afrofuturist`, `internet_aesthetics`

---

### `subculture_punk`
**Display name:** Subculture / Punk  
**Visual signature:** DIY zine aesthetic · aggressive black + red + acid yellow · distressed textures · hand-lettered type · anti-establishment energy  
**Prompt seed:** `DIY zine aesthetic, distressed raw texture, aggressive palette, hand-lettered type, subcultural energy`  
**Dictionary styles covered:** Punk, Grunge, Normcore *(anti-fashion end)*, Kitsch *(camp end)*  
**Pairings:** `brutalist_raw`, `street_editorial`, `retro_analogue`

---

## Super-family C — Digital / Screen

Categories in this family originate from screen-based contexts — UI/UX paradigms, internet culture, digital art movements, and platform-native aesthetics.

---

### `neobrutalist_ui`
**Display name:** Neobrutalist UI  
**Visual signature:** Thick black outlines · hard 45° drop shadows · high-contrast + rainbow palette · grotesque uppercase type · raw unfinished feel · no gradients  
**Prompt seed:** `thick black outlines, bold raw aesthetic, hard drop shadows, high contrast colors, brutalist composition`  
**Dictionary styles covered:** Neobrutalism  
**Pairings:** `brutalist_raw`, `flat_bold_editorial`, `subculture_punk`

---

### `vaporwave_lofi`
**Display name:** Vaporwave / Lo-Fi  
**Visual signature:** Pastel purple + pink + teal neon · VHS grain + scanlines · retro-digital nostalgia · dreamy hypnagogic mood  
**Prompt seed:** `vaporwave palette, VHS grain, retro digital atmosphere, dreamy nostalgic glow`  
**Dictionary styles covered:** Vaporwave, Lo-Fi / Lofi, Webcore / Web 1.0 *(partial)*  
**Pairings:** `y2k_chrome`, `retro_analogue`, `internet_aesthetics`

---

### `y2k_chrome`
**Display name:** Y2K / Chrome  
**Visual signature:** Metallic chrome + holographic surfaces · baby blue + silver + hot pink · bubbly 3D forms · early-2000s tech nostalgia  
**Prompt seed:** `chrome metallic surfaces, holographic shimmer, Y2K color palette, bubbly digital aesthetic`  
**Dictionary styles covered:** Y2K / Cybercore  
**Pairings:** `vaporwave_lofi`, `kawaii_pastel`, `internet_aesthetics`

---

### `glassmorphism_ui`
**Display name:** Glassmorphism UI  
**Visual signature:** Frosted glass blur + transparency · layered translucent surfaces · cool ambient light · airy minimal feel  
**Prompt seed:** `frosted glass surfaces, layered transparency, cool ambient light, airy digital aesthetic`  
**Dictionary styles covered:** Glassmorphism, Sleek *(partial)*, Polished *(partial)*  
**Pairings:** `neomorphism_tactile`, `luxury_premium`, `minimalism_philosophy`

---

### `cyberpunk_neon`
**Display name:** Cyberpunk / Neon  
**Visual signature:** Magenta + cyan + electric blue on near-black · glitch effects · urban dystopian · high-tech low-life grit  
**Prompt seed:** `neon on dark, glitch distortion, urban dystopian atmosphere, high-tech grit`  
**Dictionary styles covered:** Cyberpunk, Futuristic *(partial)*  
**Pairings:** `afrofuturist`, `vaporwave_lofi`, `geometric_systematic`

---

### `flat_bold_editorial`
**Display name:** Flat Bold / Editorial  
**Visual signature:** 2D solid colors · no shadow or texture · strong grid · large type as hero · Swiss design influence  
**Prompt seed:** `flat solid colors, no depth effects, bold editorial grid, large typography, clean graphic system`  
**Dictionary styles covered:** Flat Design, Typographic / Editorial, Swiss / International Style *(partial)*  
**Pairings:** `bauhaus_functional`, `geometric_systematic`, `minimalism_philosophy`

---

### `neomorphism_tactile`
**Display name:** Neomorphism / Tactile UI  
**Visual signature:** Soft extruded shapes · pressed-in or popped-out surfaces · subtle light + dark shadows · monochromatic low-contrast · tactile material feel  
**Prompt seed:** `soft extruded surfaces, subtle tactile shadows, monochromatic low contrast, pressed material feel`  
**Dictionary styles covered:** Neomorphism (Soft UI), Skeuomorphism *(partial)*  
**Pairings:** `glassmorphism_ui`, `minimalism_philosophy`, `ui_system_paradigms`

---

### `ui_system_paradigms`
**Display name:** UI System Paradigms  
**Visual signature:** Platform-driven design language · layered surfaces + elevation · bold system colors + white space · responsive motion  
**Prompt seed:** `systematic UI composition, layered surface elevation, platform design language, deliberate whitespace`  
**Dictionary styles covered:** Material Design, Skeuomorphism, Dark Mode  
**Pairings:** `glassmorphism_ui`, `neomorphism_tactile`, `flat_bold_editorial`

---

### `brutalist_raw`
**Display name:** Brutalist / Raw  
**Visual signature:** Exposed raw surfaces · monolithic imposing forms · concrete + stone textures · functional over decorative · heavy visual weight  
**Prompt seed:** `raw concrete surfaces, monolithic form, utilitarian aesthetic, heavy unfinished material`  
**Dictionary styles covered:** Brutalism, Deconstructivism *(partial)*  
**Pairings:** `neobrutalist_ui`, `rustic_industrial`, `geometric_systematic`

---

### `internet_aesthetics`
**Display name:** Internet Aesthetics / Microtrends  
**Visual signature:** Hyper-specific niche visual codes · rapidly evolving · community-signaling imagery · niche palette + motif language  
**Prompt seed:** `niche internet aesthetic, community-coded visual language, microtrend motifs`  
**Dictionary styles covered:** Campcore, Gorpcore, Regencycore, Webcore / Web 1.0, Witchcore, Moonpunk  
**Pairings:** `vaporwave_lofi`, `cottagecore_pastoral`, `subculture_punk`

---

## Super-family D — Historical / Art Movement

Categories in this family are rooted in specific historical art movements or periods. They provide cultural and intellectual depth to brand aesthetics.

---

### `art_deco_luxe`
**Display name:** Art Deco Luxe  
**Visual signature:** Chevron + sunburst geometry · gold + black + cream · mirrored metallic surfaces · 1920s glamour symmetry  
**Prompt seed:** `art deco geometry, gold and black palette, mirrored symmetry, 1920s glamour`  
**Dictionary styles covered:** Art Deco, Elegant *(partial)*  
**Pairings:** `luxury_premium`, `timeless_classic`, `geometric_systematic`

---

### `bauhaus_functional`
**Display name:** Bauhaus / Functional  
**Visual signature:** Primary color + black + white · grid composition · sans-serif type as structure · form-follows-function  
**Prompt seed:** `bauhaus primary palette, grid composition, functional sans-serif type, geometric form`  
**Dictionary styles covered:** Bauhaus, Modern *(partial)*, Constructivism *(partial)*  
**Pairings:** `flat_bold_editorial`, `geometric_systematic`, `minimalism_philosophy`

---

### `art_nouveau_organic`
**Display name:** Art Nouveau / Organic  
**Visual signature:** Sinuous whiplash curves · botanical motifs · jewel tones + gold · handcrafted ornate detail  
**Prompt seed:** `flowing organic lines, botanical motifs, jewel tones, ornate handcrafted detail`  
**Dictionary styles covered:** Art Nouveau, Ornate *(partial)*  
**Pairings:** `bohemian_eclectic`, `period_revivalism`, `handcraft_artisan`

---

### `pop_art_bold`
**Display name:** Pop Art / Bold  
**Visual signature:** Flat primary colors · Ben-Day dots · mass media imagery · ironic or declarative tone · high-contrast  
**Prompt seed:** `pop art flat colors, ben-day dots, bold graphic statement, commercial mass aesthetic`  
**Dictionary styles covered:** Pop Art, Vibrant *(partial)*, Kitsch *(camp end)*  
**Pairings:** `memphis_maximalist`, `street_editorial`, `expressive_vibrant`

---

### `memphis_maximalist`
**Display name:** Memphis / Maximalist  
**Visual signature:** Clashing bold colors · geometric pattern with no logic · polka dots + zigzags + squiggles · anti-taste postmodern energy  
**Prompt seed:** `bold clashing patterns, memphis geometry, maximalist color, anti-minimal composition`  
**Dictionary styles covered:** Memphis Design, Postmodern *(partial)*  
**Pairings:** `maximalism_philosophy`, `pop_art_bold`, `kawaii_pastel`

---

### `retro_analogue`
**Display name:** Retro / Analogue  
**Visual signature:** Muted period-specific palette · grain + paper texture · aged patina · old-school display type · nostalgic warmth  
**Prompt seed:** `muted retro palette, grain and paper texture, analogue warmth, nostalgic period detail`  
**Dictionary styles covered:** Retro / Vintage  
**Pairings:** `subculture_punk`, `vaporwave_lofi`, `period_revivalism`

---

### `fine_art_movements`
**Display name:** Fine Art Movements  
**Visual signature:** Varies by era — gestural brushwork (Impressionism) · distorted emotional color (Expressionism) · symbolic dreamlike imagery (Symbolism) · academic precision (Realism)  
**Prompt seed:** `fine art painterly quality, [ERA]-style composition and color, art historical reference`  
**Dictionary styles covered:** Abstract, Academic Realism, Impressionism, Expressionism, Romanticism, Symbolism  
**Sub-tags** (`style_variant` field): `impressionist`, `expressionist`, `romantic_sublime`, `academic_realist`, `abstract_painterly`  
**Pairings:** `surreal_psychedelic`, `period_revivalism`, `avant_garde`

---

### `period_revivalism`
**Display name:** Period Revivalism  
**Visual signature:** Faithful historical period references · ornate or formal period detail · structured period-specific palettes · neoclassical symmetry or Victorian abundance  
**Prompt seed:** `period-faithful aesthetic, historical ornament, [ERA] visual language, formal revival composition`  
**Dictionary styles covered:** Victorian, Neoclassical, Romanticism *(revival aspect)*, Regencycore *(internet revival)*, Classic / Traditional  
**Sub-tags:** `neoclassical`, `victorian`, `regency`, `baroque`  
**Pairings:** `art_deco_luxe`, `dark_academia`, `timeless_classic`

---

### `avant_garde`
**Display name:** Avant-Garde / Experimental  
**Visual signature:** Rule-breaking composition · unexpected juxtapositions · conceptual over decorative · provocation as intent · no fixed visual language  
**Prompt seed:** `experimental rule-breaking composition, conceptual visual statement, avant-garde provocation`  
**Dictionary styles covered:** Dadaism, Constructivism, Futurism (historical), Experimental, Deconstructivism *(partial)*  
**Pairings:** `surreal_psychedelic`, `fine_art_movements`, `brutalist_raw`

---

### `surreal_psychedelic`
**Display name:** Surreal / Psychedelic  
**Visual signature:** Dreamlike impossible scenes · intense swirling saturated color · warped organic forms · hallucinatory altered reality · symbolic unexpected juxtaposition  
**Prompt seed:** `dreamlike surreal composition, impossible juxtaposition, intense saturated color, altered reality aesthetic`  
**Dictionary styles covered:** Surreal, Psychedelic, Symbolism *(mystical end)*  
**Pairings:** `fine_art_movements`, `avant_garde`, `vaporwave_lofi`

---

### `gothic_ornate`
**Display name:** Gothic / Ornate  
**Visual signature:** Pointed arches + tracery + gargoyles · deep black + crimson + purple · dark dramatic sublime atmosphere · rich elaborate ornamentation  
**Prompt seed:** `gothic dramatic atmosphere, ornate dark detail, deep jewel tones, sublime and mysterious`  
**Dictionary styles covered:** Gothic, Ornate *(dark end)*, Witchcore *(adjacent)*, Steampunk *(dark end)*  
**Pairings:** `dark_academia`, `period_revivalism`, `surreal_psychedelic`

---

## Super-family E — Principles & Attitudes

These six categories are cross-cutting design philosophies. They are not cultural or historical movements — they describe how a brand approaches composition and feeling regardless of its specific style movement. A brand assigned `scandinavian_minimal` as its primary category can simultaneously hold `minimalism_philosophy` in its `design_principles[]` array. Both are stored: `aesthetic_category` for primary cluster, `design_principles[]` for these principles.

---

### `minimalism_philosophy`
**Display name:** Minimalist Philosophy  
**Visual signature:** Less is more · abundant negative space · very limited palette · simple geometry · no ornament  
**Prompt seed:** `pure minimalist composition, abundant negative space, restrained palette, no decoration`  
**Dictionary styles covered:** Minimalist, Clean, Muji / Functional Minimalism, Zen / Contemplative *(partial)*, Wabi-Sabi *(partial)*  
**Pairings:** `scandinavian_minimal`, `wabi_sabi`, `glassmorphism_ui`

---

### `maximalism_philosophy`
**Display name:** Maximalist Philosophy  
**Visual signature:** More is more · rich layered patterns + textures + colors · dense composition · bold expressive abundance  
**Prompt seed:** `maximalist layered composition, rich pattern and color, bold expressive abundance`  
**Dictionary styles covered:** Maximalist, Eclectic *(visual end)*, Ornate *(partial)*  
**Pairings:** `bohemian_eclectic`, `memphis_maximalist`, `gothic_ornate`

---

### `luxury_premium`
**Display name:** Luxury / Premium  
**Visual signature:** Restrained exclusive palette — ivory, cream, charcoal, gold · exquisite typography · generous whitespace · premium material references · whisper not shout  
**Prompt seed:** `luxury restraint, premium neutral palette, exquisite typography, refined exclusive aesthetic`  
**Dictionary styles covered:** Luxury / High-end, Elegant *(premium end)*, Polished, Sleek *(premium end)*  
**Pairings:** `art_deco_luxe`, `glassmorphism_ui`, `timeless_classic`

---

### `timeless_classic`
**Display name:** Timeless / Classic  
**Visual signature:** Balanced proportions · symmetry · refined craftsmanship · neutral enduring palette · never feels dated  
**Prompt seed:** `timeless balanced composition, classic proportions, neutral enduring palette, refined craftsmanship`  
**Dictionary styles covered:** Classic / Traditional, Timeless, Contemporary *(evergreen end)*  
**Pairings:** `period_revivalism`, `luxury_premium`, `scandinavian_minimal`

---

### `geometric_systematic`
**Display name:** Geometric / Systematic  
**Visual signature:** Mathematical precision · strong shape language — squares, circles, triangles · grid-based structure · abstract or minimalist application  
**Prompt seed:** `geometric precision, strong shape language, grid composition, mathematical structure`  
**Dictionary styles covered:** Geometric, Modern *(structural end)*, Swiss / International Style *(partial)*  
**Pairings:** `bauhaus_functional`, `flat_bold_editorial`, `brutalist_raw`

---

### `expressive_vibrant`
**Display name:** Expressive / Vibrant  
**Visual signature:** Bright saturated colors · high energy + contrast · bold lively compositions · eye-catching dynamic · color as the primary carrier of emotion  
**Prompt seed:** `vibrant saturated palette, high energy composition, bold color expression, dynamic visual energy`  
**Dictionary styles covered:** Vibrant, Bold *(color end)*, Playful *(color + energy end)*  
**Pairings:** `pop_art_bold`, `kawaii_pastel`, `afrofuturist`

---

## Complete Reference Table — All 42 Categories

| Slug | Super-family | Display Name | Dictionary Styles Covered |
|---|---|---|---|
| `organic_caribbean` | A — Natural | Organic Caribbean | Organic Caribbean |
| `cottagecore_pastoral` | A — Natural | Cottagecore / Pastoral | Cottagecore |
| `scandinavian_minimal` | A — Natural | Scandinavian Minimal | Scandinavian |
| `biophilic_luxe` | A — Natural | Biophilic Luxe | Biophilic Design |
| `wabi_sabi` | A — Natural | Wabi-Sabi / Japanese Minimal | Japanese Minimalism, Zen |
| `tropical_island` | A — Natural | Tropical / Island | Tropical / Island |
| `rustic_industrial` | A — Natural | Rustic Industrial | Rustic, Industrial, Textured |
| `bohemian_eclectic` | A — Natural | Bohemian / Eclectic | Bohemian, Eclectic |
| `handcraft_artisan` | A — Natural | Handcraft / Artisan | Handcrafted, Textured |
| `street_editorial` | B — Urban | Street / Editorial | Street Art / Graffiti, Bold |
| `afrofuturist` | B — Urban | Afrofuturist | Afrofuturism |
| `caribbean_heritage` | B — Urban | Caribbean Heritage | Caribbean Heritage |
| `kawaii_pastel` | B — Urban | Kawaii / Pastel | Kawaii, Playful |
| `dark_academia` | B — Urban | Dark Academia | Dark Academia |
| `solarpunk_utopian` | B — Urban | Solarpunk / Utopian | Solarpunk |
| `subculture_punk` | B — Urban | Subculture / Punk | Punk, Grunge, Normcore, Kitsch |
| `neobrutalist_ui` | C — Digital | Neobrutalist UI | Neobrutalism |
| `vaporwave_lofi` | C — Digital | Vaporwave / Lo-Fi | Vaporwave, Lo-Fi, Webcore |
| `y2k_chrome` | C — Digital | Y2K / Chrome | Y2K / Cybercore |
| `glassmorphism_ui` | C — Digital | Glassmorphism UI | Glassmorphism, Sleek, Polished |
| `cyberpunk_neon` | C — Digital | Cyberpunk / Neon | Cyberpunk, Futuristic |
| `flat_bold_editorial` | C — Digital | Flat Bold / Editorial | Flat Design, Typographic, Swiss |
| `neomorphism_tactile` | C — Digital | Neomorphism / Tactile UI | Neomorphism, Skeuomorphism |
| `ui_system_paradigms` | C — Digital | UI System Paradigms | Material Design, Dark Mode |
| `brutalist_raw` | C — Digital | Brutalist / Raw | Brutalism, Deconstructivism |
| `internet_aesthetics` | C — Digital | Internet Aesthetics | Campcore, Gorpcore, Regencycore, Webcore, Witchcore, Moonpunk |
| `art_deco_luxe` | D — Historical | Art Deco Luxe | Art Deco |
| `bauhaus_functional` | D — Historical | Bauhaus / Functional | Bauhaus, Modern, Constructivism |
| `art_nouveau_organic` | D — Historical | Art Nouveau / Organic | Art Nouveau, Ornate |
| `pop_art_bold` | D — Historical | Pop Art / Bold | Pop Art, Vibrant |
| `memphis_maximalist` | D — Historical | Memphis / Maximalist | Memphis Design, Postmodern |
| `retro_analogue` | D — Historical | Retro / Analogue | Retro / Vintage |
| `fine_art_movements` | D — Historical | Fine Art Movements | Abstract, Academic Realism, Impressionism, Expressionism, Romanticism, Symbolism |
| `period_revivalism` | D — Historical | Period Revivalism | Victorian, Neoclassical, Classic / Traditional, Regencycore |
| `avant_garde` | D — Historical | Avant-Garde / Experimental | Dadaism, Constructivism, Futurism, Experimental, Deconstructivism |
| `surreal_psychedelic` | D — Historical | Surreal / Psychedelic | Surreal, Psychedelic, Symbolism |
| `gothic_ornate` | D — Historical | Gothic / Ornate | Gothic, Ornate, Witchcore, Steampunk |
| `minimalism_philosophy` | E — Principles | Minimalist Philosophy | Minimalist, Clean, Muji |
| `maximalism_philosophy` | E — Principles | Maximalist Philosophy | Maximalist, Eclectic |
| `luxury_premium` | E — Principles | Luxury / Premium | Luxury / High-end, Elegant, Polished |
| `timeless_classic` | E — Principles | Timeless / Classic | Classic / Traditional, Contemporary |
| `geometric_systematic` | E — Principles | Geometric / Systematic | Geometric, Modern, Swiss |
| `expressive_vibrant` | E — Principles | Expressive / Vibrant | Vibrant, Bold, Playful |

---

## SQL Schema for `aesthetic_category`

The `aesthetic_category` column on `brand_books` stores a single slug — the primary category assignment. Super-families are derived at read time using the mapping below and are never stored.

```sql
-- aesthetic_category is a CHECK constraint on brand_books
-- See BRAND_BOOK_SCHEMA.md for the full brand_books table definition.

-- Valid values for aesthetic_category:
ALTER TABLE brand_books
  ADD CONSTRAINT brand_books_aesthetic_category_check
  CHECK (aesthetic_category IN (
    'organic_caribbean','cottagecore_pastoral','scandinavian_minimal',
    'biophilic_luxe','wabi_sabi','tropical_island','rustic_industrial',
    'bohemian_eclectic','handcraft_artisan',
    'street_editorial','afrofuturist','caribbean_heritage',
    'kawaii_pastel','dark_academia','solarpunk_utopian','subculture_punk',
    'neobrutalist_ui','vaporwave_lofi','y2k_chrome','glassmorphism_ui',
    'cyberpunk_neon','flat_bold_editorial','neomorphism_tactile',
    'ui_system_paradigms','brutalist_raw','internet_aesthetics',
    'art_deco_luxe','bauhaus_functional','art_nouveau_organic',
    'pop_art_bold','memphis_maximalist','retro_analogue',
    'fine_art_movements','period_revivalism','avant_garde',
    'surreal_psychedelic','gothic_ornate',
    'minimalism_philosophy','maximalism_philosophy','luxury_premium',
    'timeless_classic','geometric_systematic','expressive_vibrant'
  ));

-- style_profiles table also carries design_principles[] for super-family E cross-classification
-- and style_variant for fine_art_movements / period_revivalism sub-tags
```

---

## Super-family Mapping (TypeScript — read time derivation)

```typescript
// Super-families are derived at query time, never stored.
// Used to scope ANN similarity searches in style_profiles.

export const STYLE_SUPERFAMILY_MAP: Record<string, string[]> = {
  natural: [
    'organic_caribbean','cottagecore_pastoral','scandinavian_minimal',
    'biophilic_luxe','wabi_sabi','tropical_island','rustic_industrial',
    'bohemian_eclectic','handcraft_artisan',
  ],
  urban: [
    'street_editorial','afrofuturist','caribbean_heritage',
    'kawaii_pastel','dark_academia','solarpunk_utopian','subculture_punk',
  ],
  digital: [
    'neobrutalist_ui','vaporwave_lofi','y2k_chrome','glassmorphism_ui',
    'cyberpunk_neon','flat_bold_editorial','neomorphism_tactile',
    'ui_system_paradigms','brutalist_raw','internet_aesthetics',
  ],
  historical: [
    'art_deco_luxe','bauhaus_functional','art_nouveau_organic','pop_art_bold',
    'memphis_maximalist','retro_analogue','fine_art_movements',
    'period_revivalism','avant_garde','surreal_psychedelic','gothic_ornate',
  ],
  principles: [
    'minimalism_philosophy','maximalism_philosophy','luxury_premium',
    'timeless_classic','geometric_systematic','expressive_vibrant',
  ],
}

// Find brands sharing a design principle (cross-cutting E super-family query)
async function findByPrinciple(
  principle: string,
  queryEmbedding: number[],
  limit: number = 5,
) {
  return db.execute(sql`
    SELECT sp.*, c.name as company_name,
      1 - (sp.embedding <=> ${queryEmbedding}::vector) as similarity_score
    FROM style_profiles sp
    JOIN companies c ON c.id = sp.company_id
    WHERE ${principle} = ANY(sp.design_principles)
    ORDER BY sp.embedding <=> ${queryEmbedding}::vector
    LIMIT ${limit}
  `)
}
```

---

## Style Profile JSON Schema

Each entry in the Style Index, when stored as a style profile in the Admin system, carries this metadata structure:

```json
{
  "meta": {
    "aesthetic_category": "organic_caribbean",
    "aesthetic_superfamily": "natural",
    "style_name": "Sun-bleached local warmth",
    "design_principles": ["expressive_vibrant"],
    "style_variant": null,
    "version": 1,
    "generated_at": "2026-06-03",
    "confidence": 0.87
  }
}
```

Field notes:
- `aesthetic_category` — primary cluster slug (required, constrained to the 42 valid slugs above)
- `aesthetic_superfamily` — derived at read time, not stored on brand record; used to scope ANN queries
- `design_principles[]` — optional array of cross-cutting principle slugs from super-family E
- `style_variant` — optional sub-tag for `fine_art_movements` (e.g., `impressionist`) and `period_revivalism` (e.g., `victorian`)

---

## Admin Dashboard — Style Index Manager

The Style Index is managed through the Admin Dashboard Style Index Manager (see `ADMIN_DASHBOARD.md`). The standard interface pattern applies: Collection View → Item Detail View → Edit Mode.

Administrative operations supported:
- Browse all 42 categories by super-family
- View full specification for any category
- Edit prompt seeds and visual signatures as the system's aesthetic intelligence evolves
- Add new categories as new aesthetic movements emerge
- Archive categories that are no longer commercially relevant to RENDR's client base

The Style Index is a living system. As RENDR's client base expands beyond the Caribbean market, new categories from any super-family can be added without disrupting existing brand records.

---

## What This Document Does Not Define

- The Creative Direction Framework that maps 8 compositional dimensions to each aesthetic category — see `CREATIVE_DIRECTION_FRAMEWORK.md` [SUGGESTED — pending DEC-031 confirmation]
- The Taste Filter Stack that assembles positive and negative constraints into prompts using Style Index entries — see `TASTE_FILTER_STACK.md`
- The Anti-Pattern Library that provides the negative constraint layer working alongside the Style Index — see `ANTI_PATTERN_LIBRARY.md`
- How aesthetic category assignment is performed during the Visual Refinement Workflow (Base pathway) — see `MEDIA_KIT.md`
- How aesthetic categories interact with the Render Engine's prompt assembly — see `RENDER_ENGINE.md`

---

## Source Citations

Primary: `style-index-taxonomy-v2.md` — all 42 categories, 8 super-families, visual signatures, prompt seeds, pairings, coverage table, SQL and TypeScript schema  
Secondary: `design-style-dictionary.md` — 83-entry glossary; source of truth for which dictionary styles each category covers  
Schema context: `BRAND_BOOK_SCHEMA.md` — `aesthetic_category` column on `brand_books`, `aesthetic_superfamily` derivation  
Decision context: `ADMIN_DASHBOARD.md` — Style Index Manager interface specification  
