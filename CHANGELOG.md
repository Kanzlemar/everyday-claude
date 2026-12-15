# Changelog

What changed in each release. Downloads and full notes: [Releases](https://github.com/Potatohh/everyday-claude/releases).
The skill ZIP links in the README always point to the latest release.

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
