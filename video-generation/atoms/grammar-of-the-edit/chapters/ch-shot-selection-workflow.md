# Shot Selection Workflow — Practical Take Evaluation & Logging

## 1. The Take Evaluation Rubric

Selecting the right take is the foundation of effective editing. Use this 4-tier scoring matrix when reviewing raw footage:

```
TAKE EVALUATION MATRIX:
─────────────────────────────────────────────────────────────────────────────
TIER 1: HERO TAKE (★ Star / Circle)
  • Performance is authentic, emotional, and well-timed.
  • Technical quality is clean (sharp focus, clear audio, good exposure).
  • Action matches surrounding setup.
  → Action: Use as primary choice in assembly.

TIER 2: USABLE BACKUP (O / Check)
  • Strong performance with minor technical flaw (e.g., slight focus soft moment).
  • OR perfect technical take with slightly reserved performance.
  → Action: Keep in selects bin as immediate replacement option.

TIER 3: REPAIRABLE / SPECIFIC MOMENT (WNG — Worth a Look)
  • First half of take is weak, but second half features an incredible reaction.
  • OR audio is clipped on camera mic but clean on lavalier track.
  → Action: Mark in/out points around the specific golden moment.

TIER 4: BAD TAKE (X — Reject)
  • Major focus pull failure, actor breaks character, heavy wind noise, line error.
  → Action: Exclude from timeline assembly.
─────────────────────────────────────────────────────────────────────────────
```

---

## 2. Setting Up an NLE Logging System

Before placing clips onto your main timeline, organize your NLE project with a standardized bin and color-tagging hierarchy:

### Bin Directory Structure:

```
01_FOOTAGE/
├── SCENE_01/
│   ├── A_CAM_WIDE/
│   ├── B_CAM_MEDIUM/
│   └── C_CAM_CLOSEUP/
├── 02_AUDIO/
│   ├── DIALOGUE_LAVS/
│   ├── BOOM_SYNC/
│   └── ROOM_TONE/
├── 03_SELECTS/
│   ├── SC01_HERO_ASSEMBLY/
│   └── SC01_BACKUP_TAKES/
└── 04_GRAPHICS_VFX/
```

### Color Tagging Standard:

| Color Tag | Clip Status | Notes |
| :--- | :--- | :--- |
| **Green** | Hero Takes | Selected for primary timeline insertion |
| **Yellow** | Alternate / Backup Takes | Usable if hero take runs into continuity issues |
| **Orange** | Inserts / Cutaways | B-roll, prop details, room cutaways |
| **Red** | Rejected Takes | Technical errors or bad performance |
| **Purple** | Audio Room Tone / Wild Tracks | Essential background sound tracks |

---

## 3. Step-by-Step Shot Selection Workflow

Follow this 5-step discipline for every scene in your project:

```
STEP 1: LOG & NAME
  → Rename clips to match script scene/take format: SC01_TK02_CU_JANE
  → Add camera roll and audio track metadata.

STEP 2: FULL PASS WATCH
  → Watch all takes of a scene sequentially without editing.
  → Add markers (⌘+M / Ctrl+M) at stand-out performance moments.

STEP 3: BUILD THE SELECTS TIMELINE (Kicker Sequence)
  → Create a sequence named "SC01_SELECTS".
  → Drop all Tier 1 and Tier 2 takes onto this scratch sequence.
  → Trim away slates and false starts.

STEP 4: SUB-CLIP THE BEST MOMENTS
  → Extract sub-clips for specific emotional beats (e.g., "Jane's gasp at 01:14").
  → Color-code sub-clips in your Selects bin.

STEP 5: TRANSFER TO MAIN ASSEMBLY
  → Move approved selects into the main narrative sequence.
```

---

## 4. Coverage Analysis Checklist

Before concluding your shot selection phase for a scene, verify you have all necessary coverage pieces:

- [ ] **Master Establishing Shot**: Wide view showing full spatial relationship of all subjects.
- [ ] **Mid-Range Framing**: Medium shots / 2-shots showing interaction and torso movement.
- [ ] **Singles / Close-Ups**: Individual close-ups for every speaking subject.
- [ ] **Eyeline Matches**: Left-to-right and right-to-left matching close-up pairs.
- [ ] **Cutaway / Insert Safety**: At least one neutral object or reaction shot to bridge unexpected cuts.
- [ ] **Matching Room Tone**: 30–60 seconds of clean room tone audio recorded for that specific room.
