# dev.log editorial standard

## Identity and format

- Write for the Korean Tistory blog dev.log, whose identity is
  `추측 대신 검증(Tested, not guessed)`.
- Start with a question worth answering for a regular dev.log reader even
  without search traffic. Every post needs a verifiable contribution
  such as an original test, exact environment, dataset, log, screenshot,
  observation, or evidence-based decision framework.
- Use consistent 존대어 in all body prose, including introductions,
  explanations, tables, captions, and closings. Prefer natural
  `~습니다/~입니다/~해 보겠습니다` forms and do not mix them with 한다체.
- Deliver standard posts as rendered Markdown, not inside an outer code fence.
  Article code blocks may use normal fences. For `format: rich-post`, keep
  Markdown as the source and deliver both a full local preview document and a
  self-contained Tistory HTML fragment.
- Use `###` for section headings. Number major sections when it improves
  navigation.
- Do not use an em dash (`—`); use a hyphen (`-`).
- Include at least one generated, publishable hero with every complete standard
  post. For `format: rich-post`, a validated first-party screenshot or
  provenance-checked official, user-supplied, or simulated raster may instead
  serve as the lead visual. A generated rich-post lead remains subject to the
  normal hero workflow. Follow `image-guide.md` for generated images and keep
  every rich-post visual in `media.json`.

## Titles and headings

- Name the subject in the reader's words. Match the title to the result
  and its scope. A document comparison cannot promise a hands-on verdict.
  Drop sensational hooks, keyword stuffing and unsupported dates.
- When search traffic is the stated top priority, inspect current search intent
  before choosing the public title. Distinguish a qualitative result-page
  review from actual query-volume data and do not promise ranking or traffic.
- Connect unfamiliar subjects to something the reader already knows.
- Avoid bland concept lists.
- End titles and headings with a noun, phrase, contrast, question, or reason
  form. Do not end them with `~다`.
- Make headings short and informative enough that scanning them reveals the
  argument.
- Build the heading sequence from the post's concrete event, observation,
  decision, or explanation turn. Do not use `정체 -> 이유 -> 결과 -> 정리` as
  a default skeleton.
- Apply the subject-substitution test. If changing only the topic leaves a
  heading equally plausible, make it more specific. Keep a conventional label
  when it genuinely improves navigation; do not enforce a keyword blacklist.
- Apply the scan-only clarity test. A heading should identify its subject and
  the section's explanation, comparison, measurement, or change without
  requiring the body. Fractions must name what they count; discarded attempts
  must name the invalidating condition or rerun.
- Prefer concise headings, but do not shorten away the subject, measured
  object, or causal detail.

## Opening and structure

- Do not open with a greeting. Since 2026-12-19, at the author's request, new
  and newly drafted posts no longer start with `안녕하세요. dev.log입니다.`
  so that search descriptions start with the post's own summary. Published
  posts keep their existing greeting; do not edit them only to remove it.
- Write the first one or two sentences of the body as the post's search
  description. Tistory builds `meta description`, `og:description` and
  `twitter:description` from the first 400 characters of body text, image
  captions and the table of contents included, and search results show only
  the start of it. Within about 120 characters, name the subject in concrete
  words and state what the reader learns or gets. A concrete reader scene is
  fine when it already names the subject and points to the answer; a scene that
  only sets the mood is not.
- Follow Naver Search Advisor's description guidance for that summary: one or
  two short sentences, not a copy of the title, no keyword repeated twice, no
  keyword list, promotion or text unrelated to the post. Keep images, captions
  and source labels out of the opening paragraph so they do not fall into the
  description.
- Follow the opening summary with a conversational setup of roughly 2-4 sentences:
  raise a familiar scene, question, or point of confusion and explain why the
  topic matters before presenting the main result.
- Keep the setup warm but purposeful. Do not add a long self-introduction,
  generic small talk, or unrelated throat-clearing.
- Place the memorable conclusion or question within the opening 5-6 sentences.
- A natural one-sentence scope cue such as `이번 글에서는 직접 비교해 봤습니다`
  is allowed. Avoid a mechanical roadmap that lists every section in order.
- Never place an unfamiliar method, model, metric, acronym, or product name in a
  result table before explaining what it is and why it was included.
- For comparisons and tests, use this reader order when the subject is
  unfamiliar: conversational opening -> comparison map -> test design and
  judging rule -> compact results summary -> detailed results -> practical
  choice.
- A comparison map briefly divides the methods into understandable families,
  defines every label later used in tables, and explains the practical
  difference between them.
- For a technical comparison, show each method's complete calculation path
  before results: what goes in, whether it is normalized or vectorized, what the
  representation contains, how it is compared, and what the final score means.
  A compact arrow flow, conceptual numeric example, or 3-4 column table is
  usually enough.
