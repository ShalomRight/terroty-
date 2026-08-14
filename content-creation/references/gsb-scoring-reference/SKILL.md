---
name: gsb-scoring-reference
version: 1.0.0
tier: reference
domain: content-creation
status: active
agent: [research-agent, content-strategist]
inputs: [none]
outputs: [GSB benchmarks]
requires_skills: []
requires_tools: []
requires_kbs: []
prompt_library: none
---

# GSB_ENGINE_SPEC.md
**Status:** CANONICAL  
**Version:** 1.0  
**Owner:** Shalom Sutherland  
**Last Updated:** June 2026  
**Decision Reference:** DEC-012 (Content Pillars Mapped to Authority Engine 11 Types), DEC-030 (Evaluation Criteria List)  
**Role:** Technical specification for the Gold-Silver-Bronze (GSB) Intelligence Engine — defining database schemas, relative performance classification logic, pattern extraction algorithms, Mastra workflows, and automated test scenarios.

---

## 1. Database Schema

The GSB Intelligence Engine writes analysis outputs to four primary tables. This schema links scraped Instagram posts to GSB runs, tracks relative engagement thresholds, stores pattern classification distributions, and records gap opportunities.

```sql
-- GSB Intelligence Engine Tables

-- 1. GSB Runs Tracker
-- Tracks each independent benchmarking execution for a brand or competitor set.
CREATE TABLE gsb_runs (
  id                          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  brand_book_id               uuid REFERENCES brand_books(id) ON DELETE CASCADE,
  target_social_handle        text NOT NULL,
  run_type                    text CHECK (run_type IN ('own_account', 'competitor', 'gold_standard')) NOT NULL,
  scraped_at                  timestamptz DEFAULT now() NOT NULL,
  
  -- Calculated Benchmarks
  total_posts_analyzed        integer NOT NULL,
  account_avg_engagement      numeric(10,2) NOT NULL,
  gold_threshold_score        numeric(10,2) NOT NULL, -- lower bound of Gold tier
  silver_threshold_score      numeric(10,2) NOT NULL,
  
  -- Distribution Counts
  gold_count                  integer DEFAULT 0 NOT NULL,
  silver_count                integer DEFAULT 0 NOT NULL,
  bronze_count                integer DEFAULT 0 NOT NULL,
  
  status                      text CHECK (status IN ('processing', 'completed', 'failed')) DEFAULT 'processing' NOT NULL,
  error_log                   text
);

-- 2. GSB Classified Posts
-- Stores the individual post analysis, calculated relative performance, and GSB tier.
CREATE TABLE gsb_posts (
  id                          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  run_id                      uuid REFERENCES gsb_runs(id) ON DELETE CASCADE NOT NULL,
  post_id                     text NOT NULL, -- instagram shortcode / unique ID
  post_url                    text,
  post_type                   text CHECK (post_type IN ('reel', 'carousel', 'static')) NOT NULL,
  likes_count                 integer NOT NULL,
  comments_count              integer NOT NULL,
  views_count                 integer,
  
  -- Derived GSB Metrics
  engagement_score            numeric(10,2) NOT NULL, -- likes + (comments * 3)
  relative_performance        numeric(6,2) NOT NULL,  -- engagement_score / account_avg_engagement
  assigned_tier               text CHECK (assigned_tier IN ('gold', 'silver', 'bronze')) NOT NULL,
  
  -- Extracted Attributes (AI-classified)
  content_category            text NOT NULL, -- Educational | Evergreen | Trend | etc.
  hook_type                   text NOT NULL, -- Question | Statistic | Mistake | etc.
  cta_type                    text NOT NULL, -- Save | Share | Comment | etc.
  topic_label                 text NOT NULL, -- extracted semantic topic
  caption_summary             text,
  
  created_at                  timestamptz DEFAULT now() NOT NULL
);

-- 3. GSB Pattern Aggregates
-- Stores the pattern frequencies per tier to analyze which variables drive high performance.
CREATE TABLE gsb_patterns (
  id                          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  run_id                      uuid REFERENCES gsb_runs(id) ON DELETE CASCADE NOT NULL,
  tier_type                   text CHECK (tier_type IN ('gold', 'silver', 'bronze')) NOT NULL,
  pattern_category            text CHECK (pattern_category IN ('content_category', 'hook_type', 'cta_type', 'format_type', 'topic')) NOT NULL,
  pattern_value               text NOT NULL, -- e.g., 'Educational', 'Mistake', 'Carousel'
  occurrence_count            integer NOT NULL,
  frequency_pct               numeric(5,2) NOT NULL, -- occurrences / total posts in tier
  lift_factor                 numeric(5,2) NOT NULL,  -- frequency in tier / frequency in all posts
  created_at                  timestamptz DEFAULT now() NOT NULL
);

-- 4. GSB Gap Analysis Results
-- Stores competitive discrepancies between the brand and the market.
CREATE TABLE gsb_gaps (
  id                          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  run_id                      uuid REFERENCES gsb_runs(id) ON DELETE CASCADE NOT NULL,
  comparison_target_handle    text NOT NULL, -- handle of competitor or industry benchmark
  gap_metric                  text CHECK (gap_metric IN ('format', 'topic', 'hook_type', 'cta_type')) NOT NULL,
  gap_value                   text NOT NULL, -- e.g. 'Case Studies', 'Reel'
  brand_frequency_pct         numeric(5,2) NOT NULL,
  target_frequency_pct        numeric(5,2) NOT NULL,
  opportunity_score           numeric(5,2) NOT NULL, -- target_frequency_pct - brand_frequency_pct
  created_at                  timestamptz DEFAULT now() NOT NULL
);

-- Indexes for performance
CREATE INDEX gsb_posts_run_id_idx ON gsb_posts(run_id);
CREATE INDEX gsb_patterns_run_id_idx ON gsb_patterns(run_id);
CREATE INDEX gsb_gaps_run_id_idx ON gsb_gaps(run_id);
```

