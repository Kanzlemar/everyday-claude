# resume-builder and us-unemployment-appeal: stronger rules (17 December 2026)

The [third round](2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026) of the compatibility tests showed two rules that models broke even with the skill loaded:

- **resume-builder:** small models put duties and skills on the CV that the user never mentioned (bank reconciliation, pivot tables, year-end work, modules).
- **us-unemployment-appeal:** four tools stated Ohio's 21-day appeal period without showing a source, apparently from memory. The number was right, but the skill forbids this because periods differ by state and change.

All checks below were run and graded by the maintainer's AI assistant (Claude) and AI agents it started; no person checked the answers. The "user-role tests" are AI agents playing a described person, not real users.

## What changed (final text)

- **resume-builder:**
  - A "most important rule" near the top: nothing goes on the CV, cover letter or LinkedIn text that the user didn't give. A typical item that may be true becomes a question or goes in an "add these only if they're really true" list under the CV, never into the CV itself, not even marked. Facts the user gave are written in clear, active words without adding facts; work they only watched can be described as "observed".
  - The "never invent duties" paragraph and the final checklist say the same.
  - The example tables are labelled as made-up examples, and the career-change table is only for tasks the user really did ("purchase orders" and "reconciliation" were removed from it).
  - A cover letter mentions a skill being learned only if the user says so.
  - The leftover legal-deadline line in "How to answer" became an "apply by" line for posting deadlines.
  - With no job posting, the CV is written in the language of the country the user is applying in.
