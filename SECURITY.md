# Security and safety

Skills are plain-text instructions for Claude and contain no program code; nothing here runs on your computer. (The repository has one small check script, `scripts/validate.py`, that runs only on GitHub to test pull requests.) Still, two kinds of problems matter here.

## A skill gives harmful or wrong advice

For example a wrong legal deadline, the wrong office, or advice that could cost someone money or a right.

- **If it is urgent** (people could be acting on it right now): open an issue with the title starting `[URGENT]`, or use [Fix or correction](https://github.com/Potatohh/everyday-claude/issues/new?template=fix-or-correction.yml). Please include the official source that shows the correct rule.
- This is a volunteer project with no guaranteed response time. We read every report, and a confirmed wrong deadline or office is our top priority. If your own deadline is close, don't wait for us: contact a lawyer or a free advice service.

## A security problem

For example a skill that tells Claude to send data somewhere, run commands, or ignore the user, or a downloaded ZIP that does not match the files in this repository.

- Please report it privately: use **[Report a vulnerability](https://github.com/Potatohh/everyday-claude/security/advisories/new)** (GitHub's private reporting), not a public issue. If that page doesn't work for you, open an issue titled `[SECURITY] please contact me` with no details, and we'll reach out.
- Include the file, what you saw, and how to reproduce it.

## What you can check yourself

- Each ZIP in [Releases](https://github.com/Potatohh/everyday-claude/releases) contains a single `SKILL.md`, the same text you can read in [skills/](skills/). Open it and read it before uploading it to Claude: it is plain text.
- Skills in this project never ask Claude to run code or to send your information anywhere. (Some suggest checking an official website, which Claude does only if it can browse and you allow it.) If a skill asks for more, report it.