---

## 2. GSB Classification Algorithm

The GSB classification logic runs on a per-account basis. Every post is benchmarked against its own account average engagement rather than global absolute baselines.

### TypeScript Pseudocode
```typescript
interface ScrapedPost {
  postId: string;
  postUrl: string;
  postType: 'reel' | 'carousel' | 'static';
  likes: number;
  comments: number;
}

interface ClassifiedPost extends ScrapedPost {
  engagementScore: number;
  relativePerformance: number;
  assignedTier: 'gold' | 'silver' | 'bronze';
}

interface GSBThresholds {
  averageEngagement: number;
  goldThreshold: number;
  silverThreshold: number;
}

export function calculateGSBMetrics(posts: ScrapedPost[]): {
  thresholds: GSBThresholds;
  classifiedPosts: ClassifiedPost[];
} {
  const totalPosts = posts.length;
  if (totalPosts === 0) {
    throw new Error("No posts available for GSB benchmarking");
  }

  // 1. Calculate individual engagement scores
  const postsWithScore = posts.map(post => {
    // Standard GSB formula: likes + (comments * 3)
    const engagementScore = post.likes + (post.comments * 3);
    return { ...post, engagementScore };
  });

  // 2. Calculate account average engagement
  const totalEngagement = postsWithScore.reduce((sum, p) => sum + p.engagementScore, 0);
  const averageEngagement = totalEngagement / totalPosts;

  // 3. Calculate relative performance scores
  const postsWithRelative = postsWithScore.map(p => {
    const relativePerformance = averageEngagement > 0 
      ? p.engagementScore / averageEngagement 
      : 0;
    return { ...p, relativePerformance };
  });

  // 4. Sort posts in descending order of performance
  const sortedPosts = [...postsWithRelative].sort((a, b) => b.engagementScore - a.engagementScore);

  // 5. Apply Classification logic
  // Gold Criteria: Top 20% by index OR relative performance >= 1.5x
  const top20PercentIndex = Math.ceil(totalPosts * 0.2);

  const classifiedPosts: ClassifiedPost[] = sortedPosts.map((post, index) => {
    const isTop20Percent = index < top20PercentIndex;
    const isHighRelative = post.relativePerformance >= 1.5;

    let assignedTier: 'gold' | 'silver' | 'bronze';

    if (isTop20Percent || isHighRelative) {
      assignedTier = 'gold';
    } else if (post.relativePerformance >= 0.75 && post.relativePerformance < 1.5) {
      assignedTier = 'silver';
    } else {
      assignedTier = 'bronze';
    }

    return {
      ...post,
      assignedTier
    };
  });

  // 6. Define Threshold Limits
  const goldPosts = classifiedPosts.filter(p => p.assignedTier === 'gold');
  const silverPosts = classifiedPosts.filter(p => p.assignedTier === 'silver');

  const goldThreshold = goldPosts.length > 0 
    ? Math.min(...goldPosts.map(p => p.engagementScore)) 
    : averageEngagement * 1.5;

  const silverThreshold = silverPosts.length > 0
    ? Math.min(...silverPosts.map(p => p.engagementScore))
    : averageEngagement * 0.75;

  return {
    thresholds: {
      averageEngagement,
      goldThreshold,
      silverThreshold
    },
    classifiedPosts
  };
}
```

