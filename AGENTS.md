# dev.log workspace guidance

## Mission

This repository is the working archive for the Korean Tistory blog `dev.log`.
The editorial identity is **추측 대신 검증(Tested, not guessed)**. A polished
summary of public sources is not enough: monetized posts need a reproducible
test, artifact, dataset, log, screenshot, observation, or explicit decision
framework that belongs on this blog.

## Start every blog task here

- By default, continue drafting, revisions, authorized publication and Git delivery
  for one article in the same agent session (Codex or Claude Code), within the approved model and scope.
  A coordinating assistant returns the task to that session instead of publishing
  independently. If continuity or the approved format cannot be preserved, report
  the mismatch before using another route.
- Use `.agents/skills/dev-log-rich-post-workspace-v2/SKILL.md` as the default
  orchestrator for new complete posts and revisions of v2 posts. This
  repository instruction selects v2 even when the user does not name a skill.
- Continue existing `format: rich-post` bundles with
  `.agents/skills/dev-log-rich-post-workspace/SKILL.md` unless the user asks
  to migrate them. Do not silently convert a v1 bundle to v2.
- For a limited request such as research, prose editing, or image review,
  load only the owning specialist and its applicable validator. Respect an
  explicit request for a plain Markdown artifact.
- The selected orchestrator loads writing, prose-polishing, image creation,
  and validation skills directly. It owns the media manifest, responsive QA,
  publication handoff, and Git delivery; no additional base orchestrator is
  required.
- Treat every Git-tracked `.agents/skills/dev-log-*` directory as the only
  editable copy. For global Codex discovery, link all of them with
  `scripts/link_codex_skill.sh`; do not maintain copied skills under
  `~/.codex/skills/`. Claude Code discovers the same directories through the
  tracked `.claude/skills` symlink and reads this file through `CLAUDE.md`.
- Treat `standards/` as the editorial source of truth.
- Read `standards/editorial-standard.md` for every writing or editing task.
- Read only the additional category, image, memory, or Reflections guide that
  the selected stage skill routes you to.
- Treat `standards/image-art-direction.md` as the Git-tracked source of truth
  for public-facing blog image quality. A built-in or globally installed image
  skill is an execution dependency, not the canonical blog standard.
- Inspect the complete post bundle and user-provided material before planning.
- Treat an unqualified request to write about a topic as an end-to-end
  complete-post request. Do not stop at research, an outline, or a text draft
  unless the user explicitly limits the scope.
- Do not finish a complete dev.log post in a projectless scratch directory.
  Create or update its bundle in this repository, pass every independent gate
  required by the selected format, render the ready article, commit the
  completed bundle, push it to `origin/master`, and verify the remote commit
  unless the user explicitly requests local-only work or the push is blocked.

## Dedicated agent session for active v2 articles

Start one Codex or Claude Code session in this checkout for one article. Read the tracked v2
orchestrator first. For a new article use its v2 initializer to scaffold the
bundle, then bind the session immediately. For revisions bind the existing
bundle before editing. Use the following from the repository root:

```bash
v2=.agents/skills/dev-log-rich-post-workspace-v2
post=posts/YYYY-MM-DD-slug
python3 "$v2/scripts/skill_session_v2.py" read "$post" "$v2/SKILL.md"
python3 "$v2/scripts/skill_session_v2.py" check "$post" draft
```

The check lists missing document paths. Run `read "$post" <path>` for each
one and read the complete output in this session, continuing any truncated
output from the actual file. Rerun the check until it exits 0 before writing
the brief or prose. Read each subsequent specialist and routed reference
before doing its work. When an infographic is routed, read its selected creator
and independent validator. The `diagram-design/SKILL.md` argument resolves
under the Codex or Claude skills directory. Independent reviewers retain their own roles.

For draft handoff (including chat), use
`python3 "$v2/scripts/skill_session_v2.py" handoff "$post"`; this emits
`article.md` only after the source-stage reads pass. Use `check "$post" render`
before local previews, `editor` before entering the Tistory editor, `qa` before
final browser QA and `publish` immediately before the approved publish click.
Pause on failure.
The coordinating assistant returns the work to the article session for these
checks. The article-specific author approval and existing QA gates still apply.

