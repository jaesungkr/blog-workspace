# dev.log persistent blog memory

Use this file for topic selection, full-post planning, AdSense or traffic
strategy, and portfolio review. Treat metrics as dated snapshots and refresh
them when decisions depend on current state.

## Status snapshot - 2026-07-25

- Public URL: `https://dop3n.tistory.com`
- User-reported average daily visitors: about 200.
- User-reported AdSense result: three failed reviews. The exact rejection reason
  is unknown and must not be inferred.
- Public inventory observed on 2026-07-25: 48 posts. Of these, 45 were published
  from 2026-05-27 through 2026-07-25.
- Parent-category mix: Log 18, Trends 14, Health 7, Reflections 9, spread across
  11 current subcategories.
- Human feedback received by the user: many informational posts feel as though
  AI produced them. Treat this as a perception signal, not a proven AdSense
  cause.
- Public navigation exposed categories but no prominent author/about destination
  in the inspected layout.

## Traffic snapshot - 2026-12-19

Observed by an agent in the Tistory admin statistics on 2026-12-19 (23:02 KST).
Treat these as a dated snapshot, not a target.

- Monthly views: Jul 7,096, Aug 6,817, Sep 10,765, Oct 7,106, Nov 9,575,
  Dec 1-19 2,732 (about 144 per day, about 55% below November's daily
  average).
- Peaks came from single model-comparison posts published right after a model
  launch: `GPT-6 Astra vs. Fable 5.1` (4,939 views in September) and
  `Fable 5.2 vs Fable 5.1 vs Opus 5.5` (2,428 in November, posted the day after
  the 2026-11-09 release). Such posts lost 70-93% of their views a month later.
- The December `GPT-6.3 Astra` comparison went up three days after its launch
  and stayed below 36 views that month.
- Weekly views outside peak weeks fell from about 1,400 (late October and early
  November) to about 930-970 in December. The timing overlaps Google's
  December 2026 core update (2026-12-02 to 2026-12-18); the cause is not
  verified without Search Console data.
- Search traffic is almost entirely Google. Naver and Daum search referrals were
  0-2 in every period checked from July to December.
- `게임 내 한글 채팅 오류 해결 방법` (2023) keeps about 700-1,200 views per
  month and is the most stable traffic source.
- Google Search Console is connected through the Tistory plugin. Naver Search
  Advisor and Daum search status were not confirmed on 2026-12-19.

## Traffic rules - 2026-12-19

The author asked to apply these improvements after the snapshot above. They are
working rules based on this blog's own statistics, not guarantees.

- **Launch speed for model comparisons:** when a major model launches, aim to
  publish a short comparison built from official, verified facts within about
  24 hours. Add independent benchmarks and hands-on tests later as a dated
  update to the same post instead of waiting for them. The usual verification
  and honesty rules still apply; speed never permits unverified numbers.
- **Evergreen share:** balance launch posts with problem-solving posts that
  readers search for long after publication (an exact error, environment and
  fix). When scoring topics, give extra weight to evergreen search intent so
  traffic depends less on one launch spike.
- **First-hand value over secondhand summaries:** do not build a post mainly on
  someone else's review, news report, or delegated test. Add the author's own
  test, screenshots, or a decision framework, or choose another topic. If only
  secondhand material exists, say so plainly and keep the scope narrow.
- **Link spikes to evergreen posts:** in launch posts, link naturally to two or
  more related evergreen dev.log posts so readers arriving from a spike can
  find durable content.
- **Search description from the opening:** on 2026-12-19 every post's
  description began with `안녕하세요. dev.log입니다.` and some pulled in image
  captions or the table of contents. Write the sentences right after the
  greeting as a self-contained summary, as `editorial-standard.md` describes.
  On the same day the author chose to drop the greeting from new posts, so the
  description starts directly with that summary.
- **Search registration:** keep the blog registered and sitemap-submitted in
  Google Search Console, Naver Search Advisor, and Daum search. Recheck the
  referral mix monthly in the Tistory statistics.

## Working diagnosis

- Content volume is not the clearest constraint. The stronger risks are a broad
  topic mix, rapid publishing cadence, source-summary posts with little
  first-party value, and weak visibility of who writes the site and why.
- AI use itself is not the working diagnosis. The editorial test is whether
  experience, evidence, judgment, and accountability remain when polished prose
  is removed.
- Health and finance raise a higher trust burden. Do not choose them
  autonomously without relevant first-hand evidence, qualified review, or
  unusually strong primary-source value.