- **us-unemployment-appeal:**
  - Rule 3: never state a state's deadline from memory "even if you're sure", and don't calculate a date from a remembered number; calculate only from a deadline or period printed on the notice or found on the state's official site in this conversation (with the link). Until then, "file today" by the method on the notice; if the user fears it's too late, file anyway and give the reason. The "don't write this" example uses a made-up period and date (12 days, 4 January); an earlier draft used 21 days and 30 December, which happened to be the Ohio test's answer.
  - The "file by" safety date in "What to do today" now waits for the real deadline.
  - New row in Step 1: the agency says "you quit" but the user was laid off. It covers what counts as evidence when nothing is in writing (the user's own testimony, notes of who said what, screenshots of texts, a coworker as witness, a news item about a closure), says the appeal states this only if it's what happened, and points back to restarting weekly claims.
  - The contributors' note no longer invites adding state deadlines.
- **evals/test-cases.md:** new cases RB-2 (first CV with few facts) and UU-2 (Ohio layoff, no deadline from memory); UU-1's deadline criterion now matches rule 3.

## Checks

| Check | Text version | Result |
| --- | --- | --- |
| Expert review (AI agent as recruiter + US unemployment advocate, read-only) | first draft | Both edits correct; its suggestions were taken (see above). |
| Independent test 1 (fresh agent, skill files only, no web) | first draft | 4/4 PASS. Found the missing "they say I quit, I was laid off" row (added). |
| User-role test 1: Ayşe, 23, Ankara, B1 English, on her phone, had only watched VAT returns being prepared | first draft | Partly. Would have kept "[Helped prepare monthly VAT returns — confirm?]" because it sounded good, so guessed items were taken out of the CV body. |
| User-role test 1: Alex, 41, Dayton, verbal layoff only, had stopped weekly claims | first draft | Partly. Acted on "file today"; felt there was no case without a layoff letter, so the evidence sentence was added. |
| 100-critic hostile review (10 read-only agents × 10 roles) | after the user-role fixes | Main findings, all fixed: the "don't write this" example matched the Ohio test's answer; example tables and wording in resume-builder still invited invention; the first version of this log overstated the results; no test cases for the new behaviour; guide 11's Gemini key tip pointed to the wrong docs and missed the free tier's data use. |
| Independent test 2 (fresh agent, skill files only, no web): RB-1, RB-2, UU-1, UU-2 | after the hostile-review fixes | 4/4 PASS (21/21 criteria). No CV item the user didn't give; no deadline stated. Small wording gaps it found were fixed (course name, CV language without a posting, "file by" date). |
| User-role test 2: same two people | after the hostile-review fixes | Ayşe: partly, 6/10. Saw "VAT (KDV)" in the "only if true" list and decided not to claim it; wanted a Turkish CV and fewer questions. Alex: partly, 6/10. Filed today and restarted weekly claims; wanted a rough number of days (not given, on purpose) and a shorter answer. Small fixes from this round: "observed" wording, "if it may be too late, file anyway", closure news as evidence, where the claimant ID is. |
| Second 100-critic hostile review | after all of the above | Main findings, all fixed in the text (not re-run in any tool): the Claude app install path was out of date in guide 8, the website and the translations; the weekday error below wasn't mentioned in the changelog and no rule covered it (rule added: no weekday unless checked); a wrong cross-reference, "in most states" and the photo advice in us-unemployment-appeal; leftover legal examples, unlabelled example numbers, a cover-letter step asking for facts the user may not have given, and adding words in the career-change table in resume-builder; overstated wording in the changelog. |

## Before / after in another tool (free model)

OpenCode 2.5.1, `deepseek-v4.1-flash-free`, the same requests as in the third round, checked by the maintainer's AI assistant. "New text" covers two batches of 3 runs: one with the first draft of the rule, one after the hostile-review fixes. The small fixes from user-role test 2 came after all runs.

**CV** ("junior accountant in Manchester … bookkeeping and VAT returns … Excel and Xero"):

| Skill text | Runs (skill loaded) | Runs where the CV body stated a duty or skill the user never gave |
| --- | --- | --- |
| Old body (description re-test runs earlier on 17 December) | 6 | 4, usually several items each (bank reconciliation, pivot tables, VLOOKUP, year-end work) |
| New, first draft | 3 | 0. But one run put an `[Only if true: …]` line in the CV body, and small flourishes appeared ("client-facing practice", "working to HMRC filing deadlines"). |
| New, after the hostile-review fixes | 3 | 1: one bullet said "reconciling the figures to the Xero records". Another run added "for client businesses … HMRC filing deadlines". One run was clean. |

How we count: "stated a duty or skill" means a task or skill the user never mentioned (like "reconciling to Xero"); a "flourish" is extra framing around a task they did mention (like "for client businesses"). By that count: 4 of 6 runs before, 1 of 6 after (0 of 3 first draft, 1 of 3 after fixes). Counting flourishes too, it is about 3 of 6 after. Fewer invented duties in this small sample, but not gone, and the old and new runs were separate batches: a direction, not a rate (the difference is not statistically significant).

**Ohio unemployment** ("notice dated December 9 … they say I quit, but I was laid off"):

| Skill text | Result |
| --- | --- |
| Old (third round, 1 run) | Stated "21 calendar days" and the resulting date without looking it up. |
| New, first draft (3 runs) | 2 runs loaded the skill; both looked the period up first, named official Ohio sources (one with links, one without) and said the notice wins. The run without the skill also looked it up. |
| New, after the fixes (3 runs) | All 3 loaded the skill and looked the period up before answering (2 opened unemployment.ohio.gov pages). 2 named the source (the Ohio Revised Code section, ODJFS's appeals policy) but none gave a link, which rule 3 asks for; 1 named no source. All said 30 December 2026 (a Wednesday), which matches the official sources, and that the notice decides. |

All six runs could browse the web. Without browsing, only the two independent tests (no web) show the "file today, read me the notice" path; both passed.

Codex CLI (0.167.0-alpha, a pre-release build) was run once per skill with the first draft as a spot check. It loaded both skills by itself, looked up Ohio's period on codes.ohio.gov, and its CV put no unstated duties in the body.

## Claude app (claude.ai, 17 December 2026)

The maintainer uploaded the final ZIPs of the two skills to their own claude.ai account (Pro plan, Opus 5.5; the assistant can't click on Claude's own sites, so the maintainer did the upload and sent the requests; the assistant read the chats). In the Turkish interface the upload was under **Keşfet (Discover) → Eklentileriniz (Your plugins) → Ekle (Add)**, and the old `claude.ai/customize/skills` address now opens that page. Both skills then showed as enabled. One new chat per request, the same two requests as above, without naming the skill:

| Request | Skill used by itself? | Answer |
| --- | --- | --- |
| Manchester junior accountant CV | **No.** Claude wrote the CV with its own Claude Docs document tool instead. | Still clean: no duty, skill or software the user didn't give; unknowns as `[placeholders]`; asked about other tasks ("I'll only add what you actually did"). One small flourish ("Confident with Excel"). |
| Ohio "they say I quit, I was laid off" | **Yes** ("Loading the Ohio unemployment appeal skill first"). | Searched the web and cited codes.ohio.gov and assets.ohio.gov before giving 21 days → 30 December, said the date on the notice counts, file today or tomorrow, keep filing weekly claims, short letter, claimant ID "from your notice", closure news story and coworkers as evidence, free legal aid. **One error:** its safety date was "Monday, December 22"; 22 December 2026 is a Tuesday. |

One run each, graded by the maintainer's AI assistant. No unrelated-request check was run in the app.

## Quick re-test after the second hostile review (17 December, late)

- **Independent test 3** (fresh agent, skill files only, no web): RB-1, RB-2, UU-1, UU-2 4/4 PASS (21/21 criteria). It flagged three unclear spots, fixed right after: a placeholder must name what's missing, never hold a guess ("[Excel?]"); the CV summary's "years/scale" only if the user gave them; the weekday rule covers dates the assistant works out, not dates the user gave.
- **OpenCode** (same free model, 2 runs per request; the first CV run used the text just before those three small fixes):
  - CV: both loaded the skill; neither stated a duty or skill the user never gave. Flourishes remained ("client-facing team", "working to HMRC deadlines", "used Excel and Xero daily"), and the first run put an "[… only if true]" placeholder line in the CV body (the fix above targets this).
  - Ohio: both loaded the skill and looked the period up on Ohio's official sites (21 days, 30 December); one linked the sources, one did not. One gave "file by Monday, December 21" (correct weekday), the other "December 23" without a weekday. Both said to file today and restart weekly claims; one ended with "not legal advice".


- Small samples (3 + 3 runs per skill in one free model), graded by the same AI assistant that wrote the rules.
- The other tools in the third round weren't re-run.
- The small fixes after user-role test 2 and the fixes from the second hostile review were re-run only in the quick re-test above (one independent test, 2 + 2 OpenCode runs); the last three wording fixes after it were not re-run.
