---
name: dev-log-article-validation
description: Independently validate written dev.log post bundles and rendered Tistory HTML. Use for editorial review, evidence and authorship checks, Korean sentence quality, metadata and lifecycle status, blog.py checks, Tistory rendering, mobile table or code layout, repository regression tests, or ready-state decisions. Validate the article separately from hero and infographic quality and do not perform Git delivery.
---

# dev.log article validation

Act as an independent gate for the written post and its rendered HTML.

## Load context

1. Resolve the canonical repository as the directory three levels above this
   skill directory.
2. Read `standards/editorial-standard.md` and
   `standards/category-guides.md` completely.
3. Cold-read `article.md` alone first. Describe what the intended reader can
   now explain, decide or do and point to the passage that enables it. Then
   read every file in the target post bundle that affects publication.
   For `format: rich-post-v2`, follow
   `../dev-log-rich-post-workspace-v2/references/source-freeze-v2.md` and
   return the source decision while still `reviewing`.
4. Read applicable category-specific guides.
5. If `article.md` uses `format: rich-post`, also read
   `../dev-log-rich-post-workspace/references/rich-post-format.md`,
   `../dev-log-rich-post-workspace/references/media-manifest.md`,
   `../dev-log-rich-post-workspace/references/remote-media.md`, and
   `../dev-log-rich-post-workspace/references/responsive-qa.md`. Independently
   validate the prose and evidence first, then the final media and responsive
   candidate before reporting a final pass.
6. Treat existing checkmarks as claims to verify, not evidence.

## Source audit

- **필수** 문단, 절, 캡션과 글 전체에서 답을 전달한 뒤에 미검증 사항이나 불편, 아쉬움, 예외, 추후 과제를 뒷말로 붙이지 않는다. 참고 자료 직전 두 문단은 따로 다시 읽는다. 한 곳이라도 발견하면 수정한다. 검수 기록은 내부에 남기고, 판단과 안전에 필요한 조건은 관련 주장 안에 명시한다. 글의 주제인 실패나 부정적인 결과는 정확히 전달한다.

Read the article from the first sentence to closing and verify:

- title and headings match search intent, repository syntax, and the applicable
  category-specific title pattern; their sequence follows this post's actual
  event or argument and does not rely on reusable labels alone;
- a new or newly drafted post does not start with a greeting, and its first one
  or two sentences work as the search description (`standards/editorial-standard.md`);
- the opening gives context and the retained conclusion early;
- a new or materially revised Bible-character opening uses a short,
  character-specific bridge before its canonical passage, remains clear to a
  reader who missed earlier installments, and carries one passage-grounded
  observation or question into the body without an abrupt jump straight
  into the quote or a complete answer in the setup;
- any scripture used for that opening matches the named translation and
  immediate context, follows the applicable quotation format, and introduces
  no motive, emotion, or missing action that the passage does not state;
- unfamiliar terms, methods, metrics, and labels appear before dependent
  results;
- the full explanation or decision chain is present;
- recommendations state their scope, evidence, exceptions, and limitations;
- claims map to `evidence.md` and primary sources where needed;
- agent-run (Codex or Claude) work is not presented as the user's personal experience;
- apply “Reader outcome and provenance” in the standard. Reconstruct the
  added insight from the underlying source or raw result and check the
  credited actor, method, AI disclosure decision and limits against it.
  Return `revision_required` for a summary alone, overstated experience,
  or a promised answer that depends on the brief or another search. Report
  the specific gap. On pass, supply the body passage, matching evidence
  excerpt and reasoning in the review handoff;
- headings pass the subject-substitution test unless a conventional label
  genuinely improves navigation;
- each paragraph seam carries a concrete cause, consequence, contrast, time,
  example, question, or deliberate reset instead of a connector-only bridge;
- 존대어, Korean sentence hygiene, paragraph flow, sentence rhythm, tables,
  emphasis, and closing follow the editorial standard;
- noun-centered labels such as `도입 판단의 첫 조건입니다` do not replace a
  clearer action or supported judgment. Return unnecessary abstract framing
  and unsupported priority words to prose polish, including in the closing;
  preserve ordinary definitions, real conditions, and justified criteria;