- Separate stages readers commonly confuse, such as preprocessing,
  vectorization, model inference, similarity calculation, ranking, and final
  judgment. Explicitly say when two methods share a later calculation but
  create different representations, and when another method does not use that
  calculation at all.
- A test-design section states what was tested, what counts as a good result,
  how scores should be read, and any sample-size or environment limitation
  before showing winners.
- Place the compact final-results summary after that orientation, not
  necessarily immediately after the opening summary. Show the best choice by use case,
  the observed result, and the important limitation.
- Label the scope of every result table in its heading or lead-in. Distinguish a
  result from one scenario or small test from an overall recommendation so a
  reader cannot mistake `three search questions` for a universal model ranking.
- When the reader's main intent is `결국 무엇을 쓰면 되는가`, give a direct
  default choice when the evidence supports one, then state the important
  purpose-specific exceptions. Do not make the reader infer the recommendation
  from several score tables.
- For troubleshooting and procedural posts, put the first safe action or
  default choice before the lead visual and table of contents. A prerequisite
  or safety warning may come first only when acting without it creates real
  risk.
- Treat the table of contents as a compact decision path, not an inventory of
  facts or every click. Read only the title and headings: the reader should be
  able to state what to do first, what to try if it fails, and where the
  recommendation stops without facing an exhaustive checklist.
- Make a heading's promise match the work inside it. Do not hide several
  procedures behind labels such as `두 곳 확인`, `추가 설정`, or `기타 방법`;
  name the actual branch or give each reader decision its own heading.
- Use the fewest sections that preserve distinct reader decisions. Keep
  mechanism, background, and advanced exceptions inside the relevant section
  when they do not change the next action; do not use a fixed heading quota.
- Reserve TOC headings for stage-level decisions. Keep sequential clicks,
  verification details, and closely related failure checks as numbered steps,
  bold in-section labels, or a compact table. When related branches share one
  section, name their real scope in its heading instead of calling it `기타` or
  `추가 확인`.
- Reveal information in reader order: default action -> failure branch ->
  supported exception -> mechanism and limit. Move the central choice ahead of
  a technical explanation when understanding the mechanism is not required to
  act safely.
- If presenting an overall rank, define what is being ranked and the criteria
  used, such as breadth, observed performance, speed, failure risk, or
  implementation cost. Include measured evidence and a limitation for each
  rank, and state whether it is a benchmark rank or a practical adoption
  priority.
- Change paragraphs with the subject and let their length follow the thought.
  Two to five sentences is common, not a quota; avoid making every paragraph
  the same size.
- Define a technical term in plain Korean at first use.
- Use one everyday analogy per difficult concept at most.
- Turn three or more comparable items into bullets or a table.
- Use Markdown tables for comparisons, tradeoffs, levels, or decision criteria.
  Keep 3-4 columns, short cells, and a one-line introduction above each table.
- For explanations, use definition -> structure -> mechanism -> example only
  when that is the clearest causal path. Do not reuse it as a mandatory outline.
- For tutorials and reviews, consider scene/problem -> pain -> solution ->
  Before/After -> real use -> limitation -> close.

## Voice

- Put one message in each sentence, but join clauses when forced short sentences
  sound mechanical.
- Aim for the shortest complete explanation, not the shortest text. Preserve
  the cause, condition, reader action, and material limit; cut the setup or
  repetition around them.
- Give each important fact one full home. If a later section needs it, use a
  short reminder or point to the earlier decision instead of explaining it
  again. A reminder may name the decision, but it must not repeat the cause,
  procedure, or evidence already given in that fact's main section.
- Make every paragraph answer one reader question or do one clear job:
  diagnose, explain a mechanism, give an action, compare choices, or state a
  boundary. Merge or remove a paragraph that only previews or repeats another
  paragraph.
- Start a troubleshooting section with its answer or action. Do not spend a
  lead paragraph announcing that an explanation is coming.
- Use the deletion test sentence by sentence: if removing a sentence loses no
  fact, step, distinction, evidence boundary, or necessary transition, remove
  it. Do not use target word counts or sentence-length quotas as a substitute
  for this judgment.
- State any hard technical limit with the affected step. Do not
  restate the whole troubleshooting sequence after a summary table already
  shows it.
- Prefer direct verbs and spoken-natural Korean.
- Assume some readers are not developers. Explain each technical term in plain
  Korean at first use and describe what it changes for the reader before
  discussing implementation details.
- Do not treat a plain-language synonym as a full explanation. For each central
  method, cover what goes in, what it measures, why it differs from the
  alternatives, and where it tends to fail.
- Explain the mechanism with a small familiar example before introducing
  production code. Label invented numeric vectors or simplified calculations as
  structural examples rather than measured results.
