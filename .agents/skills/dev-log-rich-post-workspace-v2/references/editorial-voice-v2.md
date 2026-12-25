# Editorial voice and density v2

Use this gate for every new or materially revised rich-post v2 source. It
supplements the shared prose-polishing skill with the failures that remained
visible after the first v2 production post.

## Calibration, not imitation

This contract was calibrated on 2026-08-14 from:

- the repository source at
  `posts/2026-08-13-grok-bot-guide/article.md`;
- the author's edited live Grok Bot post at
  <https://dop3n.tistory.com/entry/Grok-Bot-%EC%82%AC%EC%9A%A9%EB%B2%95-%EC%9D%BC%EB%A1%A0-%EB%A8%B8%EC%8A%A4%ED%81%AC%EC%9D%98-%EC%95%A0%EC%B0%A9-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8>;
- the six-pattern note at
  <https://curious-500.com/v2/community/post/1100>;
- the reminder to break formulaic transitions, over-explanation, and overly
  balanced rhythm at
  <https://www.threads.com/@human__bro/post/DWyjm8SEpEJ>.

The live Grok post is diagnostic evidence, not a voice template. The author
removed the source's defensive title disclaimer, shortened the evidence
boundary, and opened with the product's plain identity. Those edits reveal
what had been over-explained. The unchanged headings and some replacement
phrases still felt mechanical to the author, so do not copy either version as
a house style.

The public reference posts are also prompts for editorial judgment, not proof
of human authorship and not authorities on factual content. Translate their
useful observations into the checks below. Do not chase an AI-detector score.

## Preserve before cutting

Lock the article's facts, evidence, links, authorship, direct-test boundary,
prerequisites, exceptions, and material cautions. Compression may move or merge
them, but it may not weaken or delete them merely because they sound formal.

Natural prose does not mean deliberate mistakes, slang, emojis, chatty
fillers, invented anecdotes, fake uncertainty, or unsupported `~죠`,
`~거든요`, and `~했어요` endings. Keep the established Korean honorific
style. Uneven rhythm must come from the thought, not manufactured imperfection.

## Comprehension before sentence polish

This pass comes from the REA revision: the author accepted the improved tone
but still could not tell what the investigation did or why a CSV check appeared.
Use that failure as a comprehension test, not as a mandatory article outline.
Natural grammar and a clean analyzer report do not establish understanding.

Before the line edit, write a private explanation in ordinary language: what
question the article answers, why it matters, what was examined or supplied,
who or which tool did each relevant action, and what was learned. For an
experiment, distinguish the subject's behavior, the analysis tool's findings,
manual source interpretation, and a separate execution check. For other article
types, apply only the relevant questions; do not invent a test to fill slots.

Read the opening, headings, and each section as a first-time reader:

- Establish the subject and the actual task before commands, internal file
  names, acronyms, metrics, or a secondary experiment. Put optional reproduction
  steps after the explanation when installation would obscure the main point;
  keep a tutorial's necessary first action early when doing the task is its
  main promise.
- At each new example, test, or figure, make its connection to the current
  question understandable before showing the detail. A CSV check in an app
  investigation belongs because it tests the formatter found in the export
  code. It must not read as an unrelated lesson about punctuation. A product
  manual used to test PDF reading needs its selection reason before the brand
  and specifications: its model table and footnotes provide checkable answers.
  Before a quotation introduces additional product names, explain where those
  names came from and why their distinction changes the result. Supply the
  missing relationship, not a glossary of every term.