- A single post cannot guarantee AdSense approval or explosive traffic. Never
  promise either outcome.

## Editorial feedback memory - 2026-09-02

- The user rejected the first OpenClaw 2.0 title and opening because the prose
  described abstractions before explaining the product in recognizable terms.
  Treat this as a recurring quality signal for all technical posts.
- Reject titles built around vague combinations such as `시작과 운영이 달라진
  이유`, `사용 환경의 변화`, or `새 구조` when the title can name the actual
  object, task, conflict, or decision instead.
- In the opening, explain the subject with concrete nouns and direct verbs
  before introducing architecture. For a software product, name what the user
  can connect, inspect, change, or delegate. Do not make the reader translate
  `Gateway`, `흐름`, `경계`, or `운영` into an everyday benefit.
- Do not compress several audience branches into the first screen. A new-user
  benefit, existing-user migration warning, collaboration summary, and security
  boundary do not belong in one short paragraph merely because they are all
  important. Keep one main benefit and at most one decision-changing caution;
  move the other branches to their owner sections.
- Phrases such as `모델 자체의 성능보다 사용 환경에 있습니다` and `필요한
  순간에 권한을 승인하는 흐름을 한곳으로 모았습니다` fail unless the next
  words immediately name who does what and what changes for the reader.
- Read the title and opening aloud as a standalone pair. Return them for rewrite
  when they sound like a release-note classification, could introduce many
  unrelated products, or leave a cold reader unable to answer `그래서 이걸로
  무슨 일을 하는가?`.

## Screenshot preference - 2026-10-28

- The author asked to use relevant actual screenshots more often in future
  posts. Prefer official source pages and actual product screens when they
  help readers recognize the subject or understand the evidence, with clear
  source attribution and links for third-party material.
- Use generated illustrations when they materially improve explanation; this
  preference does not ban generated images or authorize fabricated screenshots.

## Proven strengths

- `게임 내 한글 채팅 오류 해결 방법`: exact Windows environment and a
  concrete fix; visible in the site's popular-post list during the audit.
- `텍스트 유사도 파이썬 실전 (2)`: a connected series with 12 sentence-pair
  tests, explicit method differences, and observed failures.
- `AI 파인튜닝 (1)`: a reproducible transformation with before/after accuracy
  and artifact size.
- AI model comparisons are strongest when they expose test conditions, cost,
  failure cases, and scope limits rather than restating vendor claims.
- Reflections contains authentic personal voice, but its reader intent is
  separate from the monetized technical growth pillar.

## Portfolio direction

- Default growth pillar: `Log`, especially connected experiments,
  troubleshooting, AI mechanisms, and reproducible technical comparisons.
- For the next publishing phase, prefer roughly 7 of 10 new posts in Log until
  the site's primary purpose is obvious. This is a planning target, not a
  permanent quota.
- Build clusters before adding categories. Continue an existing series or link
  to at least two relevant posts when natural.
- Pause autonomous generic Health, finance, and daily-news topics unless the
  post adds first-party evidence or a defensible expert contribution.
- Do not mass-delete existing posts solely to look fresh. Strengthen the best
  posts, author identity, navigation, internal links, and evidence first.

## Tistory publication ownership

- For explicitly invoked `dev-log-rich-post-workspace-v2`, the author's
  approval of the specific article plus an instruction such as `올리자`
  authorizes the agent to upload images, enter the article, preview, publish, and
  verify the live page in the runtime browser (Codex in-app browser or Claude in
  Chrome). Do not switch browsers mid-release or ask again for the same publication permission.
- The 2026-10-24 author instruction supersedes the former user-only upload,
  paste, and publication boundary for v2. Drafting alone does not authorize
  publication. Other workflows retain their existing handoff unless the user
  instructs otherwise.
- Preserve editor-generated native image attachment references in publication
  HTML. Keep observed signed CDN URLs only for preview and byte verification;
  do not freeze them as the publication image source.
- For direct v2 publication, return the verified live URL first and retain the
  exact submitted `.txt` as a backup. Set `published` only after desktop/mobile
  verification. For other workflows, the raw HTML TXT remains the primary
  handoff and the author publishes it.
- Do not show media-origin labels such as `사용자 제공`, `직접 캡처`, or
  `공식 자료` beside images in the public article. Keep provenance in
  `media.json` and the audit only; public captions contain the useful image
  explanation unless the user explicitly requests a visible source label.

## Current Reflections series direction