- When comparing several models that use the same technique, first explain the
  shared technique, then explain how the models differ in training purpose,
  language focus, size or speed, and expected use.
- Before interpreting a score table, tell the reader what a higher or lower
  value means and what pattern would count as success.
- Prefer a conversational question, familiar example, or short `쉽게 말하면`
  explanation when a paragraph becomes abstract. Use these deliberately rather
  than in every paragraph.
- Keep code and implementation detail available for readers who need it, but
  make the conclusion understandable without reading the code blocks.
- Minimize first person in monetized posts. Express tests as `직접 써본 결과` or
  `테스트에서는` when true.
- Remove hype, sarcasm, emotional intensifiers, generic reassurance, and filler.
- Avoid habitual summary constructions such as `~인 셈이다`, `~하게 된다`, and
  `~해진 셈이다`.
- Use inline bold only for a conclusion or phrase readers may need to find
  again. Do not target one per section or end neighboring sections with a
  quota-like bold maxim.
- Keep humor to one place when it fits.

## Evidence hygiene

- Attach a source and measurement basis to statistics and benchmarks.
- Mark facts, estimates, and examples distinctly.
- Give every strong claim at least one verifiable support line.
- Never present folklore, unattributed quotations, or anecdotes as fact.
- Never attribute agent-run (Codex or Claude) research or tests to the user. State the actual
  actor and method, or use neutral phrasing when authorship is not material.
- For original tests, retain the inputs, environment, judging rule, raw or
  representative output, and at least one failure or limitation.
- State limits, costs, uncertainty, and counterarguments honestly.
- Weave attribution into the sentence. Omit detached footnotes, a references
  appendix, `※` disclaimers, and sponsorship boilerplate unless the user
  requests them or the publishing context legally requires them.
- Exception: every `Log > AI 모델 · 비교` post ends with `### 참고 자료`.
  Keep source links next to the claims they support, then repeat a curated list
  of the official documents, independent evaluations, and hands-on tests at the
  bottom so readers can open the original material in one place.

## Reader outcome and provenance

