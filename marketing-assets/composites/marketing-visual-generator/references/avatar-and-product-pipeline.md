# Avatar & Product Pipeline for Ad Generation

**Skill Reference:** `rendr-marketing-studio-ads`  
**Purpose:** Managing avatars, product references, and asset bindings for high-converting marketing generation.

---

## 1. Avatar Presenter Presets

When generating UGC or presenter ads, select an avatar persona aligned with the brand's target buyer archetype:

| Avatar Archetype | Target Persona | Best Brand Verticals |
|---|---|---|
| **Aesthetic Minimalist** | Female 24–32, fresh skin, casual linen, warm natural light. | Clean beauty, wellness, organic home goods. |
| **Tech Founder / Operator** | Male/Female 28–42, smart casual, modern workspace, confident direct gaze. | SaaS, B2B tools, productivity apps. |
| **Active Lifestyle Athlete** | Male/Female 22–35, athletic build, outdoor/gym environment, high kinetic energy. | Fitness, functional beverages, outdoor apparel. |
| **Luxury Connoisseur** | Male/Female 35–50, tailored styling, architectural luxury setting, refined cadence. | Premium hospitality, luxury watches, fine spirits. |

---

## 2. Product Asset Import & Binding

1. **Import via URL:** When given a Shopify or Amazon PDP URL, the system pulls high-resolution product photos and dimension metadata.
2. **Handle Assignment:** The imported product is assigned an immutable identifier (e.g. `@lumina_serum`).
3. **Asset Binding in Generation:** Downstream generation tools bind `@lumina_serum` as the central hero object, ensuring packaging labels, color, and silhouette stay 100% consistent across all ad modes.