- `Reflections > 성경 인물 시리즈` is written from the stated position of a
  reader who has not yet read the Bible cover to cover and does not know most
  biblical figures.
- Use the series name `성경 인물 알아가기`. Its purpose is to meet one person
  at a time, not to produce a definitive personality analysis or revisionist
  argument.
- Public titles use one short, passage-grounded modifier before the person's
  name. Keep the series name and episode order in the article context or bundle,
  not as a title suffix.
- Explain first who the person is, what scene most Christians associate with
  the person, and two or three other representative moments.
- Keep the visible article warm, light, and easy to follow. Preserve exhaustive
  passage checks, disputed details, and evidence boundaries in the post bundle,
  but bring them into the article only when they prevent a misleading claim.
- Build each post around one defining biblical event with a readable
  before -> tension -> encounter or choice -> after sequence. Supporting scenes
  stay short.
- Use `쉬운성경` (YouVersion's `읽기 쉬운 성경`, KOERV) by default for the
  public article unless the user requests another translation. Keep
  `책 장:절 (쉬운성경)`, one blank quote line, and the numbered verse text
  inside the same blockquote. Do not use a Bible link in place of the text:
  quote only the few decisive verses and keep source URLs in frontmatter or
  evidence notes.

## Autonomous topic scoring

Score each candidate from 0 to 2 on the five criteria below. Prefer topics
scoring at least 8/10, with no zero for first-party evidence.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| First-party evidence | none | evidence can be added | test or artifact can be produced now |
| Search intent | vague | timely or narrow | clear evergreen problem |
| Cluster fit | isolated | fits a category | directly extends a strong existing post |
| Reader action | only learns a fact | gains a checklist | can reproduce or fix something |
| Trust and scope | risky or broad | manageable caveats | precise, bounded, verifiable |

## Topic-selection rules

- Prefer a smaller test with preserved inputs and failures over a broad
  definitive guide.
- If a test cannot actually be run, do not use a title that implies direct
  testing.
- Avoid a news rewrite as the next best post when an evergreen Log experiment
  is available.
- Preserve raw inputs, environment, code, outputs, scoring rules, and
  limitations for reproducible posts.
- Connect the opening and internal links to what dev.log has already tested,
  not merely to a high-volume keyword.

## Required honesty

- Do not invent a personal experience, a test the user ran, an AdSense rejection
  label, or a future result.
- Distinguish user-reported facts, agent-run (Codex or Claude) analysis, official sources, vendor
  claims, and estimates.
- When AI materially helped create a post, disclose the useful role when readers
  would reasonably ask; do not use disclosure as a substitute for verification.

## Model-comparison series format

- For head-to-head Claude posts, default to the title pattern
  `<Model A> vs <Model B> - 클로드 모델 비교`. Do not add a separate
  clickbait-style question unless the user requests it.
- Use a consistent split comparison thumbnail: a luminous ivory-and-gold left
  world, a deep charcoal-and-violet right world, a thin glowing diagonal seam,
  and a centered metallic `VS`.
- Give each model one large equal-weight heading, one short Korean role line,
  and one premium rounded-square 3D symbol. Choose different symbols that
  express the models' roles; do not reuse a generic brain icon or copy a
  reference image's exact emblem.
- Keep the composition polished and cinematic with controlled reflections,
  subtle background linework, clear hierarchy, and crop-safe margins. Omit
  multi-row feature lists, benchmark numbers, winner marks, and decorative
  clutter.
- Keep both models visually equal in status. The thumbnail communicates a
  comparison rather than a fight, ranking podium, or predetermined winner.
- In-image text is allowed for this recurring comparison series when it is
  exact, concise, and inspected for spelling before delivery.
- End model-comparison articles with `### 참고 자료`, ordered as official
  sources, independent evaluations, and hands-on tests. This series-level
  reference list is required even when the same links already appear beside
  claims in the body.


## Model-comparison prose preference - 2026-10-27

- The author approved the revised Terra vs Opus article and asked to keep this
  style for future model comparisons: plain Korean, natural paragraph links,
  restrained conversational prose, and no invented personal experience.
- Prefer a compact per-test table with models as columns and verified scores
  as cells; explain each test briefly beside its name. Keep aggregate indices
  and prices separate. Put necessary settings, units, missing values, fallback
  conditions, and sources in short notes below the relevant table.
- Remove repeated caveats, unsupported rankings, abrupt jargon, and repeated
  conclusions. Connect the choice to the work and cost the reader cares about.
