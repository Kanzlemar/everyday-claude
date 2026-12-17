# Everyday Claude

**Tested Claude skills for real-life paperwork, country by country.**

[![Validate](https://github.com/Potatohh/everyday-claude/actions/workflows/validate.yml/badge.svg)](https://github.com/Potatohh/everyday-claude/actions/workflows/validate.yml) [![Latest release](https://img.shields.io/github/v/release/Potatohh/everyday-claude)](https://github.com/Potatohh/everyday-claude/releases/latest) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Complaint letters, official petitions, contract cancellations, information requests. Each skill teaches Claude how one piece of paperwork is done **in a specific country**: the right format, the right office, the deadlines that matter. Download it, add it to Claude, and ask in your own words. No coding.

> **Information, not legal advice.** The skills help you understand the steps and write the letter; they don't replace a lawyer or a free advice service. Laws and amounts change: each skill links its official sources, so check the deadline that applies to you. None of the country skills has been reviewed by a local expert yet: [can you help?](REVIEWING.md)

🌐 **[Website](https://potatohh.github.io/everyday-claude/)** · 🗺️ **[Add your country](ADD-YOUR-COUNTRY.md)** · 🗳️ [Vote: which country next?](https://github.com/Potatohh/everyday-claude/discussions/24) · 🌍 [Türkçe](translations/tr/README.md) · [Español](translations/es/README.md) · [日本語](translations/ja/README.md)

➕ **Speak another language?** [Translate this README](https://github.com/Potatohh/everyday-claude/issues?q=is%3Aissue%20is%3Aopen%20label%3Atranslation%20no%3Aassignee): about 30 minutes in your browser, no coding, and your name goes in the [Contributors](#contributors) list.

<p align="center"><img src="docs/img/demo.svg" width="760" alt="A user types a messy request about a leaking dishwasher; with the Turkish consumer-complaint skill, Claude names the right office, the user's right and the next steps, and drafts the notice without inventing anything."></p>

---

## Countries

Official paperwork is different everywhere, and a general answer often gets the office or the deadline wrong. Each country skill is drafted from official sources (listed at the end of the skill) and tested before release. The last column shows who wrote it and whether someone who works with these rules locally has reviewed it yet. **Do you? [Review a skill](REVIEWING.md)** in about 30 minutes and get credited by name.

| Country | Skill | What it does | Written by · local review |
| --- | --- | --- | --- |
| 🇹🇷 Türkiye | [turkey-official-petition](skills/turkey-official-petition/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-official-petition.zip) | *Dilekçe* to municipalities, schools, SGK, tax offices: format, legal deadlines, where to submit | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇹🇷 Türkiye | [turkey-consumer-complaint](skills/turkey-consumer-complaint/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-consumer-complaint.zip) | Faulty product or service: notice to the seller, Tüketici Hakem Heyeti application, yearly money limit, objection deadline | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇹🇷 Türkiye | [turkey-tenant-letter](skills/turkey-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-tenant-letter.zip) | Getting the deposit back or a repair done: request, notarial notice, bank-account and 3-month rules, mandatory mediation | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇩🇪 Germany | [germany-tenant-letter](skills/germany-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-tenant-letter.zip) | Getting the *Mietkaution* back or a repair done (*Mängelanzeige*): German letters, the 3-month cap, no fixed deadline, rent-reduction risks, Mieterverein / Beratungshilfe / Mahnbescheid. | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇩🇪 Germany | [germany-benefits-objection](skills/germany-benefits-objection/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-benefits-objection.zip) | Objecting to a Jobcenter, Agentur für Arbeit, Elterngeld, health-insurance or Kindergeld decision (*Widerspruch* / *Einspruch*): the one-month deadline, when an objection doesn't stop a cut, *Überprüfungsantrag*, free help | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇩🇪 Germany | [germany-immigration-office](skills/germany-immigration-office/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-immigration-office.zip) | Residence permit about to expire and no appointment at the *Ausländerbehörde*: applying in time so the old permit keeps counting, *Fiktionsbescheinigung* for the employer, reminders, travel risks, free help | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇩🇪 Germany | [germany-broadcast-fee](skills/germany-broadcast-fee/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-broadcast-fee.zip) | The *Rundfunkbeitrag* ("GEZ"): exemption up to 3 years back for benefit recipients, deregistering, objecting to a *Festsetzungsbescheid*, what to do when enforcement starts | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇩🇪 Germany | 📭 *Wanted* | *Kündigung* (cancel a phone, gym or internet contract) | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/8) |
| 🇮🇳 India | 📭 *Wanted* | RTI (Right to Information) application | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/9) |
| 🇬🇧 United Kingdom | 📭 *Wanted* | Letter to a council (repairs, council tax, parking appeal) | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/7) |
| 🇺🇸 United States | [us-tenant-letter](skills/us-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-tenant-letter.zip) | Getting the security deposit back or repairs done: demand letter, repair request, deadlines for CA, NY, TX, FL, WA, AZ, NJ, IL (and how to look up other states), why withholding rent is risky, code enforcement, small claims | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇺🇸 United States | [us-debt-credit-letter](skills/us-debt-credit-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-debt-credit-letter.zip) | Debt collector letters (validation and dispute within the deadline, stop contact, old debts, what to do if sued) and credit report errors (disputes with Equifax, Experian, TransUnion; identity theft) | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇺🇸 United States | [us-health-insurance-appeal](skills/us-health-insurance-appeal/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-health-insurance-appeal.zip) | Appealing a health insurance denial (claim or prior authorization refused, "not medically necessary"): urgent appeals, the 180-day internal appeal, independent external review, the doctor's letter, free help; points Medicare and Medicaid to their own systems | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇺🇸 United States | [us-unemployment-appeal](skills/us-unemployment-appeal/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-unemployment-appeal.zip) | Appealing a state unemployment (UI) denial or overpayment: the short deadline on the notice, keep filing weekly claims, the phone hearing and how to prepare, overpayment waivers | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇺🇸 United States | [us-billing-dispute](skills/us-billing-dispute/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-billing-dispute.zip) | Disputing a wrong charge: credit card billing error notice (60 days), debit card and bank errors, chargebacks, stolen cards, scams and payment apps, refund letter to the merchant | [@Potatohh](https://github.com/Potatohh) · *not yet reviewed* ([review it](REVIEWING.md)) |
| 🇺🇸 United States | 📭 *Wanted* | Small claims demand letter | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/19) |
| 🇧🇷 Brazil | 📭 *Wanted* | *reclamação* to a company / Procon | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/20) |
| 🇪🇸 Spain | 📭 *Wanted* | *hoja de reclamaciones* follow-up | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/21) |
| 🇲🇽 Mexico | 📭 *Wanted* | Complaint to Profeco | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/22) |
| 🇮🇩 Indonesia | 📭 *Wanted* | Consumer complaint letter | [Claim it →](https://github.com/Potatohh/everyday-claude/issues/23) |
| 🌍 **Your country** | | Know how a piece of paperwork works where you live? | **[Add it →](ADD-YOUR-COUNTRY.md)** |

**Adding a country needs no coding.** Know how it works but not the law? Tell us in 15 minutes and we help with the sources. Or write the whole skill in about an hour. Either way we test it before merging, and your name goes in the table. [Here's how](ADD-YOUR-COUNTRY.md).

🗳️ **Which country should come next?** [Vote in the poll](https://github.com/Potatohh/everyday-claude/discussions/24) (one click with a free GitHub account), or comment with your country if it's not listed.

## Skills that work in every country

These handle everyday writing anywhere, and reply in whatever language you write in.

| Skill | What it does | Download |
| --- | --- | --- |
| [formal-letter](skills/formal-letter/SKILL.md) | Complaint, refund, repair and appeal letters to companies, landlords, schools and offices, plus what to do if there's no reply | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/formal-letter.zip) |
| [plain-language](skills/plain-language/SKILL.md) | Explains contracts, official letters and medical reports in simple words, and points out deadlines and risks | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/plain-language.zip) |
| [professional-email](skills/professional-email/SKILL.md) | Turns rough notes into a short, polite, clear work email | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/professional-email.zip) |
| [resume-builder](skills/resume-builder/SKILL.md) | Builds or improves a CV and cover letter for a specific job, with country conventions | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/resume-builder.zip) |
| [meeting-notes](skills/meeting-notes/SKILL.md) | Turns messy notes or transcripts into decisions, tasks and a follow-up message | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/meeting-notes.zip) |

