#!/usr/bin/env python3
"""Show canonical stage instructions and check local, per-agent-session receipts.

The session identity comes from the running agent: Codex (`CODEX_THREAD_ID`),
Claude Code (`CLAUDE_CODE_SESSION_ID`), or an explicit `DEVLOG_SESSION_ID`.
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from rich_post_v2_common import (
    REPO_ROOT, SKILL_DIR, atomic_write_json, check_editorial_endings, split_frontmatter,
)

SKILLS = Path(".agents/skills")
V2 = SKILL_DIR.relative_to(REPO_ROOT)
REF = V2 / "references"


def skill(name):
    return SKILLS / name / "SKILL.md"


DRAFT = (V2 / "SKILL.md", REF / "workflow-v2.md", skill("dev-log-writing"),
         Path("standards/editorial-standard.md"), Path("standards/category-guides.md"),
         REF / "editorial-voice-v2.md")
HANDOFF = (*DRAFT, skill("dev-log-prose-polish"), skill("dev-log-article-validation"),
           REF / "source-freeze-v2.md")
RENDER = (*HANDOFF, REF / "media-release-v2.md")
EDITOR = (*RENDER, REF / "tistory-publication-v2.md")
QA = (*EDITOR, REF / "final-page-qa-v2.md")
STAGES = {"draft": DRAFT, "handoff": HANDOFF, "render": RENDER, "editor": EDITOR,
          "qa": QA, "publish": (*QA, REF / "delivery-v2.md")}
HERO = (skill("dev-log-hero-image"), skill("dev-log-hero-validation"))
INFOGRAPHIC = (REF / "infographic-v2.md", skill("dev-log-infographic-validation"))
# diagram-design is the external creator documented in infographic-v2.md.
DIAGRAM = Path("diagram-design/SKILL.md")
CREATORS = (skill("max-txt2img"), DIAGRAM)
ALLOWED = set(STAGES["publish"] + HERO + INFOGRAPHIC + CREATORS)


# Environment variables that identify one agent session, in priority order.
# Codex keeps its original variable first so existing receipts stay valid.
SESSION_ENV = ("CODEX_THREAD_ID", "CLAUDE_CODE_SESSION_ID", "DEVLOG_SESSION_ID")


def session_identity():
    for variable in SESSION_ENV:
        value = os.environ.get(variable, "").strip()
        if value:
            return variable, value
    raise ValueError(
        "missing agent session id; open the article's dedicated session "
        "(Codex sets CODEX_THREAD_ID, Claude Code sets CLAUDE_CODE_SESSION_ID) "
        "or export DEVLOG_SESSION_ID for this article session"
    )


def diagram_skill_roots():
    """Directories that may hold the external diagram-design skill."""
    explicit = os.environ.get("DEVLOG_DIAGRAM_DESIGN_ROOT", "").strip()
    roots = [Path(explicit)] if explicit else []
    roots.append(Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "skills")
    roots.append(Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "skills")
    roots.append(REPO_ROOT / ".claude" / "skills")
    return roots


def source_path(name):
    if name == DIAGRAM:
        roots = diagram_skill_roots()
        for root in roots:
            if (root / name).is_file():
                return root / name
        return roots[0] / name
    path = REPO_ROOT / name
    if path.resolve() != path:
        raise ValueError(f"expected the canonical checkout file: {name}")
    return path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def session_dir(post, *, begin=False):
    _, thread = session_identity()
    directory = REPO_ROOT / "work" / "skill-session-v2" / digest(thread.encode())
    binding = directory / "bundle"
    if begin:
        if not (post / "workflow-v2.json").is_file():
            raise ValueError("initialize the rich-post-v2 bundle before recording skill reads")
        directory.mkdir(parents=True, exist_ok=True)
        # Atomic first-writer binding, even when two article tasks start concurrently.
        try:
            binding.symlink_to(post, target_is_directory=True)
        except FileExistsError:
            pass
    if not binding.is_symlink():
        raise ValueError("missing skill-session evidence; read the stage files with skill_session_v2.py")
    if binding.readlink() != post:
        raise ValueError("this agent session is bound to a different article bundle")
    return directory


def receipt(directory, name):
    return directory / (digest(str(name).encode()) + ".json")


def identity(directory, post, name, data):
    return {"session": directory.name, "bundle": str(post), "path": str(source_path(name).resolve()),
            "sha256": digest(data)}


def read_source(post, name):
    if name not in ALLOWED:
        raise ValueError(f"unknown stage document: {name}")
    data = source_path(name).read_bytes()
    directory = session_dir(post, begin=True)
    print(data.decode("utf-8"), end="", flush=True)
    atomic_write_json(receipt(directory, name), identity(directory, post, name, data))


def current(directory, post, name):
    path = receipt(directory, name)
    if not path.is_file():
        return False
    record = json.loads(path.read_text(encoding="utf-8"))
    return record == identity(directory, post, name, source_path(name).read_bytes())


def check_session(post, stage):
    """Return actionable errors for an active operation. Archive audits stay read-only."""
    post = post.resolve()
    try:
        directory = session_dir(post)
        documents = list(STAGES[stage])
        creators = ()
        if stage in {"render", "editor", "qa", "publish"}:
            route = json.loads((post / "workflow-v2.json").read_text(encoding="utf-8"))
            if not isinstance(route, dict) or any(type(route.get(k)) is not bool
                                                  for k in ("generated_lead", "infographic")):
                raise ValueError("workflow-v2.json must specify generated_lead and infographic booleans")
            if route["generated_lead"]:
                documents.extend(HERO)
            if route["infographic"]:
                documents.extend(INFOGRAPHIC)
                creators = CREATORS
        missing = [str(name) for name in documents if not current(directory, post, name)]
        if creators and not any(current(directory, post, name) for name in creators):
            missing.append(" or ".join(map(str, creators)))
        if missing:
            return ["missing or stale skill read: " + name for name in missing]
    except (OSError, ValueError) as exc:
        return [f"skill session: {exc}"]
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    read = commands.add_parser("read", help="display one complete document and record its bytes")
    read.add_argument("post", type=Path)
    read.add_argument("document", type=Path, choices=sorted(ALLOWED))
    check = commands.add_parser("check", help="verify the current article and session before a stage")
    check.add_argument("post", type=Path)
    check.add_argument("stage", choices=STAGES)
    handoff = commands.add_parser("handoff", help="emit the draft after verifying the source-stage reads")
    handoff.add_argument("post", type=Path)
    args = parser.parse_args()
    if args.command != "read":
        stage = "handoff" if args.command == "handoff" else args.stage
        errors = check_session(args.post, stage)
        for message in errors:
            print(message, file=sys.stderr)
        if errors:
            return 1
        if args.command == "check":
            return 0
    try:
        if args.command == "handoff":
            article = (args.post / "article.md").read_bytes()
            _, body = split_frontmatter(article.decode("utf-8"))
            check_editorial_endings(body, "article.md body", errors)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            sys.stdout.buffer.write(article)
        else:
            read_source(args.post.resolve(), args.document)
    except (OSError, ValueError) as exc:
        print(f"skill session: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