- Make headings identify the section's job for this reader. `내보내기 버튼에서
  저장 코드까지` can require unexplained implementation knowledge; `메모 앱을
  분석해 알아낸 것` names the finding. Do not imply an action that never
  happened: `메모 앱에 넣은 질문` can suggest a chat interface when the actual
  input was a folder path.
- Give the finding in plain words before detailed evidence. Keep the smallest
  code excerpt, input/output pair, or result table needed to understand and
  check it. Preserve omitted logs, file lists, commands, and detailed cases in
  `evidence.md` or artifacts rather than making the public article a work log.
- If the reader still cannot explain what happened and why, revise the
  explanation structure before improving cadence. Do not hide a weak bridge
  by adding `즉`, `쉽게 말하면`, or another summary of the same passage.

### Natural Korean and connected paragraphs

Prefer Korean that can be said aloud without translating abstract nouns back
into actions. Keep the established honorific voice, the actor where needed,
and particles that make relationships clear. Split a sentence when it hides
who did what; join fragments when separate sentences interrupt one thought.
Do not force casual endings, rhetorical questions, equal paragraph lengths,
or manufactured human anecdotes.

Read the end of each paragraph beside the start of the next. The next thought
must follow from an actual result, reason, unresolved question, example, or
needed distinction. If it introduces a new subject, explain why that subject
belongs here or move it. A connector alone cannot supply a missing reason.

Use the following examples to diagnose the pattern, not as replacement text
for every article:

| Problem in the REA draft | Better editorial decision |
|---|---|
| `앱의 모든 기능이 정확하다는 보증은 아닙니다.` | Remove the generic disclaimer. Beside the affected finding, state what was actually checked, such as a path read from code, and whether a real save was tested. Do not merely change `보증` to `보장`. |
| `이 분석만으로 파일 저장 성공을 확정할 수는 없습니다.` | Use a concrete scope sentence when it matters: `앱을 실행해 다운로드 폴더에 실제 파일을 저장해 보지는 않았습니다.` Keep untested permissions or disk failures close to this scope. |
| `모든 앱의 내보내기 기능을 평가한 결과로 확대할 수는 없습니다.` | Bound the observed result directly, for example `이 예제에서는 다섯 입력 모두 예상한 문자열로 변환됐습니다.` Preserve any consequential exception; omit a repeated blanket defense. |
| A section abruptly asks whether commas survive export. | Explain first that the investigated export function converts notes to CSV, then show that running this function checks the explanation against actual output. |

Do not polish away factual limits or turn source reading into actual app use.
The public prose need not narrate the editing agent's work unless material to
reader trust; keep actual test authorship and evidence internally accurate and
never attribute agent execution to the author.

Record representative structural and sentence repairs in `audit.md`, including
why a secondary check remains, what detail moved out of the body, and which
facts and boundaries were protected. The source reviewer must cold-read the
article before seeing this explanation.

## Pass 0: lock the reader-benefit contract

Use this pass for recommendation and benefit explainers aimed at
non-specialists. Record the following in `brief.md` and the revision result in
`audit.md`:

- the situation, discomfort, or decision the reader already recognizes;
- what the reader does not yet know about the subject;
- one intended reader;
- one plain recommendation and its useful consequence;
- the practical choice or use the article supports;
- evidence detail and adjacent benefits deliberately excluded from the article.

For comparisons, also record the author's stated current use, purpose of the
comparison, and any stated adoption or switching intent in `brief.md`. Mark
unstated intent as unknown. A request to compare products does not establish
an intention to switch. Preserve favorable and unfavorable evidence for each
product; keep the author's preference distinct from measured performance.

Reject a title or opening that assumes the reader already knows a folk
association, search habit, nutrient, metric, feature, or mechanism. `붓기에
팥물을 찾는다면` assumes a connection that a first-time reader may not know;
name the recognizable problem and why the subject is worth recommending
instead. Do not broaden the reader to everyone who might benefit after research
reveals additional facts.

Within the first three publishable sentences, a recommendation or benefit
explainer should make the intended reader, recommendation, and useful
consequence understandable in ordinary language. This is a comprehension gate,
not a fixed sentence template. Explain the practical effect before asking the
reader to interpret `칼륨`, `식이섬유`, a benchmark, a feature name, or an
internal mechanism.

### Build an opening that moves

Begin, without a greeting, from a concrete decision or encounter that
belongs to the subject. Those first one or two sentences double as the search
description that Tistory extracts from the body, so they must name the subject
and point to the answer within about 120 characters; follow the description
rules in `standards/editorial-standard.md`. Depending on the article, that may be choosing an
ingredient at a meal, comparing two labels in a shop, looking for a setting,
or facing a specific failure. Use only a situation that can be stated honestly;
do not turn a plausible reader scene into the author's personal experience.

Let the opening move through four beats when they help the reader:

1. the recognizable moment in which the subject becomes relevant;
2. the expectation, rumor, tradeoff, or confusion that appears in that moment;
3. the practical answer, default choice, or easiest action in ordinary words;
4. the precise boundary that separates that useful answer from an overstated
   claim and explains why the article is worth reading.

These are reasoning beats, not four mandatory sentences or paragraphs. Combine
or reorder them when the topic reads better another way. The opening should
feel as though one thought causes the next: the situation raises the question,
the answer changes what the reader should do, and the boundary shows what not
to infer.

Reject the opening and rewrite it when:

- it starts by inventorying search results, public claims, features, or source
  findings in the abstract even though a concrete reader decision is available;
- it uses `결론부터 말하면` as a mechanical hinge between setup and answer;
- it compresses the whole article into an executive summary instead of giving
  one useful answer and one reason to continue;
- it repeats the practical answer in a second paragraph as a maxim such as
  `이 주제의 장점은 A보다 B에 있습니다`;
- its first sentence could introduce many unrelated subjects after swapping one
  noun, or its scene has no causal link to the recommendation;
- it adds cinematic detail, emotion, dialogue, or a personal anecdote that is
  not supported by the article's evidence.

Prefer ordinary objects and direct actions over abstract setup. A meal, product
label, settings field, or error message is useful only when it naturally
creates the article's actual question. Do not force a shopping or daily-life
scene into research reports, breaking news, or other subjects whose clearest
opening is a concrete event, result, or decision.

For a simple lifestyle explainer, begin with three stage-level jobs: why the
recommendation fits, how to choose or use it, and who needs a material caution.
This is a default, not a quota. Add a section only when it changes a separate
reader decision; merge background, mechanism, or evidence detail that merely
supports an existing job.

### Lock the topic boundary

For a disease, cause, prevention, or another broad explainer, write the small
set of questions that the public title and opening naturally create. Give each
question one owner section and list adjacent topics that will stay out. Do not
copy a source taxonomy, clinical guideline, product feature list, or category
template into the outline merely because the material is accurate.

Apply the topic-link test to every heading and practical paragraph:

- What exact question from the title or opening does this answer?
- What subject-specific cause, evidence, tradeoff, warning, or next decision
  connects the advice to this article?
- Could the paragraph be pasted unchanged into a generic article for the same
  demographic or category?

If the last answer is yes and the first two have no concrete answer, remove the
paragraph or rewrite it around the missing connection. For example, a dementia
article should not become a checklist for healthy ageing; exercise, blood
pressure, hearing, or diet belongs only when the prose explains how it changes
the reader's dementia-risk judgment. This is a scope test, not a ban on
foundational health advice.

## Pass 1: rewrite the heading strip

Read only the title and headings. For each heading, write its one reader job in
private: identify, choose, act, compare, verify, recover, or decide. A heading
passes only when its wording names that job naturally and the section fulfills
it.

Reject or rewrite a heading when:

- it uses `A가 아니라 B` to create importance instead of naming the useful
  distinction directly;
- it compresses a whole explanatory sentence into a headline;
- it stacks several abstract nouns or middle-dot items where one plain object
  and verb would be clearer;
- it joins two separable decisions with `와/과`, `및`, `~하고`, or a balanced
  pair merely to make the outline look complete;
- it says `정체`, `구조`, `기준`, `활용`, `살펴보기`, or another reusable label
  without the subject and practical consequence;
- it promises a broader scope than the section actually covers.

Do not solve this by turning every heading into a question or an imperative.
Use the form the section needs: a concise noun phrase, a direct action, a real
reader question, a finding, or a bounded decision. Keep a conventional heading
when it is the clearest navigation.

The Grok draft illustrates the diagnosis, not mandatory replacements:

| Mechanical surface | Why it failed | Better direction |
|---|---|---|
| `Grok Bot은 답변이 아니라 앱 안의 결과를 만드는 도구` | contrast frame plus sentence-shaped explanation | name the concrete difference: `Grok과 Grok Bot은 무엇이 다른가` |
| `처음 맡길 일은 수집·정리·초안 만들기` | compressed noun list | give the first decision: `처음에는 초안까지만 맡겨 보세요` |
| `7일 체험 제공 여부 확인과 데스크톱 앱 설치` | two jobs and bureaucratic nouns | choose the real section scope or split the jobs |
| `첫 지시는 목표·자료·완료 조건·금지 행동까지` | four-item label with an omitted verb | state what the reader should put in the request |
| `전송·결제·변경은 승인 뒤로 남기기` | unnatural nominal ending | name who approves the consequential action |

After rewriting, read the strip aloud. It should sound like one article moving
through changing reader needs, not seven slogans built from the same mold.

## Pass 2: break AI-template sentence frames

First apply the direct-statement rule below. Then review these other patterns
in context; their keywords alone do not determine whether a sentence passes:

- rhetorical escalation such as `A를 넘어 B` and `A에 그치지 않고 B`;
- repeated `~하는 순간, ~이 됩니다` or `~하면, ~이 됩니다`;
- generic `우리` that turns a bounded observation into a universal claim;
- comma chains that hide the actor and action;
- unsupported grand adjectives such as `혁신적인`, `효율적인`,
  `지속가능한`, `명확한`, `강력한`, or `획기적인`;
- roadmap and presenter phrases such as `이번 글에서는`, `오늘은`,
  `차근차근 살펴보겠습니다`, `알아보겠습니다`, and `함께 보겠습니다`;
- empty emphasis such as `핵심은`, `중요한 점은`, `가장 큰 차이는`,
  `주목할 점은`, or `여기서 한 단계 더 나아갑니다` when the following
  sentence can state the fact directly;
- repeated soft judgments such as `~하는 편이 좋습니다`, `~할 수
  있습니다`, and `~할 필요가 있습니다` where a direct observation,
  recommendation, or limitation is available;
- an explanation followed by `즉`, a bold takeaway, a list, and a closing
  recap that all restate the same point.

Replace the frame, not only the trigger word. Name an actor and direct verb,
show the condition that changes the recommendation, or delete the sentence
when the neighboring evidence already carries the meaning. Preserve a
factual difference by stating each relevant result or condition directly.

Do not mechanically vary connectors or endings. A paragraph may start without
a connector when the heading or previous sentence already establishes the
relationship. Let sentence length change with the amount of thought. Split a
comma chain when its actor, action, or result becomes hard to say aloud.

### Direct statements without rhetorical reversals

In public article prose, do not introduce a point by inventing an expectation
and then denying it. Rewrite rhetorical frames such as `A가 아니라 B`,
`단순히 A는 아닙니다`, `A라고 해서 B는 아닙니다`, `A했을 때 B라는 뜻은
아닙니다`, and `중요한 것은 A가 아니라 B입니다` even when they occur only
once. State the intended fact, condition, or judgment immediately. Do not
replace one reversal frame with another or silently move it to a heading,
caption, table, or closing.

A factual negative may be the whole useful answer: `이 API는 음성 입력을
지원하지 않습니다.` Keep that direct wording when accurate. If the question
is whether two things are equivalent, `두 기능은 같지 않습니다` can state
the answer directly. Do not preface either answer with an imagined reader
mistake or an extra `~라고 해서` clause. Preserve exact quotations and code.

Remove defensive judgments such as `단정할 근거는 없습니다`, `확정할 수는
없습니다`, and `확대 해석해서는 안 됩니다`. When a boundary changes the
claim, state the actual source, language, period, setting, or missing evidence
and its practical consequence beside that claim. When the sentence adds no
needed boundary, delete it. Do not add `결과가 다를 수 있습니다` mechanically;
name the relevant condition. Preserve consequential factual limits and safety
warnings without surrounding them with a rhetorical rebuttal.

These examples diagnose the decision; do not copy them as a fixed template:

| Rewrite or remove | Direct wording when supported |
|---|---|
| `영어권 개인 후기이므로 한국어 문장 품질까지 더 낫다고 단정할 근거는 없습니다.` | `영어권 사용자의 후기라 한국어로 글을 쓸 때는 결과가 다를 수 있습니다.` |
| `Argon 후기는 일반 공개 후 약 2주 동안의 초기 반응으로 읽어야 합니다.` | `일반 공개 후 약 2주 동안 올라온 후기를 참고했습니다.` |
| `API 가격이 낮다고 해서 모든 작업에서 더 좋은 모델이라는 뜻은 아닙니다.` | State the observed price and performance separately: `Argon의 API 단가는 더 낮고, 종합 평가 점수는 두 모델이 같습니다.` |
| `Astra는 단순히 코드를 작성하는 모델이 아닙니다.` | Name the supported capability directly: `Astra는 여러 파일의 코드를 수정하고 도구를 실행할 수 있습니다.` |

Review the rhetorical function as well as the wording. A clean keyword scan
does not pass a sentence that still invents a misconception to refute it.

### Concrete predicates instead of abstract nominal judgments

In Korean reader-facing prose, state what the reader should check, what the
product does, or what the evidence suggests. Rewrite a sentence when an
abstract noun phrase such as `도입 판단의 첫 조건입니다`, `선택의 핵심
기준입니다`, or `활용의 출발점입니다` merely labels an action or judgment
that a verb would express more clearly. Such labels can hide the actor and
action and add an unsupported priority such as `첫` or `핵심`.

| Abstract label | Direct wording when supported |
|---|---|
| `현재 활성화할 수 있는 계정인지가 도입 판단의 첫 조건입니다.` | `내 계정으로 지금 이용할 수 있는지 확인해야 합니다.` |
| `이 차이는 제품 선택의 핵심 기준입니다.` | Name the actual choice and reason, such as `기존 로컬 Codex 작업을 이어가려면 Dots의 지원 범위를 확인하세요.` |

The defect is the unnecessary noun-centered framing, not the copula
`~입니다` or every occurrence of `조건`, `기준`, or `판단`. Keep ordinary
definitions, actual eligibility requirements, and explicitly defined
evaluation criteria. Preserve the original force: a tentative interpretation
may use `중요해 보입니다`; a documented requirement may use `필요합니다` or
`확인해야 합니다`. Do not soften every conclusion or turn every closing into
an instruction.

Read the whole closing after the rewrite. If the sentence only repeats an
earlier eligibility check and the article's question has already been
answered, remove it or end with the supported judgment the reader came for.
Do not invent a `첫 조건` or `출발점` merely to make the ending sound complete.

## Pass 3: run the new-information test

Make a private reverse outline in `audit.md`. Give each paragraph one primary
job and one new unit it contributes:

- fact or observation;
- evidence or example;
- action or prerequisite;
- comparison or decision rule;
- limitation or exception.

Delete or merge a paragraph when removing it loses none of those units. A
sentence that only announces the next section, says the topic is important,
repeats the heading, paraphrases a table, or summarizes the previous paragraph
does not count as new information. A final synthesis that compares findings
across separate tests and answers the title's question has a different job;
assess it by the criteria below rather than rejecting it as repetition.

For a recommendation or benefit explainer, each retained paragraph must also
help the reader answer at least one of these questions: `나에게 왜 필요한가`,
`무엇을 선택하거나 해야 하는가`, `어느 정도 기대할 수 있는가`, or `언제
조심해야 하는가`. Research effort does not earn publication space by itself.
Keep the smallest representative number or comparison that changes the answer;
move supporting detail to a table or `evidence.md`. Do not repeat the same
number in a table, explanatory paragraph, summary box, and later recap.

For a broad explainer, `generally useful` is not new reader value by itself.
Each practical paragraph must also pay one title-created question and make its
subject-specific link explicit. When adjacent recommendations add no new cause,
tradeoff, warning, or decision, compress them behind the strongest
representative action or leave them in `evidence.md`.

For every central claim and action, name one owner section in the audit. A
later section may depend on it or refer back briefly, but must not explain the
same cause, procedure, evidence, and caution again. This ownership check is
semantic; the prose analyzer cannot perform it.

Pay special attention to safety boundaries. Keep a consequential warning close
to the action it limits. Do not repeat the full `draft first, approve later`
argument in the opening, use-case section, prompt section, approval section,
and closing. Choose the main section, then keep only the short reminder needed
to make another step safe.

Preserve the shortest complete explanation for troubleshooting: cause,
condition, next action, and material exception when each applies. Compression
is not permission to remove the branch that a reader needs to succeed.

## Pass 4: compress the edges and read aloud

The opening must earn the first screen. Give the reader the plain identity,
useful consequence, or first safe action without a presenter roadmap. Do
not open with a greeting; new posts no longer use one. Move a caveat
beside the claim it qualifies unless the caveat changes whether the reader
should continue at all.

Do not create a standalone `효능의 한계`, `주의할 점`, or `오해와 진실`
section merely to display defensive completeness. Put one precise evidence
boundary beside the claim it narrows. Keep a separate caution section only when
the reader must make a distinct safety decision, and preserve every material
medical, legal, financial, security, or operational warning even when the
article is being compressed.

### End on the answer

본문과 캡션을 읽으며 독자가 답을 얻는 문장에 표시한다. 그 뒤에 붙인 말이 답의 정확성이나 안전에 꼭 필요한지 판단한다. 꼭 필요한 조건은 해당 결과나 행동을 설명할 때 한 번만 밝힌다. 검수자의 걱정, 확인하지 않은 환경과 남은 과제를 관성적으로 붙인 문장은 삭제한다. 소제목을 새로 붙이거나 다음 계획으로 돌려 쓰더라도 같은 기준으로 검토한다.

- “실제로 iPhone을 가로로 쥐었을 때 엄지로 상점 버튼을 누르기 편한지는 아직 확인하지 못했습니다.” 같은 사족은 삭제한다. 모바일 조작감에 관한 주장을 추가하지 않는다.
- “Mac 개발 빌드에서 구매부터 잠수까지 자동으로 테스트했습니다. 상점에서 산 진주 발사기를 장착하고 잠수하니 무기 카드에 적힌 대로 레벨 4로 시작했습니다.”에서 멈춘다. “실기기에서의 확인은 다음 과제로 남겨 뒀습니다.”를 덧붙여도 반려한다.
- “수정 전 사진 자리에 물음표가 떴습니다.”는 다시 작업한 이유를 설명하므로 그 과정에서 다룬다. 실패가 핵심 결과인 실험도 관찰한 사실로 끝낼 수 있다.
- 안전에 영향을 주는 금기나 적용 조건, 독자가 요청한 한계 분석은 필요한 위치에서 명확히 설명한다. 내부 메모에만 감춰서 의미를 바꾸지 않는다.

자동 검사는 명백한 패턴을 찾는다. 지적된 문장을 동의어로 바꾸는 데 그치지 말고, 글 전체에서 같은 기능을 하는 문장을 직접 다시 읽는다.

A decision guide should settle the reader's decision. Do not repeat the
article outline, copy the comparison table into prose, or restate every safety
rule. Finish with the supported answer to the question the reader came with.
Include a next check only when it is needed for this article's actual task.

### Results that answer the title

For an experiment or comparison, decide what the title asks the reader to
judge before choosing the closing. When results are spread across sections,
a compact table of the tested item, observed outcome, and verdict can provide
the needed synthesis. Preserve partial success, exceptions, and the tested
scope; do not turn a few cases into an overall accuracy percentage or model
ranking. Put the item and verdict before long details when horizontal mobile
scrolling would otherwise hide the judgment.

End with the supported answer, not an automatic prompt list or generic tips.
Retain practical examples when the author requests them or they serve the
article's actual purpose, but do not let them displace that answer. This is
permission for one useful synthesis, not a required table or closing template
for every post. Do not repeat the table's rows again in the following prose.

Do not abandon the comparison's findings with `직접 써 보고 결정하세요`,
`해결하지 못했던 작업을 다른 모델에도 맡겨 보세요`, or a generic section
about choosing a subscription. Connect the answer to the evidence already
presented. If the evidence leaves the choice unresolved, name the specific
unresolved difference. Recommend a personal test only when the article is
about testing or identifies a concrete user-dependent condition and explains
what observation would change the decision. A test suggestion cannot replace
the article's supported answer.

Keep observed strengths, task-specific recommendations, and a subscription or
product-switching recommendation separate. Praise for one feature does not
establish an overall reason to migrate. Recommend trying, adding, or replacing
a product only when it serves the stated reader or author purpose and the
evidence supports that action. Do not turn a comparison into an adoption pitch
by adding `기존 제품을 쓰면서 새 제품도 써 보세요`. In the Argon/Astra case,
the author already used Astra and stated an intention to keep using it;
preserve Argon's strengths and that stated decision without inventing hands-on
experience or treating the preference as proof of Astra's overall superiority.
Do not carry this product preference into unrelated articles.

Read the complete article aloud in spirit. Mark passages that sound like a
press release, lecture script, generated checklist, or perfectly balanced
three-part cadence. Revise only where the wording hides the article's actual
judgment. Do not add spontaneity for its own sake.

## Final connected-Korean read

After structure, density, and normal prose polish are complete, read the whole
current source in order as the last writing step before source review or draft
handoff. Earlier checks can leave individually correct sentences that do not
sound natural together; an analyzer inventory or a “polished” label cannot
establish this pass.

Read adjacent sentences together inside each paragraph, then each paragraph's
ending with the next opening. Check what the second thought does to the first
and whether particles, references, word choice, and cadence express that
relationship. Repair the passage, not isolated words. A genuine additive
relationship may need `또한` or `도`; do not mistake the ban on connector-only
repairs for a ban on useful connectors, or insert them where no relation exists.

Use the author's corrections as contextual calibration, not substitution rules:

- When a concern ending in `곤란하니까요` is followed by a second parallel
  concern, `또한 … 와닿지도 않습니다` can carry the addition more naturally
  than an unmarked `… 와닿지는 않습니다`. Read both complete sentences to
  decide whether addition, contrast, or another relationship is actually meant.
- In ordinary software work, `개발 작업` may fit where `개발 과제` sounds like
  a university assignment. Keep `과제` when an actual assignment or defined
  challenge is meant; this is a register decision, not a banned-word list.

Keep enough context for the fact and its consequence to make sense. Join
choppy single-sentence fragments when they carry one thought; do not replace
them with formal labels such as `확인할 항목으로 남습니다`. State the actual
remaining question or action naturally. Remove obvious disclaimer filler and
habitual repeated phrasing without deleting a consequential limit. Preserve
meaning, numbers, conditions, citations, quotations, and test authorship.

In `audit.md`, quote representative actual before/after sentence pairs or
paragraph boundaries and explain the relationship repaired and the meaning
preserved. Include the neighboring wording, not only a token replacement.
If no repair is needed, quote a representative inspected passage and explain
why its flow works; do not invent a change to satisfy the record. This evidence
samples a complete read, not permission to inspect only the sampled passages.

The independent reviewer must first read the source without these notes and
describe, using actual passages, how one thought leads into the next and where
the reading catches. A list of labels such as “natural / pass” or analyzer zero
is not a cold-read account. Return awkward seams or register to prose polish,
then repeat this final read after the revision before recording the source pass.

## Required audit and independent gate

Record:

- the reader-benefit contract, including the reader's knowledge baseline and
  deliberately excluded detail when this pass applies;
- the opening's concrete situation, resulting tension, practical answer, and
  evidence boundary, plus any abstract summary or repeated conclusion removed;
- for broad explainers, the title-created question map, excluded adjacent
  topics, and topic-link test decisions;
- the original and selected heading strip, with the job of each section;
- representative template frames removed or justified;
- representative rhetorical reversals and defensive caveats removed or made
  concrete, with any material boundary preserved;
- for comparisons, the connection from findings to the closing judgment and
  the author's stated intent, including any justified self-test or switching
  recommendation;
- paragraphs deleted or merged by the new-information test;
- representative numbers or evidence detail moved out of repeated prose;
- caveats kept beside their claims and any separate safety section justified by
  a distinct reader decision;
- the owner section for every repeated central claim or action;
- facts, caveats, and branches protected during compression;
- any remaining passage the source reviewer must challenge.

The independent reviewer must cold-read `article.md` before reading these
notes. A polished article still fails when the reviewer can point to an
awkward heading, generic roadmap, empty paragraph, repeated takeaway, or
over-balanced rhythm that the audit declared acceptable without evidence.