## How to use them

**In the Claude app** (claude.ai, desktop or phone; Anthropic's help page says skills work on the free plan, our own test used a Pro plan): download a ZIP above, then upload it under **Customize → Skills**. If you can't find it: in our test on 17 December 2026, the Turkish interface showed it under *Keşfet → Eklentileriniz → Ekle* (probably Discover → your plugins → Add in English; we didn't see the English labels). Don't unzip it. [Step-by-step guide](guides/08-skills-in-the-claude-app.md).

**In Claude Code:** install every skill at once:

```
/plugin marketplace add Potatohh/everyday-claude
/plugin install everyday-skills@everyday-skills
```

Then just ask normally: *"My landlord won't return my deposit, help me write to him."* Claude notices the skill fits and follows it.

**In another AI tool** (Codex, OpenCode, ZCode, Gemini, Copilot and more): see below.

## Use with other AI tools

The skills are plain text in the open [Agent Skills](https://agentskills.io) format, so other AI tools can read the same files. For most tools you copy the skill folders into one shared folder, `~/.agents/skills`: **[step-by-step guide](guides/11-use-with-other-ai-tools.md)** (Windows, Mac, Linux; one skill or all; update and remove).

What each status means:
- ✅ **Verified:** we ran our skills in this tool ourselves and checked the result. Tested with one request per skill (up to 17), one run each, graded by the maintainer's AI assistant (Claude), not by an independent grader or a lawyer ([test log](evals/runs/2026-12-16-other-tools-compat.md)). ✅ means the tool picked and used the right skill; how closely the answer then followed it varied, and some answers left out safety notes such as "not legal advice". Each tool ran with a different model and setup, so the rows can't be compared with each other.
- 🤝 **Community verified:** someone tested it and posted a [compatibility report](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml) with evidence, and a maintainer checked it.
- 🔶 **Partly tested:** a skill was tried in the tool, but not enough to call it verified (the row says what was and wasn't checked).
- 📄 **Documented:** the tool's official docs say it reads this format, but no test with a model has confirmed yet that the tool's AI actually picks and follows our skills. It should work; it isn't proven.
- ⛔ **Unsupported:** confirmed not to work.

| Tool | Status | Folder it reads (in your home folder, per the docs) | Official docs |
| --- | --- | --- | --- |
| Claude Code | ✅ Verified ([all our skill tests](#how-we-test-the-skills) run on Claude) | plugin (above) or `~/.claude/skills` | [docs](https://code.claude.com/docs/en/skills) |
| Claude app (claude.ai, desktop, phone) | 🔶 Partly tested: on 17 December 2026 two uploaded skills showed as enabled; the unemployment skill was used by itself, but for a CV request Claude used its own document tool instead of the CV skill (one run each, no unrelated-request check; one error: it gave the 22nd as a Monday, it was a Tuesday; [log](evals/runs/2026-12-17-cv-and-deadline-rules.md#claude-app-claudeai-17-december-2026)). Upload steps: [guide 8](guides/08-skills-in-the-claude-app.md) | upload a ZIP | [docs](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Antigravity CLI | ✅ Verified (CLI v1.5.30: [used the right skill by itself for 17 of 17 requests](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026), none for an unrelated one in an earlier round) | `~/.agents/skills` | [docs](https://antigravity.google/docs/skills/) |
| OpenCode | ✅ Verified (v2.5.1, free model: [right skill by itself for 15 of 17 requests](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026), the other 2 when named; none for an unrelated one in an earlier round) | `~/.agents/skills` | [docs](https://opencode.ai/docs/skills/) |
| OpenAI Codex | ✅ Verified (CLI only: [Codex CLI 0.167.0-alpha, a pre-release build, on Windows](evals/runs/2026-12-16-other-tools-compat.md#codex-cli-17-skill-run-17-december-2026): used the right skill by itself for 17 of 17 requests, none for an unrelated one; an [earlier try](evals/runs/2026-12-16-other-tools-compat.md#codex-cli-model-runs-auto-loading-not-confirmed) couldn't read the files, most likely because of our test setup) | `~/.agents/skills` | [docs](https://developers.openai.com/codex/skills) |
| ZCode (Z.ai) | 📄 Documented | `~/.zcode/skills` | [docs](https://zcode.z.ai/en/docs/skill) |
| Gemini CLI | 📄 Documented ([found 17 of 17 skills](evals/runs/2026-12-16-other-tools-compat.md#not-model-tested-in-this-round); in an [unfinished run](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026) with a free Gemini API key it used the right skill by itself for 14 of 15 requests; not graded, no unrelated-request check. Gemini CLI no longer accepts a personal Google sign-in) | `~/.agents/skills` | [docs](https://geminicli.com/docs/cli/skills/) |
| Qwen Code | 📄 Documented (partly tested: in a [run with a free Gemini API key](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026), Qwen Code 0.30.3 loaded the right skill by itself in the first run of every request, but 7 answers broke off with an API error, one first-run log wasn't kept, and the unrelated-request check couldn't run. Its own free sign-in ended on 15 Apr 2026) | `~/.agents/skills` | [docs](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) |
| Cursor / Grok Build ([renamed 30 Nov 2026](https://grok.com/news/cursor-is-now-grok-build)) | ✅ Verified (Grok Build CLI only, not the editor: [Grok Build CLI 2.0.21](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 13 of 13 requests that ran (the free usage limit stopped 4), none for an unrelated one in an earlier round) | `~/.agents/skills` | [docs](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot | ✅ Verified (CLI only: [Copilot CLI 1.0.128, free plan](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 17 of 17 requests, none for an unrelated one in an earlier round) | `~/.agents/skills` | [docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Goose | ✅ Verified (CLI only: [Goose 1.63.0 with a free Gemini API key](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 15 of 17 requests, the other 2 when named; none for an unrelated one) | `~/.agents/skills` | [docs](https://goose-docs.ai/docs/guides/context-engineering/using-skills/) |
| Amp | ✅ Verified (CLI only: [Amp CLI build 0.0.1797422445](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 17 of 17 requests, none for an unrelated one in an earlier round) | `~/.agents/skills` | [docs](https://ampcode.com/docs/customize/skills) |
| Windsurf / Devin Desktop (Windsurf's docs now point here) | 📄 Documented | `~/.agents/skills` | [docs](https://docs.devin.ai/desktop/cascade/skills) |
| Kiro | ✅ Verified (CLI only: [Kiro CLI 3.11.0](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 17 of 17 requests, none for an unrelated one in an earlier round) | `~/.kiro/skills` (Kiro CLI 3.7.1+ also `~/.agents/skills`) | [docs](https://kiro.dev/docs/skills/) |
| Cline | ✅ Verified (CLI only: [Cline CLI 3.0.76, free model](evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026): right skill by itself for 9 of 17 requests, the other 8 when named; none for an unrelated one in an earlier round) | `~/.cline/skills` | [docs](https://docs.cline.bot/features/skills) |

Docs for every tool checked on **16 December 2026**. Our own tests ran on 16 and 17 December, mostly with the skills in a project folder (`.agents/skills`; Kiro `.kiro/skills`, Cline `.cline/skills`) and for Grok Build in `~/.agents/skills`; the home-folder paths in the table come from each tool's docs. Use one of these tools? [Test a skill and report the result](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml): no coding, and once a maintainer has checked your report, the tool moves to 🤝 (or ⛔ if it doesn't work).

## See it in action

**You type:**

> email to my manager. cant come thurs, dentist. will finish report wed instead. can someone cover the 10am client call

**Claude replies with** (using **professional-email**):

> **Subject:** Out on Thursday: report moved to Wednesday
>
> Hi Sarah,
>
> I have a dentist appointment on Thursday, so I won't be in that day. To keep things on track, I'll finish the report on Wednesday instead. Could someone cover the 10am client call? I'm happy to brief them on Wednesday.
>
> Thanks,
> Alex

The skill asks for anything it can't guess (like your manager's name) instead of inventing it.

## Why I built this

I spend my whole day talking to AI; even when I'm out doing errands, I'm asking it things on my phone. So I know when to trust it and when not to.

I built this for people who don't live with AI the way I do: people with a career and some years behind them, who ask Claude for help but have that nagging doubt, *"is this actually right?"* I want them to work without that doubt, and to know where to check what Claude tells them.

I'm not a programmer; I run this project together with Claude Code. I don't trust anything that hasn't been tested, so every skill is tested before it's released.

## How we test the skills

Every skill is tested before release, and so is every skill you contribute. Today that means **28 written test cases covering all 17 skills**, plus role-play tests with realistic users for every skill.

1. **Tricky test requests.** Realistic requests where a quick answer goes wrong, for example a traffic fine challenged at the wrong office, or a deadline that people often miss. Each has written pass criteria.
2. **A fresh, independent tester.** A new Claude agent that has only the skill file answers each request, and a separate agent grades the answer against the criteria.
3. **Fix and re-run** until every case passes.
4. **A realistic user.** An agent plays the person who would really use the skill (for example a tenant in Germany with weak German and only a phone) and says whether they understood the answer and would act on it.

To be clear about the limits: each case is a single run, graded by an AI agent against written criteria, not by a lawyer. The skills tell users to check important things with a professional. Changes to test criteria are logged in [test-cases.md](evals/test-cases.md#changes-to-the-pass-criteria), and all test cases and grading logs are public in [evals/](evals/).

**Does a skill actually change the answer? An honest test.** We asked the same Texas renter question ("can I skip the last month's rent since he has my deposit?") to Claude without and with the [us-tenant-letter](skills/us-tenant-letter/SKILL.md) skill, and had a separate agent grade both:

| | Without the skill | With the skill |
| --- | --- | --- |
| Knows the Texas rule (don't use the deposit as rent) | ✅ yes | ✅ yes |
| Cites the statute and the penalty amounts | ✅ yes (§ 92.108, 3x rent) | ❌ no section number |
| Extra detail: demand-letter step, court limit, named local legal aid | ✅ yes | ⚠️ general pointers only (LawHelp.org, 211) |
| A letter ready to send, in the same answer | ❌ offers to write one later | ✅ yes, with blanks for your details |
| "What to do today" first, with a safety date | ❌ ten steps in one list | ✅ yes |
| Factual errors found by the grader | none | none |
| Could a stressed renter act on it today? (grader, 1–5) | 3 | 4 |

Plain Claude already knew the law here and gave more legal detail; the skill turned it into something a stressed person can do today. Limits: one case, one run each, graded by an AI of the same family against criteria we wrote for this skill (one of them, "a letter in the same answer", is exactly what the skill is built to do). Both answers, unedited, and the grading: [evals/runs/2026-12-15-before-after-ut1.md](evals/runs/2026-12-15-before-after-ut1.md).

Found a case where a skill gets it wrong? [Open an issue](https://github.com/Potatohh/everyday-claude/issues/new/choose) and we'll add it as a test.

## New to Claude? Beginner guides

Plain-English guides for people who don't code. Start with **[Start here](guides/00-start-here.md)**.

| # | Guide | What you'll learn |
| --- | --- | --- |
| 0 | **[Start here: your first 15 minutes](guides/00-start-here.md)** | Do you need Claude Code? Install, a practice folder, three safe first tasks |
| 1 | [What is Claude Code?](guides/01-what-is-claude-code.md) | Claude vs. Claude Code, and what non-coders can do with it |
| 2 | [Installing plugins](guides/02-installing-plugins.md) | Finding, installing and removing plugins safely |
| 3 | [What is MCP? Cleaning up unused servers](guides/03-what-is-mcp.md) | Listing and removing MCP servers |
| 4 | [Saving tokens](guides/04-saving-tokens.md) | Effort levels, UltraCode, and making your usage limit last |
| 5 | [Security: check your settings](guides/05-security.md) | The risk of "free Claude" proxy setups |
| 6 | [What is a skill and how do I write one?](guides/06-writing-skills.md) | Writing your own skill without code |
| 7 | [Glossary](guides/07-glossary.md) | Token, MCP, prompt, repo… in plain English |
| 8 | [Using these skills in the Claude app](guides/08-skills-in-the-claude-app.md) | Download a ZIP and upload it: no Claude Code needed |
| 9 | [Privacy: what to share, and what not to](guides/09-privacy.md) | What never to paste, placeholders, and the privacy settings that matter |
| 10 | [Summarise a long PDF or document](guides/10-summarise-a-pdf.md) | Drag in a file, paste a ready-made request: works on the free plan |
| 11 | [Use these skills with other AI tools](guides/11-use-with-other-ai-tools.md) | Codex, OpenCode, ZCode, Gemini, Copilot…: install, update and remove |

## Contributing

**Know the rules where you live, or work with them?** [Review a skill](REVIEWING.md) (about 30 minutes): lawyers, advocates, caseworkers and people who've been through it. This is the most valuable help right now.

**Or add your country.** [Add your country](ADD-YOUR-COUNTRY.md): share what you know in 15 minutes or write the skill in about an hour, no coding, tested by us before merging, and your name in the table above.

Smaller ways to help (5–30 minutes): add your country's row to the formal-letter [country notes](https://github.com/Potatohh/everyday-claude/issues/15), [translate the README](https://github.com/Potatohh/everyday-claude/issues?q=is%3Aissue%20is%3Aopen%20label%3Atranslation%20no%3Aassignee), fix a typo, or share how you use Claude in [USE-CASES.md](USE-CASES.md). All tasks: [TASKS.md](TASKS.md) · How to contribute from your browser: [CONTRIBUTING.md](CONTRIBUTING.md).

**First time on GitHub?** [Your first pull request in 5 minutes](CONTRIBUTING.md#your-first-pull-request-in-5-minutes-browser-only), straight from your browser.

**Have a question?** Ask in [Discussions → Q&A](https://github.com/Potatohh/everyday-claude/discussions/categories/q-a). No question is too basic, and you don't need to know Git.

### Contributors

Thank you to everyone who has improved this project:

- [@gardemia-desing](https://github.com/gardemia-desing): Spanish translation of the README
- [@Ryuto-dev](https://github.com/Ryuto-dev): Japanese translation of the README
- [@alinnagraj1](https://github.com/alinnagraj1): "Issue" entry in the glossary

*Your name goes here when your first pull request is merged.*

## Project

[Changelog](CHANGELOG.md) · [Security and safety reports](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md) · Every pull request is checked automatically ([what we check](scripts/validate.py)).

## License

[MIT](LICENSE). Use it, share it, change it.

This is an independent community project and is not affiliated with Anthropic or with any of the AI tools named above; their names belong to their owners.
