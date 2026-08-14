# Lockups, Badges & Handoff Packages — Asset Delivery System

## 1. Creating the Cohesive Brand Lockup System

Once the client approves the final brand mark, you must build a complete system of logo variations (lockups) to accommodate every conceivable media placement.

> **From the book (Chapter 4 & Chapter 7)**: *"Take your top brand mark and develop it into a full brand system. This includes horizontal and vertical logos as well as badges. Use your approved brand mark to guide your choices both typographically and geometrically."*

### Primary Lockup Formats:

```
1. PRIMARY HORIZONTAL LOCKUP
┌─────────────────────────────────────────────────────────┐
│   [BRAND MARK]   COMPANY NAME                           │
│                  Tagline / Subtext Goes Here            │
└─────────────────────────────────────────────────────────┘
Best for: Website headers, letterhead, billboards, banners

2. SECONDARY VERTICAL (STACKED) LOCKUP
┌─────────────────────────────────────────────────────────┐
│                       [BRAND MARK]                      │
│                       COMPANY NAME                      │
│                  TAGLINE / SUBTEXT                      │
└─────────────────────────────────────────────────────────┘
Best for: Social media profiles, square packaging, signs, tees

3. STANDALONE ICON / AVATAR MARK
┌─────────────────────────────────────────────────────────┐
│                       [BRAND MARK]                      │
└─────────────────────────────────────────────────────────┘
Best for: Favicon (16px), app icon, social avatar, embroidery
```

---

## 2. Clear Space Math & Minimum Sizing Rules

Every logo system must define a mandatory **Clear Space Zone** — an exclusion area around the logo where no other text, images, or page borders may intrude.

```
CLEAR SPACE SPECIFICATION:
─────────────────────────────────────────────────────────────
Let X = Height of the Brand Mark (or height of capital 'N' in logotype)

            ┌─────────────────────────────────────────┐
            │                  [X]                    │
            │      ┌───────────────────────────┐      │
            │  [X] │ [MARK]  COMPANY NAME      │ [X]  │
            │      └───────────────────────────┘      │
            │                  [X]                    │
            └─────────────────────────────────────────┘
─────────────────────────────────────────────────────────────
```

### Minimum Size Thresholds:

| Media Type | Primary Lockup Min Size | Standalone Mark Min Size |
| :--- | :--- | :--- |
| **Digital (Web/App)** | `120px` width | `16px × 16px` (favicon) |
| **Print (Document/Card)** | `1.25 in` (31.7mm) width | `0.375 in` (9.5mm) width |
| **Embroidery / Apparel** | `2.0 in` (50.8mm) width | `0.5 in` (12.7mm) width |
| **Stamped Concrete / Metal** | `3.0 in` (76.2mm) width | `1.0 in` (25.4mm) width |

---

## 3. Badge Design & Containment

When designing badges or crests, the goal is to contain the brand mark, typography, and supporting details within a unified shape.

> **From the book (Chapter 4 — Badge Design Process)**: *"Monograms can be confusing in horizontal logos so I decided to use a shape container to clearly separate it from the other typography."*

```
BADGE CONSTRUCTION ANATOMY:
─────────────────────────────────────────────────────────────
  ┌───────────────────────────────────────────────────────┐
  │                 OUTER CONTAINMENT FRAME               │
  │     ┌───────────────────────────────────────────┐     │
  │     │   ARC TYPOGRAPHY (EST. YEAR / LOCATION)   │     │
  │     │               [BRAND MARK]                │     │
  │     │           PRIMARY LOGOTYPE                │     │
  │     │       SUPPORTING BANNER / RIBBON          │     │
  │     └───────────────────────────────────────────┘     │
  └───────────────────────────────────────────────────────┘
─────────────────────────────────────────────────────────────
```

### 3 Badge Construction Rules:
1. **Match Stroke Weights**: The stroke weight of the containment frame must match the stroke weight used in the internal brand mark.
2. **Text on Path Arc Math**: Arc text should follow a concentric circle centered exactly on the badge's geometric origin.
3. **Negative Space Padding**: Maintain uniform padding between the text, brand mark, and outer frame edge.

---

## 4. Final Handoff Package Structure

When delivering the final logo system to a client, organize files cleanly into a standardized directory structure:

```
CLIENT_HANDOFF_PACKAGE/
├── 01_PRIMARY_HORIZONTAL/
│   ├── VECTOR/
│   │   ├── Brand_Primary_CMYK.ai
│   │   ├── Brand_Primary_CMYK.eps
│   │   └── Brand_Primary_RGB.svg
│   └── RASTER/
│       ├── Brand_Primary_RGB_300dpi.png  (transparent bg)
│       ├── Brand_Primary_RGB_72dpi.png   (web use)
│       └── Brand_Primary_B&W_300dpi.png
├── 02_STACKED_VERTICAL/
│   ├── VECTOR/ ...
│   └── RASTER/ ...
├── 03_ICON_STANDALONE/
│   ├── VECTOR/ ...
│   ├── RASTER/ ...
│   └── FAVICON/
│       ├── favicon.ico
│       ├── favicon-32x32.png
│       └── apple-touch-icon.png
├── 04_BADGES_CRESTS/ ...
└── 05_BRAND_GUIDELINES/
    └── Brand_Style_Guide.pdf
```

---

## 5. The Brand Style Guide Checklist

Deliver a 5–10 page PDF Brand Style Guide covering:

- [ ] **1. Approved Logo Lockups**: Primary horizontal, vertical stacked, standalone icon, and badges.
- [ ] **2. Clear Space & Minimum Sizing**: Diagram showing `[X]` height margin and min pixel/inch specs.
- [ ] **3. Color Palette Specifications**: Exact codes for HEX, RGB, CMYK, and Pantone (PMS) matching.
- [ ] **4. Typography System**: Primary brand font, secondary body font, and fallback web font stack.
- [ ] **5. Unapproved Logo Uses (The "Don'ts")**:
  - Do NOT stretch or distort proportions.
  - Do NOT change logo colors outside approved palette.
  - Do NOT add drop shadows, outer glows, or gradients.
  - Do NOT place logo over busy, low-contrast photographic backgrounds.
  - Do NOT rotate or tilt the logo mark.