### Low-Data Threshold Handling (< 30 Posts)
When scraping a profile with fewer than 30 total posts (e.g. new companies or inactive competitors), a standard statistical relative distribution becomes unstable and susceptible to single-viral-post outliers.
*   **Fallback Sequence:** The engine triggers a notice to the administrator. If the target is the own brand, it locks classification to wider competitor averages or predefined industry benchmarks (e.g., standard category engagement rates from the metric databases).
*   **System Action:** Flags `gsb_runs.status` with a warning code `insufficient_local_data` and defaults the baseline account average to the median competitor value.

---

## 3. Pattern Extraction Logic

Once tiers are assigned, the system extracts variables from the **Gold** tier posts to isolate positive performance indicators.

### 1. Attribute Extraction (Vision-Text Pipeline)
For each post, the engine submits the caption text and the visual image url to the Brand Stylist Agent. The agent returns a structured categorization:
```json
{
  "content_category": "Educational",
  "hook_type": "Mistake",
  "cta_type": "Save",
  "topic": "Hair Porosity"
}
```

### 2. Frequency Calculation
Frequencies are compiled for each attribute value within a tier:
$$\text{Frequency}_{(\text{Value, Tier})} = \frac{\text{Count of Post Value in Tier}}{\text{Total Posts in Tier}} \times 100$$

### 3. Lift Calculation
To distinguish general posting behavior from performance drivers, the system calculates a **Lift Factor**:
$$\text{Lift}_{(\text{Value})} = \frac{\text{Frequency of Value in Gold Posts}}{\text{Frequency of Value in All Posts}}$$

*   **Lift > 1.25 (Positive Driver):** The attribute appears in Gold posts significantly more than average. Highlight as a **Gold Standard Signal** to duplicate in the Content Strategy Engine.
*   **0.80 <= Lift <= 1.20 (Neutral / Noise):** The attribute's frequency in high performers matches general posting rates. Neither helps nor hurts.
*   **Lift < 0.80 (Negative Driver / Cliché):** The attribute is underrepresented in high performers relative to its general usage. Flag as a performance bottleneck.

---

## 4. Mastra Workflow Step Integration

The GSB analysis is executed as a Mastra Workflow consisting of five pipeline steps.

```typescript
// file: /lib/workflows/steps/gsb-analysis.ts
import { Step } from '@mastra/core/workflow';
import { calculateGSBMetrics } from './gsb-logic';
import { db } from '../../db';

export const runGsbAnalysisStep = new Step({
  id: 'gsb-analysis-step',
  execute: async ({ context }) => {
    const { brandBookId, scrapedPosts, handle, runType } = context;

    // 1. Run Classification Logic
    const { thresholds, classifiedPosts } = calculateGSBMetrics(scrapedPosts);

    // 2. Insert GSB Run Record
    const [gsbRun] = await db.insert(gsbRuns).values({
      brandBookId,
      targetSocialHandle: handle,
      runType,
      totalPostsAnalyzed: scrapedPosts.length,
      accountAvgEngagement: thresholds.averageEngagement,
      goldThresholdScore: thresholds.goldThreshold,
      silverThresholdScore: thresholds.silverThreshold,
      goldCount: classifiedPosts.filter(p => p.assignedTier === 'gold').length,
      silverCount: classifiedPosts.filter(p => p.assignedTier === 'silver').length,
      bronzeCount: classifiedPosts.filter(p => p.assignedTier === 'bronze').length,
      status: 'processing'
    }).returning();

    // 3. Classify Attributes & Insert Posts
    // Batch process attributes using the Brand Strategist LLM
    const postsWithDetails = await Promise.all(
      classifiedPosts.map(async (post) => {
        const attributes = await extractPostAttributes(post); // LLM classification call
        
        await db.insert(gsbPosts).values({
          runId: gsbRun.id,
          postId: post.postId,
          postUrl: post.postUrl,
          postType: post.postType,
          likesCount: post.likes,
          commentsCount: post.comments,
          engagementScore: post.engagementScore,
          relativePerformance: post.relativePerformance,
          assignedTier: post.assignedTier,
          contentCategory: attributes.contentCategory,
          hookType: attributes.hookType,
          ctaType: attributes.ctaType,
          topicLabel: attributes.topic
        });
      })
    );

    // 4. Calculate Patterns & Lift
    await calculateAndStorePatterns(gsbRun.id);

    // 5. Update Run Status
    await db.update(gsbRuns)
      .set({ status: 'completed' })
      .where(eq(gsbRuns.id, gsbRun.id));

    return {
      runId: gsbRun.id,
      thresholds
    };
  }
});
```

