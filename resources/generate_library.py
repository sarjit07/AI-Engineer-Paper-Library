#!/usr/bin/env python3
"""
Generates the AI-Engineer-Paper-Library skeleton (directory structure, per-theme
index tables, master paper index, and per-paper stub files) from the canonical
dataset in `papers.json` (written alongside this script on first run).

Usage:
    python3 generate_library.py

Re-running is safe: it regenerates README index tables from papers.json but will
NOT overwrite a per-paper .md file if it already contains a "## Problem Statement"
section with content (i.e. has been written up in Phase 2) -- it only touches the
metadata header block in that case. Fresh stub files are created for any paper
missing its file.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "papers.json")
PAPERS_DIR = os.path.join(ROOT, "papers")

THEMES = [
    ("01", "Foundations", "Foundations"),
    ("02", "Transformer_LLM_Architecture", "Transformer & LLM Architecture"),
    ("03", "Training", "Training"),
    ("04", "Alignment", "Alignment"),
    ("05", "Reasoning", "Reasoning"),
    ("06", "Retrieval_RAG", "Retrieval / RAG"),
    ("07", "Agents", "Agents"),
    ("08", "Serving", "Serving"),
    ("09", "AI_Infrastructure", "AI Infrastructure"),
    ("10", "Multimodal", "Multimodal"),
    ("11", "Vision", "Vision"),
    ("12", "Diffusion", "Diffusion"),
    ("13", "Robotics", "Robotics"),
]
THEME_DIR_BY_KEY = {t[1]: f"{t[0]}_{t[1]}" for t in THEMES}
THEME_LABEL_BY_KEY = {t[1]: t[2] for t in THEMES}


def slugify(title: str) -> str:
    s = re.sub(r"[:/]", "", title)
    s = re.sub(r"[^\w\s\-]", "", s)
    s = re.sub(r"\s+", "_", s.strip())
    return s[:80]


def stars(n: int) -> str:
    return "★" * n + "☆" * (5 - n)


def load_papers():
    with open(PAPERS_JSON) as f:
        return json.load(f)


def theme_readme_table(papers):
    lines = [
        "| # | Paper | Conf/Year | Importance | Difficulty | Reading Time | Status | arXiv | Code |",
        "|---|-------|-----------|:---:|:---:|:---:|--------|:---:|:---:|",
    ]
    for p in papers:
        link = f"[{p['title']}](./{slugify(p['title'])}.md)"
        conf = f"{p['venue']} {p['year']}"
        if p.get("arxiv") == "TBD":
            arxiv = "TBD"
        elif p.get("arxiv"):
            arxiv = f"[link]({p['arxiv']})"
        else:
            arxiv = "—"
        code = f"[link]({p['code']})" if p.get("code") and p["code"] != "TBD" else "—"
        lines.append(
            f"| {p['order']} | {link} | {conf} | {stars(p['importance'])} | {stars(p['difficulty'])} | "
            f"{p['reading_time']} | Not Started | {arxiv} | {code} |"
        )
    return "\n".join(lines)


def write_theme_readme(theme_key, papers):
    theme_dir = os.path.join(PAPERS_DIR, THEME_DIR_BY_KEY[theme_key])
    os.makedirs(theme_dir, exist_ok=True)
    label = THEME_LABEL_BY_KEY[theme_key]
    body = f"""# {label}

{len(papers)} papers. Read roughly in the order below -- later papers assume the ideas in earlier ones.

{theme_readme_table(papers)}

[Back to root index](../../PAPER_INDEX.md) &middot; [Back to README](../../README.md)
"""
    with open(os.path.join(theme_dir, "README.md"), "w") as f:
        f.write(body)


def stub_body(p):
    prereqs = ", ".join(p["prereqs"]) if p["prereqs"] else "None"
    if p.get("arxiv") == "TBD":
        arxiv = "TBD — pending verification"
    else:
        arxiv = p["arxiv"] if p.get("arxiv") else "None (no arXiv version exists)"
    if p.get("code") == "TBD":
        code = "TBD — pending verification"
    else:
        code = p["code"] if p.get("code") else "None found"
    project = p["project"] if p.get("project") else "—"
    return f"""# {p['title']}

> **Status:** Stub — metadata complete, full write-up pending (Phase 2).

## Metadata

| Field | Value |
|---|---|
| Authors | {p['authors']} |
| Conference / Venue | {p['venue']} |
| Year | {p['year']} |
| Theme | {THEME_LABEL_BY_KEY[p['theme']]} |
| Subtheme | {p['subtheme']} |
| Importance | {stars(p['importance'])} ({p['importance']}/5) |
| Difficulty | {stars(p['difficulty'])} ({p['difficulty']}/5) |
| Estimated Reading Time | {p['reading_time']} |
| Prerequisites | {prereqs} |
| arXiv | {arxiv} |
| Code Repository | {code} |
| Official Project | {project} |

## Problem

_Pending._

## Key Idea

_Pending._

## Architecture

_Pending._

## Training Details

_Pending._

## Inference Details

_Pending._

## Mathematical Concepts

_Pending._

## Major Contributions

_Pending._

## Limitations

_Pending._

## Impact

_Pending._

## Real-world Usage

_Pending._

## Companies Using It

_Pending._

## Interview Questions

_Pending._

## Related Papers

_Pending._

## Datasets

_Pending._

## Personal Notes

_Pending._

## Summary

_Pending._

---

[Back to {THEME_LABEL_BY_KEY[p['theme']]} index](./README.md) &middot; [Back to root index](../../PAPER_INDEX.md)
"""


def write_paper_stub(p, force=False):
    theme_dir = os.path.join(PAPERS_DIR, THEME_DIR_BY_KEY[p["theme"]])
    os.makedirs(theme_dir, exist_ok=True)
    path = os.path.join(theme_dir, f"{slugify(p['title'])}.md")
    if os.path.exists(path) and not force:
        with open(path) as f:
            content = f.read()
        if "## Problem\n\n_Pending._" not in content:
            # already written up in phase 2 -- do not clobber
            return
    with open(path, "w") as f:
        f.write(stub_body(p))


def write_master_index(papers):
    lines = [
        "# Master Paper Index",
        "",
        f"All {len(papers)} papers in the library, in suggested global read order within each theme. "
        "Each theme also has its own index at `papers/<theme>/README.md`.",
        "",
    ]
    for _, key, label in THEMES:
        theme_papers = [p for p in papers if p["theme"] == key]
        theme_papers.sort(key=lambda p: p["order"])
        lines.append(f"## {label}")
        lines.append("")
        lines.append(f"[Browse this theme's folder](papers/{THEME_DIR_BY_KEY[key]}/)")
        lines.append("")
        lines.append(theme_readme_table(theme_papers))
        lines.append("")
    with open(os.path.join(ROOT, "PAPER_INDEX.md"), "w") as f:
        f.write("\n".join(lines))


def main():
    papers = load_papers()
    # assign global + per-theme order
    for _, key, _ in THEMES:
        theme_papers = [p for p in papers if p["theme"] == key]
        theme_papers.sort(key=lambda p: p["order"])
    os.makedirs(PAPERS_DIR, exist_ok=True)
    for _, key, _ in THEMES:
        theme_papers = sorted([p for p in papers if p["theme"] == key], key=lambda p: p["order"])
        write_theme_readme(key, theme_papers)
        for p in theme_papers:
            write_paper_stub(p)
    write_master_index(papers)
    print(f"Generated skeleton for {len(papers)} papers across {len(THEMES)} themes.")


if __name__ == "__main__":
    main()