- prose polishing did not change numbers, sources, code, tables, test
  authorship, uncertainty, or limitations and did not invent human signals;
- unresolved facts, TODOs, invented details, and unsupported certainty are
  absent;
- image decisions, validator results, placement, alt text, and remaining risks
  are honestly recorded in `audit.md`.

Report `revision_required` with exact evidence when a defect exists. Return
evidence, method, or explanation-structure defects to the writing stage and
title, heading, opening-bridge flow, rhythm, or empty-prose defects to the
prose-polishing stage. Return an unsupported opening scene, quotation, or
textual question to the writing stage. Rerun prose polish after any material
writing revision, then rerun the full affected audit.

## Automated and rendered validation

For each changed standard post run:

```bash
python3 scripts/blog.py check <post-directory>
python3 scripts/blog.py render <post-directory>
```

For a `rich-post`, run the normal bundle check and its dedicated source-to-page
renderer while the article remains `reviewing`:

```bash
python3 scripts/blog.py check <post-directory>
python3 .agents/skills/dev-log-rich-post-workspace/scripts/check_rich_post.py \
  <post-directory>
python3 .agents/skills/dev-log-rich-post-workspace/scripts/render_rich_post.py \
  <post-directory>
```

After final HTTPS media URLs and responsive QA artifacts exist, independently
verify the actual CDN bytes, rerun the strict rich-post gate, and render a fresh
remote-media candidate into the independent directory:

```bash
python3 .agents/skills/dev-log-rich-post-workspace/scripts/remote_media.py \
  verify <post-directory> --by "<actual independent reviewer>"
python3 .agents/skills/dev-log-rich-post-workspace/scripts/check_rich_post.py \
  <post-directory> \
  --require-publish-urls --require-remote-verification
python3 .agents/skills/dev-log-rich-post-workspace/scripts/render_rich_post.py \
  <post-directory> \
  --require-publish-urls \
  --preview-media-source remote \
  --output-dir <post-directory>/artifacts/qa/independent-rendered
python3 .agents/skills/dev-log-rich-post-workspace/scripts/capture_rich_qa.py \
  <post-directory> \
  --mode independent \
  --by "<same actual independent reviewer>"
```

Inspect the actual rendered Tistory HTML at a natural reading width. Verify
heading rhythm, paragraphs, table wrapping, code scrolling, links, and intended
manual image positions. For a final `rich-post` candidate, reopen the recorded
1280, 390, and 360 CSS-pixel views; compare the page with
`artifacts/qa/rich-post.json`; inspect every figure and GIF fallback; verify
page overflow, heading-targeted TOC links, one preview H1, zero fragment H1s,
and the absence of local paths or placeholders. The capture helper must create
the separate independent screenshots and browser receipt; record only the
remaining human visual decisions, then run
`record_rich_final_validation.py` and the rich checker with
`--require-independent-pass`. Do not accept the orchestrator's recorded pass
without reproducing it. If a real browser or network is unavailable, return
`revision_required`; never infer a pass.

When scripts, templates, standards, or skills change, also run:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/blog.py check --all
```

When a skill changes, run the skill-creator `quick_validate.py` against every
affected skill and confirm `agents/openai.yaml` still matches its purpose.

## Ready decision

For a standard post, set `status: ready` only when:

- the article source and rendered HTML pass;
- `dev-log-hero-validation` records `pass`;
- `dev-log-infographic-validation` records `pass` or `not_applicable`;
- the audit contains observed review evidence and no known material defect.

For a `rich-post`, first return a source-level `pass` while it remains
`reviewing`. Return a separate final-page `pass` only after independently
reproducing the strict media and responsive checks above and writing
`artifacts/qa/independent-final-page.json`. The rich-post orchestrator may set
`ready` only after that final-page pass, generated-lead hero validation when
applicable, and infographic validation or `not_applicable`.

Otherwise keep `reviewing`. Record each finding as
`problem -> revision -> re-verification`.

## Handoff

Return the commands, results, rendered artifact, remaining risks, and stage
result (`pass` or `revision_required`) to the selected workspace orchestrator.
Do not create images, commit, or push.
