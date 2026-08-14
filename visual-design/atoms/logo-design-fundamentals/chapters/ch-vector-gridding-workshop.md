# Vector Gridding & Construction — Geometry in Illustrator

## 1. The Vectorization Mindset

When you carry a sketch into Adobe Illustrator, your job changes fundamentally. You are no longer an idea generator — you are a geometric constructor. Every decision must be made using rules, not guesses.

> **From the book (Chapter 2 — Vectorizing & Gridding)**: *"Once I have selected 15 sketches that I am very happy with, I take them into Adobe Illustrator and begin the vectorization process. I build out geometric rules to keep the elements as simple as possible."*

> *"At this point I try many variations of the sketch. I will try different angles, different weights, different amounts of lines or design elements. With each move, I am trying to shave off just a bit of complexity to see how simple I can make the mark without losing the idea. How can I communicate the sketch in the fewest number of moves?"*

---

## 2. Setting Up the Geometric Grid

Before drawing a single anchor point, build your construction grid in Illustrator:

```
GRID SETUP (Illustrator):
─────────────────────────────────────────────────────────────
Artboard:       500px × 500px (working size — export sizes handled later)
Grid:           Edit → Preferences → Guides & Grid
  Gridline every:  10px
  Subdivisions:     5 (creates a 2px sub-grid)
Show Grid:      View → Show Grid (⌘ + ')
Snap to Grid:   View → Snap to Grid (⌘ + Shift + ')
Smart Guides:   Turned ON (shows center-point alignment guides)
─────────────────────────────────────────────────────────────
```

### Construction Circle Method:
Many of the world's most iconic logos are built from circles. Use Illustrator's Ellipse tool (L) held to `Shift` to draw perfect circles. Stack and intersect circles to define curved boundaries, then use the Pathfinder panel to boolean-combine them:

```
PATHFINDER OPERATIONS:
  Unite         → Merge shapes into one filled outline
  Minus Front   → Subtract top shape from bottom (punch holes)
  Intersect     → Keep only the overlapping region
  Exclude       → Keep everything EXCEPT the overlapping region
```

---

## 3. Bézier Anchor Point Rules

Clean vector logos rely on clean Bézier curves. Sloppy anchor placement creates marks that look handmade at small sizes and fall apart in embroidery or signage.

### Four Rules for Clean Anchors:

**Rule 1: Anchor points live at extrema** — Place anchor points only at the topmost, bottommost, leftmost, and rightmost point of any curve. This is where Illustrator's auto-handles work mathematically correctly.

```
✓ CORRECT:              ✗ WRONG:
   ●                       ●   ●
  /  \                    ╱       ╲
 ●    ●                  ╱         ╲
  \  /                   ╲         ╱
   ●                       ●   ●
(anchors at clock         (anchors mid-arc create
positions: 12, 3, 6, 9)   lumpy curves under scale)
```

**Rule 2: Handles are always horizontal or vertical** — Unless you have a deliberate reason for an angled handle, keep all Bézier handles perfectly horizontal or vertical. This ensures mathematically smooth arcs.

**Rule 3: Minimum anchor points** — Use the fewest number of anchor points that can produce the shape. Extra anchors = extra complexity = harder to scale and modify.

**Rule 4: Symmetric shapes use mirror/reflect** — Never draw both halves of a symmetric mark by hand. Draw one half, then Object → Transform → Reflect. Guaranteed symmetry.

---

## 4. Stroke Weight & Negative Space Balance

> **From the book**: *"I like to make sure everything works at small sizes, so I prefer to make my line weight thick. That said, if the lines are too thick, you have to account for your lack of negative space. The negative space in a brand mark is just as important as the positive space."*

### Line Weight Rule of Thumb:

| Intended Use | Minimum Line Stroke (at 500px artboard) |
| :--- | :--- |
| Digital only (web/app) | 12px stroke minimum |
| Print + digital | 16px stroke minimum |
| Embroidery / engraving | 20px stroke minimum |
| Environmental (signage) | 20–24px stroke, check at thumbnail size |

### Negative Space Test:
After drawing your mark, invert it (white mark on black background) and print it at 1 inch wide. If any gap between lines is smaller than the tip of your pinky fingernail, the gaps are too tight — the negative space will fill in at small sizes and in embroidery.

---

## 5. The Complexity Reduction Loop

Run this loop after every 30 minutes of vectorizing:

```
COMPLEXITY REDUCTION LOOP:
─────────────────────────────────────────────
1. Save current version to a new artboard.
2. Ask: "Can I remove one anchor point and 
         still communicate the same idea?"
   → If YES: remove it.
3. Ask: "Can I remove one line/shape element 
         and still communicate the same idea?"
   → If YES: remove it.
4. Test the result at 16px × 16px. 
   Is the mark still recognizable?
5. Test in white-on-black.
6. Repeat.
─────────────────────────────────────────────
```

> **From the book**: *"Remember that you have an unlimited amount of space in an illustrator document. As you design alternate variations of the idea, continue to save the versions that show promise. When you have all of the versions that you like finished, put them side by side to see which one works the best."*

---

## 6. Building the Brand Mark Exploration Deck (15 Options)

Once all 15 marks are vectorized, arrange them in a presentation artboard:

```
BRAND MARK PRESENTATION LAYOUT:
─────────────────────────────────────────────────────────────
Slide 1:   BRAND NOUN RECAP — list of the 15 approved nouns

Slides 2–31: Each mark shown as its own slide pair:
  Left side:   Mark in BLACK on WHITE background
  Right side:  Mark in WHITE on BLACK background
  Caption:     "Brand nouns referenced: [noun 1], [noun 2]"

Final Slide: ALL 15 options on one grid slide for comparison.
  → Your top 3 picks positioned at center, left, and right 
    of the grid (positions of maximum visual impact).
─────────────────────────────────────────────────────────────
```

> **Critical rule**: *"My goal for the brand mark presentation is to show all 15 brand mark options in black and white. At this stage I do not show any typography or color, just the symbols."*

This prevents the client from reacting to color instead of the mark's strength. You are testing pure geometric communication, not visual styling.