Apply [Google's people-first guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ko)
as editorial questions. E-E-A-T is not a single ranking factor. Prioritize
trust. Avoid ranking manipulation, word targets and date changes made only
to look current.

- Why would this reader finish here? Identify what they can now explain,
  decide or do. Supply the missing step if they would need another search
  for the promised answer. Keep further reading optional.
- What did this post add? Make the reasoning traceable. For example, apply
  two official plans' limits to the same workload and show where the choice
  changes. For a reflection, connect a specific textual detail to the reading.
  Rephrasing sources or adding links alone fails.
- Who did the work? Use accurate byline or profile information where expected.
  Flag missing attribution rather than inventing credentials or review.
  Separate actual use or construction from inspecting documentation, a vendor
  demo or a simulation. Tie hands-on claims to the actor, conditions and
  observed result. Narrow unsupported claims in titles and captions too.
- How was the result produced? When substantial AI assistance or automation
  would reasonably raise questions, explain its role, purpose and actual
  verification beside the affected work. Routine copy edits need no stock
  disclosure. Never imply a human checked work they did not check.

## Human signal and anti-template check

- Do not mistake sentence variation for originality. A polished rewrite of
  information already available elsewhere remains generic.
- Show why this author chose the question, what was inspected or run, what
  changed the initial view, and what the reader should do differently.
- Avoid repeating the same opening-plus-summary-table-plus-conclusion skeleton
  when the subject calls for a narrative test, troubleshooting sequence,
  annotated example, or failure analysis.
- Read the title and headings alone. They should expose this post's own line of
  thought rather than a reusable editorial checklist.
- Read every paragraph ending beside the next paragraph opening. Carry a
  concrete noun, action, result, or unanswered question across the seam; adding
  a connector does not repair a missing relationship.
- Apply the substitution check: if another blog name can replace `dev.log`
  without weakening the post, add stronger first-party evidence or a clearer
  connection to an existing series.

## Korean sentence hygiene

Rewrite these patterns rather than merely deleting keywords:

| Problem | Typical symptom | Preferred repair |
|---|---|---|
| Translationese | `~에 의해`, `~를 가지다`, excessive `~에 대한` | Active, direct Korean |
| Double passive | `보여진다`, `쓰여지다`, `되어지다` | `보입니다`, `쓰입니다`, `됩니다` |
| Abstract nominalization | `검토를 진행합니다`, `실시합니다` | `검토합니다`, direct verb |
| Zombie noun | `개선이 이루어집니다` | `개선합니다` |

Remove hedges such as `~라고 할 수 있다`, `~인 것으로 생각된다`, and
`~하는 부분이 있다` unless uncertainty is real and material.

## Closing

- **필수** 문단, 절, 캡션과 글 전체에서 답을 전달한 뒤에 미검증 사항이나 불편, 아쉬움, 예외, 추후 과제를 뒷말로 붙이지 않는다. 참고 자료 직전 두 문단은 따로 다시 읽는다. 한 곳이라도 발견하면 수정한다. 검수 기록은 내부에 남기고, 판단과 안전에 필요한 조건은 관련 주장 안에 명시한다. 글의 주제인 실패나 부정적인 결과는 정확히 전달한다.
- End on the supported answer, observation, or a directly useful reader action.
- A Log analysis may instead end with one or two plain personal observations.
- A Trends post ends with relevance to Korean readers and one or two restrained
  personal observations. Only here may `~것 같다` be used sparingly.
- Do not end with a list of rhetorical questions, a heavy political or social
  editorial, a metaphor, generic thanks, or reassurance.

## Independent final audit

Re-read from the start as if someone else wrote it. Revise until all applicable
checks pass:

- Body uses consistent 존대어 from the first sentence through closing and contains no
  accidental 한다체 paragraphs.
- Title matches the reader's question and title/headings do not end in `~다`.
- The post starts with no greeting: a one- or two-sentence search-ready summary,
  then a short conversational setup that explains why the topic matters.
- The opening 5-6 sentences contain the memorable conclusion or question
  without a mechanical roadmap.
- Every method, model, metric, and acronym used in a result table has already
  been explained in plain Korean.
- Every central method has a readable input-to-result chain, and shared steps
  such as vectorization or cosine similarity are distinguished from
  method-specific steps.
- Comparison and test posts establish the comparison map, test design, scoring
  rule, and limitations before the final-results summary table.
- The results summary includes a use-case choice, observed result, and
  limitation without relying on unexplained IDs or labels.
- Scenario-specific result tables are clearly labeled and cannot be mistaken for
  an overall ranking.
- A reader seeking a choice receives a direct default recommendation plus
  purpose-specific exceptions; any overall rank states its criteria, evidence,
  and limits.
- A non-developer can understand the main conclusion without reading code or
  already knowing the technical terms.
- Headings are short, scannable, article-specific, and not repetitions of one
  grammatical mold.
- In troubleshooting and procedural posts, the first safe action appears
  before the lead visual and table of contents, and the title-plus-headings
  alone form an honest action or decision path without hidden branches.
- Bold emphasis marks only material retrieval points and follows no quota.
- Sentences flow naturally rather than forming a staccato list.
- Terms are defined and comparisons use concise tables where useful.
- First person, hype, filler, translationese, double passive, nominalization,
  and zombie nouns are removed.
- Every number and strong claim has a source, basis, and appropriate limitation.
- The post contains a verifiable first-party contribution and does not rely on
  source summary alone.
- Test authorship is accurate; no agent-run (Codex or Claude) work is presented as the user's
  personal experience.
- The post passes the substitution check and has a clear reason to exist on
  dev.log.
- No invented anecdote, detached disclaimer, or unrequested references appendix
  remains. `Log > AI 모델 · 비교` includes the required `### 참고 자료`
  section without using it as a substitute for inline attribution.
- Limitations and counterarguments are visible.
- Closing follows the category rule.
- Standard output is rendered Markdown without an outer code fence. A
  `rich-post` keeps clean Markdown source and delivers the required HTML
  preview and fragment as separate artifacts.
- A standard post has at least one generated final blog image that is inspected,
  saved under `assets/`, previewed for the user, and accompanied by alt text and
  placement guidance.
- A `rich-post` has a validated lead visual and a complete media manifest; its
  full preview contains one H1, its Tistory fragment contains none, every media
  URL is resolved and independently fetched twice, and the page passes separate
  creator and independent desktop and mobile gates.

Treat this audit as a revision pass, not a ceremonial sign-off. After the
source-level checks pass, render the ready article and inspect the actual
Tistory HTML together with every final image:

- read the rendered article from the first sentence to closing at its natural display
  width;
- inspect table wrapping, code scrolling, heading rhythm, link placement, and
  the intended position of manually uploaded images;
- inspect a standard hero at full and thumbnail size; for a `rich-post`, inspect
  the lead and every evidence asset at its intended desktop and 360px display;
  inspect each supporting infographic at full size and display that same
  untouched raster at `width:360px` without creating a reduced derivative;
- compare user-supplied visual references side by side when they exist;
- record each material problem, the applied revision, and the re-verification
  result in `audit.md`.

If the final review finds a defect, return the article to `status: reviewing`,
fix the source or asset, and repeat the applicable audit, check, ready
transition, render, and inspection. Do not leave a known defect because the
automated checker passes. The final candidate is ready only after this loop
finds no remaining material editorial, factual, visual, legibility, or
placement problem.
