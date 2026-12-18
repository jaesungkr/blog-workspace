# Claude Code entry point

`AGENTS.md` is the single source of repository instructions for both Codex
and Claude Code. Do not duplicate its rules here.

@AGENTS.md

## Claude Code adapters

- Skills: `.claude/skills` is a tracked symlink to `.agents/skills`, so the
  same `dev-log-*` and `max-txt2img` skills load here. Edit only the files
  under `.agents/skills/`.
- Session receipts: `skill_session_v2.py` uses `CLAUDE_CODE_SESSION_ID`. If
  your Claude Code build does not set it, export one id per article session
  before the first `read`, for example `export DEVLOG_SESSION_ID=$(uuidgen)`.
- Publication: use Claude in Chrome (the author's signed-in Chrome) as the
  runtime browser and set `publication_mode: claude-in-chrome` in
  `workflow-v2.json`. All approval, native-attachment and no-hidden-API rules
  in the v2 skill still apply.
- Images: Claude Code has no built-in image generation tool. Route supporting
  visuals through diagram-design or record why a visual was omitted.
- Independent reviewers: run them as separate sub-agents (Agent tool) or
  separate sessions so they do not inherit the creator's conclusions.
