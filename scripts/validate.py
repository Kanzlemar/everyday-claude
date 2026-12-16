"""Checks that run on every pull request (see .github/workflows/validate.yml).

No packages needed: run it with `python scripts/validate.py` from the repo root.

What it checks:
1. Every skills/<folder>/SKILL.md has front matter with a `name` equal to the
   folder name (lowercase letters, digits and hyphens, at most 64 characters)
   and a `description` of at most 1024 characters, without < or >, and
   without an unquoted ': ' or ' #' (that breaks YAML, and Claude and
   other tools then load the skill without its description).
2. .claude-plugin/plugin.json lists every skill folder, and nothing else, and
   its version matches marketplace.json.
3. The README links to every skill.
4. Every relative link in a Markdown file points to a file that exists.

Limits: it does not check #anchors inside files, reference-style links, or
web links (those are checked weekly by .github/workflows/links.yml). File
names are case-sensitive on GitHub, so a link that works on Windows can still
fail here.
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
errors = []


def error(message):
    errors.append(message)


def front_matter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].splitlines():
        match = re.match(r"^([A-Za-z_-]+):\s?(.*)$", line)
        if match:
            value = match.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                value = value[1:-1]
            fields[match.group(1)] = value
    return fields


# 1. Skill front matter
skill_dirs = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
for folder in skill_dirs:
    rel = folder.relative_to(ROOT).as_posix()
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    fields = front_matter(text)
    header = text[: text.find("\n---", 3)] if text.startswith("---") else ""
    raw_description = re.search(r"^description:[ \t]*(.*)$", header, re.M)
    raw_description = raw_description.group(1).strip() if raw_description else ""
    if raw_description[:1] not in ("'", '"') and (": " in raw_description or " #" in raw_description):
        error(f"{rel}/SKILL.md: the description contains ': ' or ' #', which breaks YAML (Claude and other tools then load the skill without its description). Use a dash or comma instead, or put the description in quotes")
    if fields is None:
        error(f"{rel}/SKILL.md: missing front matter (--- name / description ---)")
        continue
    name = fields.get("name", "")
    description = fields.get("description", "")
    if description in (">", "|", ">-", "|-"):
        error(f"{rel}/SKILL.md: write the description on one line (no > or | block)")
        continue
    if name != folder.name:
        error(f"{rel}/SKILL.md: name '{name}' must equal the folder name '{folder.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        error(f"{rel}/SKILL.md: name must be lowercase letters, digits and hyphens, max 64 characters")
    if not description:
        error(f"{rel}/SKILL.md: description is missing")
    if len(description) > 1024:
        error(f"{rel}/SKILL.md: description is {len(description)} characters (max 1024)")
    if "<" in description or ">" in description:
        error(f"{rel}/SKILL.md: description must not contain < or >")

# 2. plugin.json lists exactly the skill folders
plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
listed = {Path(p).name for p in plugin.get("skills", [])}
present = {p.name for p in skill_dirs}
for missing in sorted(present - listed):
    error(f".claude-plugin/plugin.json: skill '{missing}' is not listed")
for extra in sorted(listed - present):
    error(f".claude-plugin/plugin.json: lists '{extra}', but skills/{extra}/SKILL.md does not exist")

# 2b. Plugin and marketplace versions match
market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
versions = {plugin.get("version")}
versions |= {market.get("metadata", {}).get("version")} if market.get("metadata", {}).get("version") else set()
versions |= {p.get("version") for p in market.get("plugins", []) if p.get("version")}
if len(versions) > 1:
    error(f".claude-plugin: versions differ between plugin.json and marketplace.json: {sorted(map(str, versions))}")

# 3. README links to every skill
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for name in sorted(present):
    if f"skills/{name}/SKILL.md" not in readme:
        error(f"README.md: no link to skills/{name}/SKILL.md")

# 4. Relative links in Markdown files
link_pattern = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
for md in sorted(ROOT.rglob("*.md")):
    rel_md = md.relative_to(ROOT).as_posix()
    if rel_md.startswith(("_drafts/", ".git/", "evals/runs/")):
        continue
    text = md.read_text(encoding="utf-8")
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
    for target in link_pattern.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue  # web links, mailto: and same-page anchors
        path = unquote(target.split("#", 1)[0])
        if not path:
            continue
        resolved = (md.parent / path).resolve()
        if not resolved.exists():
            error(f"{rel_md}: broken link -> {target}")

if errors:
    print(f"{len(errors)} problem(s) found:\n")
    for message in errors:
        print(f"- {message}")
    sys.exit(1)
print(f"All checks passed ({len(skill_dirs)} skills).")