Receipts in ignored `work/skill-session-v2/` bind the agent session, bundle,
canonical document paths and SHA-256 of the bytes shown. The helper relies
on the runtime's session id: `CODEX_THREAD_ID` under Codex,
`CLAUDE_CODE_SESSION_ID` under Claude Code, or an exported
`DEVLOG_SESSION_ID` when neither is set. A new session must read the files again.
The v2 source recorder, renderer, editor queue and finalizer enforce the
relevant checks in code. Chat replies, direct filesystem edits and browser
clicks depend on following this entry procedure. Anyone controlling the
local files or environment can forge a receipt, and displaying a file does
not establish comprehension or independent review. Generic archive checks
remain available without an active writing session.

## Repository model

- One post lives in `posts/YYYY-MM-DD-slug/`.
- Keep `brief.md`, `evidence.md`, `article.md`, `audit.md`, `assets/`, and
  `artifacts/` together. Do not split drafts and published posts into separate
  trees.
- Track lifecycle in `article.md` frontmatter:
  `planning -> researching -> drafting -> reviewing -> ready -> published`.
- Preserve original test inputs, outputs, screenshots, and logs in
  `artifacts/`. Never present an agent-run (Codex or Claude) test as the author's personal test.
- Store generated publishable images in `assets/`. A complete post needs at
  least one inspected final image.
- `archive/legacy-claude/` is read-only historical material. Do not treat it as
  verified evidence or a current template.
- `dist/` is disposable Tistory HTML and is not tracked.

## Useful commands

```bash
python3 .agents/skills/dev-log-rich-post-workspace-v2/scripts/init_bundle_v2.py my-post \
  --title "제목" --category Log --subcategory "개발 · 디지털"
python3 scripts/blog.py check posts/YYYY-MM-DD-my-post
python3 scripts/blog.py check --all
python3 scripts/blog.py render posts/YYYY-MM-DD-my-post
python3 -m unittest discover -s tests -v
```

Use Python's standard library only. When changing scripts, run the full unit
test suite and `python3 scripts/blog.py check --all`.

## Non-negotiables

- Never invent facts, quotations, scripture, sermon claims, first-person
  experience, test results, or sources.
- Research current, medical, financial, legal, product, pricing, benchmark, or
  other unstable claims before drafting. Prefer primary and official sources.
- Keep body prose in consistent Korean honorific style. Titles and headings
  must not end in `~다`.
- Do not reintroduce rigid legacy rules such as a fixed character count,
  uniform paragraph or sentence lengths, a mandatory number or shape of
  headings, a bold-emphasis quota, a mandatory table, or a generic disclaimer.
- For `dev-log-rich-post-workspace-v2`, follow its
  author-approved direct-publication workflow. After the author approves the
  specific article and says to publish (for example, `올리자`), the agent uses the
  runtime browser (Codex in-app browser or Claude in Chrome) to attach images, enter the approved article, preview,
  publish, and confirm the successful publication and article URL. The author
  handles post-publication checks; do not run additional live layout, image,
  theme, or title/cover-contrast checks or repairs unless explicitly requested.
  Drafting alone is not publication approval.
  Other workflows stop at paste-ready HTML unless the user instructs otherwise.
- Retain a user-facing `<slug>-tistory-fragment.txt` file containing only the
  exact publication HTML. For direct v2 publication, the live article URL is
  the primary final link and the exact submitted TXT is the backup. Other
  workflows make the TXT primary.
- A Git push to this workspace is part of the archive workflow and is not a
  Tistory publication. For direct v2 publication, keep `status: ready` until the
  browser confirms publication and provides the article URL, then set
  `published`; a separate live-page inspection is not required. Other workflows
  retain their own publication requirements.
- Do not mark a post `ready` or `published` while TODOs, unresolved evidence,
  missing first-party value, or a missing final image remain.

## Definition of done

A complete-post request is done only when the prose-polishing stage has removed
reusable title, heading, and paragraph-flow templates without changing the
evidence, the article validator passes, strong claims have evidence and
limitations, first-party value is visible, paste-ready HTML is rendered, the
task is committed, `origin/master` contains that commit, and remaining
uncertainty is reported plainly. A standard post also requires a validated hero
and an infographic pass or `not_applicable`. A `rich-post` instead requires a
validated lead visual, resolved media manifest, full preview and Tistory
fragment, two verified CDN fetches, and separate creator and independent
responsive inspection at the required desktop and mobile profiles; a generated
lead still requires the hero validator.
