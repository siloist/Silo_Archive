#!/usr/bin/env python3
"""Checks that every text of the archive must pass. Run by CI; run it before a PR.

    python3 scripts/check.py

Needs markdown-it-py and mdit-py-plugins (pinned in scripts/requirements.txt). Exit 1 on any error.
"""

from __future__ import annotations

import collections
import hashlib
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["es", "it", "en", "fr"]
TYPES = {"book": "books", "index": "letters", "letter": "letters", "speech": "speeches", "lecture": "lectures", "notes": "notes"}
REQUIRED = ("title", "work", "type", "lang", "permalink")
REPEATED_PARAGRAPHS_MAX = 6  # a text that repeats more distinct paragraphs than this holds a doubled passage

errors: list[str] = []


def err(path: Path | str, msg: str) -> None:
    errors.append(f"{path}: {msg}")


def split(text: str) -> tuple[dict[str, str], str] | None:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm: dict[str, str] = {}
    for line in m.group(1).split("\n"):
        k, sep, v = line.partition(":")
        if not sep or not re.fullmatch(r"\w+", k):
            return None
        fm[k] = v.strip()
    return fm, text[m.end() :]


def check_text(path: Path, md: MarkdownIt, seen: dict[str, Path], bodies: dict[str, Path]) -> None:
    rel = path.relative_to(ROOT).as_posix()
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        err(rel, "not valid UTF-8")
        return
    parts = split(text)
    if parts is None:
        err(rel, "front matter missing or not 'key: value' lines")
        return
    fm, body = parts
    for key in REQUIRED:
        if not fm.get(key):
            err(rel, f"front matter lacks {key}")
    lang, typ = rel.split("/")[0], fm.get("type", "")
    if fm.get("lang") and fm["lang"] != lang:
        err(rel, f"lang {fm['lang']} in the {lang}/ directory")
    if typ and typ not in TYPES:
        err(rel, f"type {typ} is not one of {', '.join(TYPES)}")
    elif typ and rel.split("/")[1] != TYPES[typ]:
        err(rel, f"type {typ} belongs in {TYPES[typ]}/")
    if fm.get("year") and not re.fullmatch(r"\d{4}", fm["year"]):
        err(rel, f"year {fm['year']!r} is not four digits")
    name = path.name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.md", name):
        err(rel, "file name must be lower-case ASCII, digits and hyphens")
    if typ and typ != "book" and fm.get("year") and not name.startswith(fm["year"] + "-"):
        err(rel, f"file name should start with the year {fm['year']}")
    perm = fm.get("permalink", "")
    if perm:
        if not perm.startswith(f"/{lang}/"):
            err(rel, f"permalink {perm} should start with /{lang}/")
        key = perm.rstrip("/")
        if key in seen:
            err(rel, f"permalink {perm} is also used by {seen[key].relative_to(ROOT).as_posix()}")
        seen[key] = path
    src = fm.get("source")
    if src and not (ROOT / src).is_file():
        err(rel, f"source {src} does not exist")
    if fm.get("converted_by") and not src:
        err(rel, "converted_by without source: the original must be in sources/")
    # footnotes: one definition per mark, every definition cited
    defs = collections.Counter(re.findall(r"(?m)^\[\^([^\]\s]+)\]:", body))
    marks = collections.Counter(re.findall(r"\[\^([^\]\s]+)\]", body))
    marks.subtract(defs)  # the label of a definition is not a mark
    marks = +marks
    for label in sorted(set(marks) - set(defs)):
        err(rel, f"footnote mark [^{label}] has no definition")
    for label, n in sorted(defs.items()):
        if n > 1:
            err(rel, f"footnote [^{label}] is defined {n} times")
        if label not in marks:
            err(rel, f"footnote [^{label}] is never cited")
    # a literal * in the rendered page, other than the ones written \* , is broken emphasis
    rendered = re.sub(r"<[^>]+>", "", md.render(body))
    escaped = len(re.findall(r"\\\*", body))
    if rendered.count("*") > escaped:
        err(rel, f"{rendered.count('*') - escaped} literal * in the rendered page: broken emphasis")
    # a doubled passage repeats many paragraphs
    paras = [p.strip() for p in body.split("\n\n") if len(p.strip()) > 60 and not p.startswith("#")]
    repeated = [p for p, n in collections.Counter(paras).items() if n > 1]
    if len(repeated) > REPEATED_PARAGRAPHS_MAX:
        err(rel, f"{len(repeated)} paragraphs appear more than once: a passage may be doubled")
    # the same text twice under two names
    digest = hashlib.sha256(re.sub(r"\s+", " ", body).strip().encode()).hexdigest()
    if digest in bodies:
        err(rel, f"same text as {bodies[digest].relative_to(ROOT).as_posix()}")
    bodies[digest] = path


def main() -> int:
    md = MarkdownIt("commonmark", {"html": True}).enable("table").use(footnote_plugin)
    seen: dict[str, Path] = {}
    bodies: dict[str, Path] = {}
    files = [p for lang in LANGS for p in sorted((ROOT / lang).rglob("*"))]
    n = 0
    for p in files:
        if p.is_file() and p.suffix != ".md":
            err(p.relative_to(ROOT).as_posix(), "only .md texts belong in the language directories; originals go in sources/")
        elif p.is_file():
            check_text(p, md, seen, bodies)
            n += 1
    top = sorted(p.name for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))
    for d in top:
        if d not in LANGS + ["sources", "scripts"]:
            err(d, "unexpected top-level directory")
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} error(s) in {n} texts")
        return 1
    print(f"{n} texts checked, no errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