---

## 5. Test Cases and Verification

The following test scenarios verify GSB logic, fallback systems, and pattern math:

### Test Case 1: Standard Relative Tiering
*   **Preconditions:** System input contains 10 scraped competitor posts.
*   **Input Data:**
    *   Post A: 10 likes, 0 comments (score = 10)
    *   Post B: 20 likes, 2 comments (score = 26)
    *   Post C: 5 likes, 5 comments (score = 20)
    *   Post D: 0 likes, 0 comments (score = 0)
    *   Post E: 12 likes, 1 comment (score = 15)
    *   Post F: 30 likes, 10 comments (score = 60)
    *   Post G: 8 likes, 2 comments (score = 14)
    *   Post H: 10 likes, 1 comment (score = 13)
    *   Post I: 2 likes, 0 comments (score = 2)
    *   Post J: 25 likes, 5 comments (score = 40)
*   **Verification Calculations:**
    *   Total engagement: $10 + 26 + 20 + 0 + 15 + 60 + 14 + 13 + 2 + 40 = 200$.
    *   Average engagement: $200 / 10 = 20.0$.
    *   Top 20% count: $10 \times 0.2 = 2$ posts (Post F: 60, Post J: 40).
    *   Check relatives: Post F (3.0x), Post J (2.0x), Post B (1.3x), Post C (1.0x).
*   **Expected Outputs:**
    *   Gold tier posts: Post F (index 1), Post J (index 2) — successfully verified as Gold.
    *   Silver tier posts (0.75x to 1.49x): Post B (1.3x), Post C (1.0x), Post E (0.75x) — verified.
    *   Bronze tier posts (<0.75x): Posts A, D, G, H, I — verified.

### Test Case 2: Outlier Relative Scaling
*   **Preconditions:** 5 scraped posts where 1 post has viral engagement.
*   **Input Data:**
    *   Posts A, B, C, D: each have 5 likes, 0 comments (score = 5)
    *   Post E (Viral): 98 likes, 4 comments (score = 110)
*   **Verification Calculations:**
    *   Average engagement: $(5 \times 4 + 110) / 5 = 26.0$.
    *   Relative scores: A-D: $5 / 26 = 0.19\text{x}$. Post E: $110 / 26 = 4.23\text{x}$.
    *   Top 20% index limit: 1 post (Post E).
*   **Expected Outputs:**
    *   Post E is classified as Gold (relative score = 4.23x, top 20%).
    *   Posts A, B, C, D are classified as Bronze (relative score = 0.19x, below 0.75x).
    *   Silver count is 0.
    *   The system correctly isolates the viral post as the sole benchmark for success, preventing average posts from scaling into Silver.

### Test Case 3: Low-Data Warning
*   **Preconditions:** API returns only 12 posts for a competitor brand.
*   **Execution:** Trigger the GSB run.
*   **Expected Outputs:**
    *   `gsb_runs.status` is saved as `completed` with warnings.
    *   System warning log is populated with `insufficient_local_data`.
    *   The calculations fallback to the project's global competitor average score ($20.0$) instead of the competitor's local average, neutralizing outlier metrics.

---

## 6. What This Document Does Not Define

*   **Scraper Execution Parameters:** Apify task scheduling, proxies, retry policies, and session tokens are defined in `RESEARCH_LAYER.md`.
*   **Content Mix Decisions:** How the Content Strategy Engine consumes GSB output to rank categories for a brand's weekly schedule is governed by `CONTENT_STRATEGY_ENGINE.md`.
*   **Admin UI Layouts:** The specific dashboard graphs, GSB record edit fields, and color coding styles are managed in `ADMIN_DASHBOARD.md`.

---

## 7. Source Citations

*   `gsb.md` — Original specifications for derived metrics, formulas, GSB tiers, and gap analysis JSON models.
*   `BRAND_BOOK_SCHEMA.md` — Reference schemas for the `brand_competitors` table.
*   `MVP_SPEC_V2.md` — Definitions of system boundaries and low-data constraints.
