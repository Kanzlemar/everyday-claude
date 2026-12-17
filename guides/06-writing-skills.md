# What is a skill, and how do I write a great one?

**In short:** A skill is a text file that tells Claude "when this kind of task comes up, here's how to do it". It's written in plain language, not code — so **you can write one without knowing how to program.**

## What a skill looks like

Each skill is a folder with at least one `SKILL.md` file:

```
formal-letter/
└── SKILL.md
```

`SKILL.md` has two parts:

```markdown
---
name: formal-letter
description: Writes complaint and request letters to companies and landlords. Use when the user wants to complain, ask for a refund, or put a problem in writing.
---

# Formal letter

(Step-by-step instructions for Claude go here.)
```

- **The top part** (between the `---` lines): the name and **when to use it**. Claude decides whether to use the skill based on this description, so make it specific.
- **The body:** instructions for Claude. Write as if you're briefing a capable new colleague.

## The expert standard (how skills in this repo are written)

A skill is only as good as the expertise inside it. Before writing, ask: **"What would someone who has done this job for 20 years write here?"**

1. **Think like the expert.** What do they check first? Where do beginners go wrong? What do they never do?
2. **Ask the right questions first.** List the information Claude must collect before producing anything, so it doesn't guess.
3. **Branch by situation.** "If it's a refund, do A; if it's an appeal, do B." Real work isn't one-size-fits-all.
4. **Verify facts against sources.** Deadlines, laws and formats must come from official sources, linked at the bottom of the skill. If you're not sure, leave it out.
5. **Show good and bad examples.** One realistic worked example beats a page of rules.
6. **Draw the lines.** No invented facts. Clear warnings about deadlines. Say when a professional is needed.
7. **Review it through an expert's eyes, then fix it.** Read the finished skill as a lawyer / recruiter / doctor / accountant would. What would they say is missing or wrong? Fix those things before you publish.
8. **Test it.** Run it on 3–5 realistic requests and adjust.

The skills in this repo were written this way. Look at [formal-letter](../skills/formal-letter/SKILL.md) or [turkey-official-petition](../skills/turkey-official-petition/SKILL.md) for examples.

## Using a skill

**In Claude Code:** Put the folder in:

- Windows: `C:\Users\YOUR_NAME\.claude\skills\`
- macOS / Linux: `~/.claude/skills/`

Or install all skills in this repo at once:

```
/plugin marketplace add Potatohh/everyday-claude
/plugin install everyday-skills@everyday-skills
```

**In the Claude app (claude.ai or desktop):** Upload the skill as a ZIP file in **Customize → Skills** (menu names change; in our December 2026 test the Turkish interface showed it under *Keşfet → Eklentileriniz → Ekle*). The skills in this repo come as ready-made ZIPs: see [Using these skills in the Claude app](08-skills-in-the-claude-app.md).

## Share your skill

Wrote a skill that works for you? Add it to this repo. [CONTRIBUTING.md](../CONTRIBUTING.md) explains how.

---

← Previous: [Security: check your settings](05-security.md) · [All guides](../README.md#new-to-claude-beginner-guides) · Next: [Glossary](07-glossary.md) →
