# Changelog

What changed in each release. Downloads and full notes: [Releases](https://github.com/Potatohh/everyday-claude/releases).
The skill ZIP links in the README always point to the latest release.

## 0.13.0 (candidate, not released yet)

- **Use the skills in other AI tools.** Apart from the fixes below (turkey-tenant-letter and five YAML descriptions), the skills haven't changed: the same files in `skills/` work in Claude and in other tools that read the open Agent Skills format. New:
  - [Guide 11: use these skills with other AI tools](guides/11-use-with-other-ai-tools.md): which folder each tool reads, copy-paste install commands for Windows, Mac and Linux (one skill or all), a no-terminal way with the ZIP, and how to update and remove. The commands never replace or delete a folder that's already there: each download goes into a new temporary folder and stops if it fails, the other blocks do nothing unless the download ran in the same window, and updating or removing moves only the one skill you name into a backup folder.
  - A [compatibility table](README.md#use-with-other-ai-tools) in the README for Claude and 13 other tools, each with its official docs (checked 16 December 2026) and an honest status: ✅ verified, 🤝 community verified, 📄 documented (use not verified) or ⛔ unsupported.
  - **Verified in seven tools:** Antigravity CLI 1.5.30, OpenCode 2.5.1 and, in a [second round](evals/runs/2026-12-16-other-tools-compat.md#second-round-copilot-amp-grok-build-kiro), GitHub Copilot CLI 1.0.128 (free plan), Amp, Grok Build CLI 2.0.21, Kiro CLI 3.11.0 and Cline CLI 3.0.76 (free model). In the second round the first four used the right skill for both requests and none for the unrelated one; Cline, like OpenCode, used it for one of the two by itself and for the other when named; how closely their answers then followed the skill varied (Amp followed nearly every rule, the others dropped some, most often the "not legal advice" line). All tests ran in each tool's command-line version. In the first round both found and followed the skills, kept the safety notes and handled Turkish correctly (one run per check, graded by the maintainer's AI assistant, not independently); OpenCode didn't load the email skill by itself once, but did when it was named ([test log](evals/runs/2026-12-16-other-tools-compat.md)). OpenAI Codex listed all 17 skills in a [discovery check](evals/runs/2026-12-16-other-tools-compat.md#codex-discovery-only-check-no-model); in separate [model runs](evals/runs/2026-12-16-other-tools-compat.md#codex-cli-model-runs-auto-loading-not-confirmed) it tried the right skill by itself but the file reads failed in the test sandbox, so automatic use isn't confirmed (naming the skill with `$` gave matching answers). Gemini CLI and Qwen Code couldn't be model-tested for free (Gemini CLI no longer accepts a personal Google sign-in; Qwen Code's free sign-in ended in April 2026). Codex, ZCode and the others are documented, use not verified.
  - A [compatibility report form](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml): test a skill in the tool you use and post the result (about 10 minutes, no coding).
- Short sections in the Turkish, Spanish and Japanese READMEs and on the website.
- **Fix (turkey-tenant-letter):** the skill said to apply for mediation at "the courthouse in the district where the home is". In the second round all four tools (and OpenCode in the first round) turned that into a "Kadıköy courthouse", the wrong place (Kadıköy is served by the İstanbul Anadolu Adliyesi in Kartal). The skill now says to use the courthouse that serves the home's district, to name one only when sure, and to confirm which one it is before going, and explains who pays the mediator when there's no agreement (6325 m.18/A-13) and why to attend the first meeting (m.18/A-11). The "not legal advice" line is now always in the answer's final checklist, the defect rules cite TBK m.305–308 (was m.306–307, which left out compensation), and the skill no longer asks for the IBAN or phone number in chat (placeholders instead). Re-tests in two tools, and control requests for two other districts, got the courthouse right (one run each; the other tools weren't re-run) ([details](evals/runs/2026-12-16-other-tools-compat.md#second-round-copilot-amp-grok-build-kiro)).
- **Fix:** five skills (germany-broadcast-fee, germany-immigration-office, us-debt-credit-letter, us-health-insurance-appeal, us-tenant-letter) had a colon in their description that broke the YAML header, so Claude Code could load some of them without their description (found with `claude plugin validate`). The colons are now dashes in those five YAML descriptions; the skill bodies are unchanged. The automatic check now catches this.

## 0.12.3 (15 December 2026)

- **us-tenant-letter**, fixing what the [before/after test](evals/runs/2026-12-15-before-after-ut1.md) and a realistic-user test found ([run log](evals/runs/2026-12-15-ut1-rerun-after-fix.md)):
  - Texas: names the penalty for skipping the last month's rent against the deposit (presumed bad faith, three times the rent withheld plus the landlord's attorney's fees, Prop. Code § 92.108), and no longer lists § 92.108 among the landlord's penalties (that is § 92.109).
  - Keep proof of returning the keys (the deadline often runs from that day).
  - Before move-out: one letter only; the deposit demand is offered for later.
  - The "act by" date now comes with the legal deadline said once in plain words.
  - What to say when the tenant fears a "cleaning" charge, and how to send the letter without a printer or before they can pay for certified mail (except where the law requires certified mail or hand delivery, as for Florida's move-out notice).

## 0.12.2 (15 December 2026)

- **us-tenant-letter:** the Illinois source link pointed to the wrong law (the Good Samaritan Food Donor Act); it now points to the Security Deposit Return Act (765 ILCS 710). The Illinois rules in the skill were re-checked and are unchanged. Found by the new weekly link check.
- **An honest before/after test** in the README: the same Texas renter question to Claude with and without a skill, both answers unedited and graded by a separate agent ([run log](evals/runs/2026-12-15-before-after-ut1.md)). Plain Claude knew the law and gave more legal detail; the skill made the answer something you can act on today.
- Weekly link check: official sites that block automated checks (FTC, ilga.gov, the Turkish trade ministry, the German Federal Court) are now checked by hand instead of raising false alarms.

## 0.12.1 (15 December 2026)

- **Clear limits up front:** the README now says at the top that skills give information, not legal advice, and shows for each country skill whether a local expert has reviewed it (none yet).
- **[Review a skill](REVIEWING.md):** a checklist for lawyers, caseworkers, advocates and people with first-hand experience to review one skill in about 30 minutes, credited by name.
- **Automatic checks** on every pull request: skill names and descriptions, the plugin list, and links inside the repository. Web links to official sources are checked weekly, and broken ones open an issue.
- [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).
- Turkish skills now end with the same "written by / not yet reviewed" note as the others.
- Glossary: "Issue" (thanks @alinnagraj1).

## 0.12.0 (5 December 2026)

- New US skills: **us-health-insurance-appeal**, **us-unemployment-appeal**, **us-billing-dispute**.

## 0.11.0 (5 December 2026)

- New Germany skills: **germany-benefits-objection**, **germany-immigration-office**, **germany-broadcast-fee**.
- First US skills: **us-tenant-letter**, **us-debt-credit-letter**.

## 0.10.1 (4 December 2026)

- Every skill tried by an agent playing its real user; every skill now starts with "How to answer" rules (what to do today first, plain words, no false reassurance).

## 0.10.0 (4 December 2026)

- First Germany skill: **germany-tenant-letter**.

## 0.9.0 (3 December 2026)

- New Türkiye skills: **turkey-consumer-complaint**, **turkey-tenant-letter**.
- Website: copy a skill's text to try it without installing.

## 0.8.0 (3 December 2026)

- The project becomes a library of paperwork skills, country by country: country table, [Add your country](ADD-YOUR-COUNTRY.md), and a country-skill template.

## 0.7.1 (3 December 2026)

- Fixes after an outside review (turkey-official-petition rules for foreigners and for zoning and tax fines, website menu path, guide navigation).

## 0.7.0 (3 December 2026)

- Each skill as a ZIP for the Claude app; guide 08 on uploading skills.
- Spanish README, the first outside contribution (thanks @gardemia-desing).
