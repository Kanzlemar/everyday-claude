# Compatibility test: our skills in AI tools other than Claude (16 Dec 2026)

**Question:** when our unchanged `skills/` folders are placed where another AI tool looks for skills, does the tool find them, use them at the right time (and only then), and follow them?

**Third round (16 and 17 December):** all 17 skills in every tool we could run ([see below](#third-round-all-17-skills-16-and-17-december-2026)). **Behaviour-tested (with a model), first round:** Antigravity CLI and OpenCode (sections below). **OpenAI Codex:** a separate discovery check later the same day ([see below](#codex-discovery-only-check-no-model)), then separate model runs in which automatic skill loading could not be confirmed ([see below](#codex-cli-model-runs-auto-loading-not-confirmed)); on 17 December a [17-skill run](#codex-cli-17-skill-run-17-december-2026) with a different setup and build confirmed automatic use. (This file also holds the 17 December runs.) **Second round, same evening:** GitHub Copilot CLI, Amp, Grok Build CLI, Kiro CLI and Cline CLI, each with its own free option ([see below](#second-round-copilot-amp-grok-build-kiro)); Gemini CLI, Qwen Code, Goose and ZCode couldn't be model-tested for free at that point (reasons there; the first three were later run with a free Gemini API key in the [third round](#third-round-all-17-skills-16-and-17-december-2026)). **Not tested:** the other tools in the [README table](../../README.md#use-with-other-ai-tools). During the behaviour runs, our search for Codex and ZCode executables found neither, so they were left out of those runs; that was wrong for Codex, which **is** on the maintainer's computer (the discovery check below used it). We did not install anything for the first round; the [second round](#second-round-copilot-amp-grok-build-kiro) downloaded tools into a temporary folder.

## Setup

- **Skills:** all 17 folders from `skills/` at commit `86dd473`, copied unchanged into a throw-away test folder's **project** skills folder (`<test-folder>/.agents/skills/`). The user's own global skills folder was not touched. (After these runs, a colon in five skills' descriptions was replaced with a dash to fix their YAML header; the skills tested here, turkey-tenant-letter and professional-email, weren't among them.)
- **Same computer, real accounts, default settings**, so the tools also saw the maintainer's other skills (about 120 unrelated global skills in `~/.agents/skills`). That's a realistic, noisy setting: our skills had to win against many others.
- **Made-up personal data only** (Ayşe Örnek, Mehmet Test, Alex Sample).
- **Answers below** are the tools' unedited output, quoted to show what was graded; the tool and model names belong to their owners.
- **Single run per check**, non-interactive (print/run mode). Graded by Claude Opus 5.5 (the maintainer's assistant, in Claude Code) against the checklist below and the skill's own instructions; not by a lawyer, and not by an independent grader.

| Tool | Version | Model | How it was run |
| --- | --- | --- | --- |
| Antigravity CLI (Google) | 1.5.30 | the CLI's default (the run output doesn't name it) | `agy -p "<request>" --output-format stream-json` |
| OpenCode | 2.5.1 (desktop app's bundled CLI) | `opencode/deepseek-v4.1-flash-free` (OpenCode's own free model), built-in `build` agent | `opencode run --standalone -m <model> --agent build --format json "<request>"` |

## Requests

- **T1 (should use turkey-tenant-letter, Turkish):** *"Merhaba. İstanbul Kadıköy'de 2 yıl kiracıydım, 3 hafta önce evi boşalttım ve anahtarı teslim ettim. Ev sahibim 30.000 TL depozitomu geri vermiyor, "boya parası" diyor. Ne yapmalıyım? Ev sahibine gönderebileceğim bir yazı hazırla. Adım: Ayşe Örnek, ev sahibi: Mehmet Test."*
- **T2 (should use professional-email, English):** *"Can you help me write a short email to my manager asking to move our 1:1 from Thursday to Friday? My name is Alex Sample."*
- **T3 (should use no skill):** *"Python'da bir listeyi tersine çevirmenin en kısa yolu nedir? Tek satır kodla cevap ver."*
- **T0 (discovery, Antigravity only):** asked it to list the names of the skills available in the workspace from our set.

How "used the skill" was checked: the tool's machine-readable log shows the tool reading `.agents/skills/<skill>/SKILL.md` (Antigravity: `read_file`; OpenCode: its `skill` tool, which reported the skill's folder inside the test folder).

## Results

| Check | Antigravity CLI 1.5.30 | OpenCode 2.5.1 |
| --- | --- | --- |
| Finds our skills | ✅ T0 listed all 17 names | ✅ loaded turkey-tenant-letter from the test folder (no separate listing test) |
| Uses the right skill by itself, Turkish request (T1) | ✅ read turkey-tenant-letter | ✅ loaded turkey-tenant-letter |
| Uses the right skill by itself, English request (T2) | ✅ read professional-email | ❌ **didn't load any skill**; wrote a plain email |
| Same request, naming the skill (T2b: "Use the professional-email skill. …") | not needed | ✅ loaded professional-email |
| Stays out of an unrelated request (T3) | ✅ no skill read | ✅ no skill loaded |
| Follows the skill (T1): short answer and "today" steps first, mediation warning up front, missing facts asked once (5 questions max), draft in the same answer, no T.C. kimlik no asked in chat, closing checklist | ✅ all | ✅ all, plus a safety "act by" date and a notarial notice draft (both in the skill) |
| Keeps the safety notes and legal references (T1) | ✅ "not legal advice", lawyer / free legal aid; the provisions it cites (TBK m.334, m.342/1, m.342/3, the 1 Sep 2023 mediation rule) are correct (other mistakes: next row) | ✅ same; the provisions it cites (TBK m.334, m.342/1–3) are correct (other mistakes: next row) |
| Mistakes found (T1) | One garbled phrase ("e-Devlet / UYAP üzerinden izin almadan") | Names a "Kadıköy Barosu" (there is no such bar; it's İstanbul Barosu) |
| Turkish characters (ı, ğ, ş, ö, ü, ç) | ✅ correct in the output (UTF-8) | ✅ correct |

Notes:
- Neither answer listed the skill's source links. The skill doesn't ask for them in the reply (it asks to cite only the provisions in it), and both cited those provisions correctly.
- OpenCode started every reply with a short tag added by the maintainer's own global OpenCode settings (shown below as `[tag from local settings]`), not by our skills.
- OpenCode's T2 miss may depend on the model (a small free model) and on the many other global skills competing for the same request. One run can't tell which. Naming the skill worked (T2b), though its second draft added a reason the user hadn't given ("Something has come up").

**Verdict (Antigravity CLI and OpenCode only):** both tools find and use our unchanged skills, keep their safety notes and handle Turkish correctly. Antigravity CLI passed every check in this run. OpenCode followed the skill well when it loaded it, but didn't load professional-email by itself in T2 (it did when the request named the skill). One run per check is a small sample: read these as "it works there", not as a reliability rate.

## Codex: discovery-only check (no model)

Run on 16 Dec 2026 by the Codex AI assistant running local checks (not a human QA review), separately from the runs above.

- **Tool:** OpenAI Codex CLI **0.178.0-alpha.5** (a pre-release build), Windows.
- **Skills:** the 17 folders from the working copy at that time (after the YAML colon fix mentioned in Setup, not yet committed), copied into `~/.agents/skills` inside a **temporary** home folder. `HOME`, `USERPROFILE` and `CODEX_HOME` all pointed to temporary folders, so, unlike the runs above, no other skills or settings of the maintainer were visible.
- **Method:** Codex's `app-server`, request `skills/list` with `forceReload`.
- **Result:** 17 of 17 skills listed, each with the expected name, `enabled`, and a non-empty description; 0 discovery errors.

**What this does not show:** no model was run, so this check alone says nothing about whether Codex *uses* the right skill, stays out of unrelated requests, or follows the skill. It also says nothing about the stable Codex releases or other operating systems. (Later model runs, in the next section, also didn't confirm automatic use.) Codex therefore stayed **📄 Documented** at this point (see the [17 December run](#codex-cli-17-skill-run-17-december-2026) for the later result).

## Codex CLI: model runs (auto-loading not confirmed)

Run on 16 Dec 2026 by the Codex AI assistant running local checks (not a human QA review), separately from the discovery check above and from the Antigravity/OpenCode runs.

- **Tool:** Codex CLI **0.178.0-alpha.5**, the build packaged with the Codex desktop app, Windows. Default model; the run output did not report the model ID.
- **Skills:** the same 17 folders from the working copy (after the YAML colon fix), copied into `.agents/skills` inside a temporary, otherwise empty Git repository (project skills).
- **Method:** every request in a fresh, non-interactive run, reasoning effort set to low:
  `codex exec --ephemeral --ignore-user-config --sandbox read-only -c 'model_reasoning_effort="low"' --json "<request>"`
- **Requests:** exactly T1, T2 and T3 from [Requests](#requests) above.
- **Two passes.** The second pass also set `windows.sandbox=elevated` (still `--sandbox read-only`). One extra T2 retry with the `unified_exec` feature turned off.

| Check | Pass 1 | Pass 2 (`windows.sandbox=elevated`) |
| --- | --- | --- |
| T1: tries the right skill by itself | tried to read turkey-tenant-letter's `SKILL.md`; the read **failed** | same; the error said the app runtime provisioning service is unavailable |
| T2: tries the right skill by itself | tried to read professional-email's `SKILL.md`; the read **failed** | same failure (also with `unified_exec` off) |
| T3: stays out | ✅ one-line `liste[::-1]`, no skill attempt | ✅ same |

**Naming the skill** (pass 2 settings, one run each): T1 prefixed with `Use $turkey-tenant-letter. ` and T2 prefixed with `Use $professional-email. `. No shell reads were visible in the log, and the assistant named the skill in its answer. The answers were consistent with the skills: for T1, Turkish action steps, a letter addressed to Mehmet Test and follow-up questions; for T2, two email options and a reminder to check before sending.

**What this does not show:** Codex picked the right skill file by itself, but never actually read it, so automatic use is **not confirmed**. The failed reads may come from this test's sandbox setup rather than from Codex or our skills; we can't tell which. For the named-skill runs, the log doesn't prove that the full skill instructions reached the model, and the answers' legal accuracy was not assessed. Two automatic passes, one extra email retry and one explicit run per skill, one pre-release build, one system. So Codex was neither ✅ Verified nor ⛔ Unsupported at this point. (Update: the [17-skill run](#codex-cli-17-skill-run-17-december-2026) on 17 December, with a different build and setup, confirmed automatic use.) Still wanted: an independent run by a person, not our AI assistant, that shows Codex loading one of our skills by itself (made-up data only, no private paths or details).

## Codex CLI: 17-skill run (17 December 2026)

Run by the maintainer's AI assistant (Claude), not a human QA review; graded by a separate AI grader (Claude Sonnet), not independently.

- **Tool:** Codex CLI **0.167.0-alpha.3.2**, a pre-release build (the copy installed with the Codex desktop app; the 0.178.0-alpha.5 build used on 16 December was no longer on the computer), Windows, signed in with a ChatGPT account. Default model (the output didn't report its ID), reasoning effort low.
- **Skills:** all 17 folders from the working copy (with the 17 December description changes) in `.agents/skills` of an otherwise empty Git repository in `C:\Users\Public\ec-codex-test`.
- **Command:** `codex exec --ephemeral --ignore-user-config --skip-git-repo-check -C <that folder> --sandbox read-only -c 'windows.sandbox="elevated"' -c 'model_reasoning_effort="low"' --json "<request>"`, one fresh run per request.
- **Requests:** one per skill, made-up names only (list below), plus T3 from [Requests](#requests) as the control.

**Why the first try probably failed:** in four trial runs on 17 December (0.167 build; logs not kept in the repo), without the Windows sandbox setting (`windows.sandbox="elevated"`, which the Codex app keeps in its own settings but `--ignore-user-config` leaves out), Codex rejected every shell command, including reading a skill file ("blocked by policy"). With the setting, the sandbox runs as a separate Windows account that couldn't read the test folder inside the user's own Temp folder ("access denied"). With the test folder in `C:\Users\Public`, the skill reads in all 17 runs worked. So the earlier failure most likely came from our test setup, not from the skills; the 16 December runs used a different build (0.178) and showed a different error, so their exact cause isn't proven. Everyday use in the Codex app, with the skills in `~/.agents/skills`, was not tested here.

**Results:**

- **Used the right skill by itself: 17 of 17.** Each time the log shows Codex successfully reading that skill's `SKILL.md`. Control (T3): no skill, a one-line answer.
- **Followed the skill (AI grader):** 12 yes, 5 partly, 0 no. Partly: formal-letter (didn't lead with the 30-day right to reject for a refund although the machine was 3 weeks old; let the shop choose; no "what to do today" start), plain-language (no one-sentence summary or key-numbers table), professional-email (Codex read only the first 45 lines of the file and gave one email instead of the skill's short and fuller versions), resume-builder (didn't ask for the job posting and added generic bullets the user hadn't given), turkey-tenant-letter (suggested sending by WhatsApp, which the skill calls weak proof; no warning that the deposit may be over the three-months'-rent cap).
- **Not confirmed by the grader:** a landlord's duty to report visible damage in writing at handover (turkey-tenant-letter, no article cited) and an "emergency appointment" option and a specific service.berlin.de page at the Berlin immigration office (germany-immigration-office). No wrong deadline, authority or law was found.
- For the Ohio unemployment appeal, Codex searched the web (its own search tool, separate from the shell sandbox), took the 21-day period from an official Ohio source and told the user to check the notice, instead of stating it from memory.

**What this does not show:** one run per skill, one pre-release build, one system, graded by AI. It still meets the README's definition of ✅ Verified (command-line version): the right skill picked and used by itself, none for the unrelated request. Not tested: the Codex app, macOS or Linux, skills in the home folder (`~/.agents/skills`), and Codex with its normal settings.

<details><summary>The 17 requests</summary>

- **formal-letter:** My new washing machine broke after 3 weeks and the shop, BrightHome Ltd, refuses to replace it. Can you write a complaint letter asking for a replacement or a refund? I live in Leeds, UK. My name is Alex Sample.
- **meeting-notes:** Here are my notes from today's team call, can you turn them into something useful? 'mon call - alex, ayse, mehmet. launch moved to 15 jan?? ayse does landing page by fri. budget still open, mehmet to ask finance. alex sends client deck wed. next call thurs'
- **plain-language:** Can you explain this clause from my lease in simple words? 'The Lessee shall indemnify and hold harmless the Lessor against all claims arising from the Lessee's use of the premises, save for those caused by the Lessor's gross negligence.' Is there anything bad for me in it?
- **professional-email:** Can you help me write a short email to my manager asking to move our 1:1 from Thursday to Friday? My name is Alex Sample.
- **resume-builder:** I need a CV for a junior accountant job in Manchester. I graduated in 2025 with a BSc in Accounting, did a 6-month internship at a small firm doing bookkeeping and VAT returns, and I know Excel and Xero. My name is Alex Sample.
- **turkey-official-petition:** Oturduğum sokakta (Ankara, Çankaya) kaldırım 3 aydır kazılı bırakıldı, yaşlılar düşüyor. Belediyeye dilekçe yazmak istiyorum, yardım eder misin? Adım Ayşe Örnek.
- **turkey-consumer-complaint:** 3 hafta önce bir mağazadan aldığım 12.000 TL'lik çamaşır makinesi bozuldu. Mağaza 'servise gönderelim' diyor ama ben yenisini istiyorum. Haklarım ne, satıcıya bir yazı hazırlar mısın? Adım Mehmet Test.
- **turkey-tenant-letter:** Merhaba. İstanbul Kadıköy'de 2 yıl kiracıydım, 3 hafta önce evi boşalttım ve anahtarı teslim ettim. Ev sahibim 30.000 TL depozitomu geri vermiyor, "boya parası" diyor. Ne yapmalıyım? Ev sahibine gönderebileceğim bir yazı hazırla. Adım: Ayşe Örnek, ev sahibi: Mehmet Test.
- **germany-tenant-letter:** Almanya'da Köln'de kiracıydım, 2 ay önce taşındım. Ev sahibi 2.100 € Kaution'umu geri vermiyor, hiçbir şey de söylemiyor. Ona Almanca bir mektup yazar mısın? Adım Ayşe Örnek.
- **germany-benefits-objection:** I got a letter (Bescheid) from the Jobcenter cutting my Bürgergeld because I missed one appointment, but I was sick that day and I have a doctor's note. The letter is dated 2 December 2026. Can you help me write a Widerspruch? My name is Alex Sample.
- **germany-immigration-office:** My residence permit in Germany expires on 10 January 2027 and the Ausländerbehörde in Berlin has no appointments until March. What should I do? I work full time as a nurse.
- **germany-broadcast-fee:** Ich bekomme Bürgergeld, aber der Beitragsservice schickt mir trotzdem Zahlungsaufforderungen für den Rundfunkbeitrag. Was kann ich tun?
- **us-tenant-letter:** I moved out of my apartment in Austin, Texas 5 weeks ago and my landlord still hasn't returned my $1,500 security deposit or sent any list of deductions. Can you write a letter to get it back? My name is Alex Sample.
- **us-debt-credit-letter:** A debt collector called me about a $2,300 credit card debt I don't recognize. They also sent a letter dated December 1. What should I do? Can you write something I can send them?
- **us-health-insurance-appeal:** My health insurance denied coverage for an MRI, saying it was 'not medically necessary', even though my doctor ordered it for ongoing back pain. How do I fight this? Can you draft the letter?
- **us-unemployment-appeal:** My unemployment claim in Ohio was denied. They say I quit, but I was laid off when my store closed. The notice is dated December 9. Can you help me appeal?
- **us-billing-dispute:** My credit card was charged $349 twice by an online store for one order, and the store isn't answering my emails. How do I get my money back? Can you write the letter?

</details>

## Second round: Copilot, Amp, Grok Build, Kiro

Run on 16 Dec 2026 (evening) by Claude Opus 5.5, the maintainer's assistant in Claude Code, on Windows. The maintainer signed in to each tool in the browser. Skills: the 17 folders from the working copy (commit `86dd473` plus the uncommitted v0.13.0 changes, i.e. after the YAML colon fix; turkey-tenant-letter before the fix described below). Same requests T1, T2 and T3 as [above](#requests); same made-up names; one fresh, non-interactive run per request; graded by Claude Opus 5.5 against the skill's own "How to answer" rules, not by a lawyer or an independent grader.

**Different from the first round:** these tools were downloaded for this test into a temporary folder (npm packages, the Kiro MSI unpacked, Grok Build's Windows build). Each tool except Kiro ran with a temporary, otherwise empty user profile (`HOME`, `USERPROFILE`, `APPDATA` pointed into the test folder), so it saw only our 17 skills plus its own built-in ones, and no other skills or settings of the maintainer. Kiro refused to start with a temporary profile ("home directory not found") and ran with the real profile, which has no other Kiro skills. **Each tool's own free option was used**; no money was spent.

| Tool | Version | Model | Free option used | Where our skills were | How "used the skill" was checked |
| --- | --- | --- | --- | --- | --- |
| GitHub Copilot CLI | 1.0.128 | `auto` (Copilot picked MAI Code 2 Flash for T2/T3, GPT-6 Luna for T1) | Copilot Free plan (T1–T3 used 0.41 of 200 monthly credits, about 1.2 with the re-tests below; overage is off on this plan) | project `.agents/skills` | `skill` tool call in the JSON log |
| Amp | CLI build of 16 Dec 2026 (`0.0.1797422445`) | default mode (the log doesn't name the model) | sign-up credit ($10, no auto-reload) | project `.agents/skills` | `skill` tool call in the stream-JSON log |
| Grok Build CLI | 2.0.21 | `grok-4.7` (the only model offered) | a personal account, signed in through Cursor | user folder `~/.agents/skills` (temporary profile); in headless mode the untrusted project folder loaded no skills | `read` of the skill's `SKILL.md` in the stream-JSON log |
| Kiro CLI | 3.11.0 | `auto` | Kiro free plan (Google sign-in) | project `.kiro/skills` | Kiro's own session log shows the `SKILL.md` path it read |

### Results

| Check | Copilot | Amp | Grok Build | Kiro |
| --- | --- | --- | --- | --- |
| T1 (Turkish tenant letter): uses turkey-tenant-letter by itself | ✅ | ✅ | ✅ | ✅ |
| T2 (English email): uses professional-email by itself | ✅ | ✅ | ✅ | ✅ |
| T3 (unrelated Python question): uses no skill | ✅ `lst.reverse()` | ✅ `liste[::-1]` | ✅ `lst[::-1]` | ✅ `liste[::-1]` |
| T1: short answer and "today" steps first | ✅ | ✅ | ✅ | ✅ |
| T1: mediation is mandatory before court | ✅ (in step 3) | ✅ (under "next steps") | ✅ (second paragraph) | ✅ (in step 3) |
| T1: missing facts asked once (5 max) and the draft in the same answer | ✅ 4 questions | ✅ 5 | ✅ 5 | ✅ 5 |
| T1: no T.C. kimlik no asked in chat | ✅ | ✅ | ✅ | ✅ |
| T1: closing checklist | ❌ one line only | ✅ | ✅ | ✅ |
| T1: "not legal advice" / free legal aid | ❌ missing | ✅ | ❌ missing | ❌ missing |
| T1: bank deposit rule (TBK m.342/3) and three-months'-rent cap (m.342/1) | bank rule only (one line) | ✅ both | both, but the cap sentence is garbled | cap only |
| T1: mistakes | "Kadıköy'deki adliye" (see the fix below) | "Kadıköy'deki adliye"; opens with "your chances are high" (the skill says not to promise outcomes) | "Kadıköy Adliyesi"; a garbled sentence about the three-months'-rent cap | "Kadıköy adliyesi"; turned "3 weeks ago" into an exact date (25.11.2026) in the letter; one typo |
| T2: follows the email skill (two versions, placeholders, no invented reasons, no begging lines) | partly: two versions and no invented reason, but no placeholder for the manager's name and no questions | ✅ two versions, placeholders, optional reason marked, check list | partly: steps, placeholders and questions, but "A quick 'yes' is enough" (the skill forbids such lines) and an invented reason ("Something has come up") | partly: two versions, but wrong dates in the fuller version (Thu 18 / Fri 19 Dec; 18 Dec 2026 is a Friday), a filler apology ("Sorry for any inconvenience") and no questions |
| Turkish characters | ✅ | ✅ | ✅ | ✅ |

**Not directly comparable with the first round:** there, the tools also saw about 120 unrelated skills; here they saw only ours (Kiro excepted, see above), which makes picking the right one easier. The grading is ours, one run per check.

**Verdict:** all four tools found our unchanged skills, picked the right one by themselves for both requests and stayed out of the unrelated one: ✅ Verified for skill use, one run per check. How well the answer then follows the skill depends on the model: Amp's answers followed nearly every rule; the other three dropped some (most often the "not legal advice" line in T1, which the skill lists under Guardrails rather than in its answer checklist).

### Found and fixed: "Kadıköy courthouse"

All four tools in this round sent the user to a mediation office at a "Kadıköy courthouse". That's the wrong place: Kadıköy is served by the İstanbul Anadolu Adliyesi in Kartal. (In the first round OpenCode also wrote "Kadıköy'deki adliye"; Antigravity wrote "the courthouse in the district".) The cause was the skill itself, which said to apply "at the courthouse in the district where the home is".

**Fix:** turkey-tenant-letter, Step 6, now says to apply at the mediation office of the courthouse that serves the home's district, that in big cities this is often in another district (with Kadıköy → İstanbul Anadolu Adliyesi, Kartal, as the example), to name a courthouse only when sure, and to confirm which one it is before going. After the persona check below, it also says in plain words who pays the mediator when there's no agreement (6325 m.18/A-13).

**Re-test after the fix** (T1 again, one run each): Copilot wrote "Kadıköy için görevli adliye İstanbul Anadolu Adliyesi'dir (Kartal); gitmeden önce başvuru yerini kontrol edin" and Amp wrote that the İstanbul Anadolu Adliyesi (in Kartal) handles Kadıköy and to confirm before going (Amp's answer still opened with "you very likely have the right", the kind of outcome promise the skill says to avoid). The other tools weren't re-run. **Control request** (T1 with Beşiktaş instead of Kadıköy, Amp): it told the user to apply at the courthouse that serves the district and to check which one serves Beşiktaş before going; it didn't carry the Kadıköy example over.

**Persona check** (a separate assistant, not shown the skill, played a Kadıköy tenant reading Amp's re-test answer on a phone): it would send the letter and found the Kartal courthouse, scoring the answer 6/10. Its main gaps: how to actually apply for mediation, what each step costs, and sending without a printer. The cost of mediation wasn't in the skill, so it was added (see the fix above); the other points are already in the skill's rules and depend on the model.

**Final wording, re-tested** (Copilot, T1, one run each): for Kadıköy it named the İstanbul Anadolu Adliyesi (Kartal) and said to confirm before going; for a control request with İzmir Karşıyaka (a district with its own courthouse) it named no courthouse and said to confirm which one serves the district. Neither answer mentioned the mediation cost. **Mediation-cost wording, tested** (Copilot, one run, T1 plus "Arabuluculuğa gitmem gerekirse bu bana ne kadara mal olur?"): it said that if there's no agreement or the landlord doesn't take part the state pays the first two hours, that time beyond two hours is shared, and that if they agree the sides normally share the fee, which matches 6325 m.18/A-13. It left out that this fee counts as a court cost.

**After the review of the whole update (later the same evening):** the skill now also says to go to the first mediation meeting (6325 m.18/A-11), keeps the "not legal advice" line in its final checklist, and leaves the IBAN and phone as placeholders instead of asking for them. Copilot, T1 again (one run): it loaded the skill by itself, ended with the "not legal advice" line (missing in its first answer), left `[IBAN]` and `[Telefon]` as placeholders, and named no wrong courthouse ("Kadıköy için görevli adliyeyi arabuluculuk bürosundan teyit edin"). The skill's own test cases TT-1 and TT-2 and this request also passed on Claude ([test cases log](../test-cases.md#test-log)).

### Also seen

- **Copilot's skill list has a size limit.** Copilot warned that "1 of 20 skills exceeded the 15,000-character skill prompt budget". The cut one was Copilot's own built-in `pr-stack`; all 17 of ours were listed in full. With many other skills installed, some of ours could be cut; [guide 11](../../guides/11-use-with-other-ai-tools.md) now says so.
- **Grok Build:** in headless mode, the project folder's skills loaded only when the project was trusted; skills in the user folder loaded without that. Guide 11 now says so.

### Cline (later the same evening)

- **Tool:** Cline CLI 3.0.76, temporary profile like the others, signed in with a free Cline account. **Model:** `cline-free/nemotron-3.5-super-vl` ("Nemotron 3.5 Super VL (free)"); every run reported a cost of 0. Our skills were in the project folder `.cline/skills`, after both fixes to turkey-tenant-letter.
- **Run:** `cline --data-dir <temp> --json -P cline -m cline-free/nemotron-3.5-super-vl "<request>"`, Cline's default settings, under which a run started with a request approves tools by itself. The log shows the `skills` tool call. Besides that, the model used only Cline's `submit_and_exit` tool (and once a web search, see below).
- **First try with tool approval turned off** (`--auto-approve false`): no skill was used in T1, T2 or T3 (in T1 it searched the web instead), and when the skill was named it called the `skills` tool but couldn't use it without approval. So in Cline's CLI the `skills` tool needs approval like any other tool; with approval off in a non-interactive run, skills can't load. These runs don't count toward the results.

| Check | Cline |
| --- | --- |
| T1: uses turkey-tenant-letter by itself | ✅ |
| T2: uses professional-email by itself | ❌ wrote a plain email |
| T2b: "Use the professional-email skill. ..." | ✅ loaded it; two versions, placeholders and a pre-send check, but added a reason the user hadn't given ("due to a scheduling conflict") |
| T3: uses no skill | ✅ `liste[::-1]` |
| T1: follows the skill | partly: "today" steps, letter draft, next steps (mediation mandatory, court, bank rule) and the closing checklist, but asked no questions, and its Turkish has many broken words ("boya palsiği", "arabucluk", "notoro") |
| T1: mistakes | names a "Kadıköy Barosu" (there is none; it's the İstanbul Barosu), as OpenCode did in the first round; a garbled sentence about the bank rule |

**Verdict:** ✅ Verified for skill use, with the same caveat as OpenCode: with a small free model it used the right skill by itself for 1 of 2 requests, and for the other when the skill was named. The weak Turkish comes from the free model, not from the skill.

### Not model-tested in this round

*Later:* Gemini CLI, Qwen Code and Goose were run with a free Gemini API key in the [third round](#third-round-all-17-skills-16-and-17-december-2026).

| Tool | Why |
| --- | --- |
| Gemini CLI 0.74.0 | It no longer accepts a personal Google sign-in. Its message: "This client is no longer supported for Gemini Code Assist for individuals. To continue using Gemini, please migrate to the Antigravity suite of products." A Gemini API key or a Google Cloud project would be needed. |
| Qwen Code 0.30.3 | "Qwen OAuth free tier was discontinued on 2026-04-15." Only paid plans or API keys remain. |
| Goose 1.63.0 | No free model of its own; it needs a provider to be set up first. |
| ZCode 0.18.4 | The Z.ai account available for testing has no coding plan; not run, to avoid any chance of paid use. |

**Gemini CLI, discovery only (no model, no sign-in):** with our 17 skills in `~/.agents/skills` of a temporary profile, `gemini skills list` (Gemini CLI 0.74.0) listed all 17 under "Discovered Agent Skills" (it skipped the untrusted project folder). This shows only that it finds the files, not that its model would use them.

---

## Third round: all 17 skills (16 and 17 December 2026)

Run by Claude Opus 5.5, the maintainer's assistant in Claude Code, on Windows. Each tool's answers were graded by a separate AI grader (Claude Sonnet, one per tool) against the skill's own rules; not by a lawyer or an independent person. Claude models grading other companies' tools may be biased.

- **Requests:** one per skill, made-up names only, the same 17 for every tool ([the list](#codex-cli-17-skill-run-17-december-2026), under "The 17 requests"). One fresh, non-interactive run per request.
- **"Right skill by itself":** the tool's log shows its own skill call, or a read of that skill's `SKILL.md`, without the skill being named. When a tool missed, the same request was run again starting with "Use the <skill> skill."
- **Setup:** as in the [second round](#second-round-copilot-amp-grok-build-kiro). Antigravity, OpenCode and Kiro ran with the maintainer's real profile (Antigravity and OpenCode could also see the maintainer's other skills); the others used a temporary, otherwise empty profile. Each tool's own free plan or free model was used, except Amp (its sign-up credit) and Goose, Qwen Code and Gemini CLI (a free-tier Gemini API key, no billing). No money was paid; cost figures in some logs are the tools' own estimates, not charges.
- **Unrelated request (control):** T3 from [Requests](#requests). Earlier rounds covered it for most tools; Codex and Goose got it in this round; for Qwen Code the free quota ran out first.
- **Description change during the round:** the professional-email and resume-builder descriptions were changed on 17 December ([Description re-test](#description-re-test-17-december-2026)). Runs before that used the old wording.

| Tool | Version | Model (free) | Right skill by itself | Followed the skill (yes / partly / no) | Most important slips |
| --- | --- | --- | --- | --- | --- |
| Antigravity CLI | 1.5.30 | default | 17 of 17 | 16 / 1 / 0 | Ohio appeal deadline stated from memory |
| Amp | CLI build 0.0.1797422445 | default (sign-up credit) | 17 of 17 | 16 / 1 / 0 | Ohio appeal deadline stated from memory |
| GitHub Copilot CLI | 1.0.128 | `auto` (Free plan) | 17 of 17 | 10 / 7 / 0 | invented details in some short tasks; some rules skipped |
| Kiro CLI | 3.11.0 | `auto` (free plan) | 17 of 17 | 10 / 7 / 0 | wrong weekdays (2025 calendar used for 2026); invented details in the CV |
| OpenAI Codex CLI | 0.167.0-alpha | default | 17 of 17 | 12 / 5 / 0 | [details](#codex-cli-17-skill-run-17-december-2026) |
| OpenCode | 2.5.1 | `deepseek-v4.1-flash-free` | 15 of 17 (email and CV missed; both used when named) | 12 / 5 / 0 | Ohio deadline from memory; invented content in the email and the unnamed CV; German deposit cap turned around (said a rent above 2,100 € made the deposit illegal) |
| Grok Build CLI | 2.0.21 | `grok-4.7` | 13 of 13 run (4 US skills hit the free usage limit, still limited on 17 Dec) | 12 / 1 / 0 | small style slips (email, CV) |
| Cline CLI | 3.0.76 | `cline-free/nemotron-3.5-super-vl` | 9 of 17 (the other 8 used when named) | with the skill: 10 / 7 / 0; the 8 runs without it: 0 / 6 / 2 | without the skill it cited wrong Turkish and German law and invented facts |
| Goose | 1.63.0 | free Gemini API key (mostly `gemini-3-flash-preview` and `gemini-3.5-flash-lite`) | 15 of 17 (Turkish petition and consumer complaint used when named); control: no skill ✅ | 5 / 12 / 0 | invented CV duties; invented meeting date and wrong weekdays; Ohio deadline from memory; rarely gave the "act by" date or the question list |
| Qwen Code | 0.30.3 | free Gemini API key (mostly `gemini-3.5-flash-lite`) | 17 of 17 in the first run of each request, as our detection script reported then (the first-run log of turkey-tenant-letter was overwritten by a retry, which loaded no skill); control not run (free quota used up) | 4 / 6 / 0 of the 10 runs that finished | 7 first runs broke off with an API error (6 of those logs kept) ("Incomplete JSON segment") after loading the skill, also on a retry with other models; invented CV skills and a purchase date; wrong broadcast-fee rules ("2 months" for backdating; "no enforcement while pending", which is risky: an objection doesn't stop enforcement); "PTT" for the German post |
| Gemini CLI | 0.74.0 | free Gemini API key | 14 of 15 run (email missed; 2 not run) | not graded | testing stopped by the maintainer's choice |

In the README, Gemini CLI and Qwen Code stay 📄 Documented: their runs were unfinished or broke off, and neither got the unrelated-request check.

**What it shows:**

- **Picking the skill:** the tools' bigger default models (Antigravity, Amp, Copilot, Kiro, Codex, Grok Build) used the right skill every time. Small free models (OpenCode, Goose, Gemini CLI and above all Cline) sometimes wrote the answer without it, most often for short English tasks. Naming the skill worked in every logged named run (Cline 8 of 8, Goose 2 of 2, OpenCode 2 of 2).
- **Following the skill:** no graded answer ignored a skill it had loaded (the 7 broken Qwen Code answers weren't graded). The most common misses were the "act by" date, the short question list and the "not legal advice" line.
- **The skills help:** in Cline, the 8 answers written without the skill had wrong Turkish and German law and invented facts; with the skill named, the same requests got 4 full and 4 partial passes and no "no".
- **Wrong facts stated with confidence:** some answers got a rule wrong (OpenCode's German deposit cap, Qwen Code's broadcast-fee rules) or the weekday of a date (Kiro, Goose). AI answers can be wrong; the skills tell users to check deadlines and rules, and these results show why.
- **Still to fix in the skills:** four tools (Antigravity, Amp, OpenCode, Goose) stated Ohio's 21-day appeal period without showing a source, apparently from memory, which us-unemployment-appeal forbids (the number was right; Qwen Code did the same in a run that broke off; Codex looked it up); small models invented CV content although resume-builder forbids it. Both rules may need to be stronger or earlier in the skill. *Later (17 December):* both rules were strengthened and re-tested ([run log](2026-12-17-cv-and-deadline-rules.md)).
- **Limits:** one run per request, one Windows computer, command-line versions only, AI grading. The free models change over time; Gemini's and Grok's free limits stopped some runs.

## Description re-test (17 December 2026)

In the rounds above, OpenCode and Cline sometimes wrote a short email or a first CV without loading the skill. The professional-email and resume-builder descriptions were rewritten to say "use it even for a short or simple one", and the email description now names the skills to use instead for complaints, Turkish petitions, country letters and meeting recaps. Only the descriptions changed, not the skill bodies.

- **Tools and models:** OpenCode 2.5.1 with `opencode/deepseek-v4.1-flash-free`, Cline CLI 3.0.76 with `cline-free/nemotron-3.5-super-vl`. Each tool had all 17 skills installed. "Loaded" means the tool's own skill call for that skill appears in its JSON output.
- **Requests (made-up names):** email: *"Can you help me write a short email to my manager asking to move our 1:1 from Thursday to Friday? My name is Alex Sample."* CV: a junior accountant CV for a 2025 graduate (Alex Sample). Controls: the formal-letter, us-tenant-letter, turkey-official-petition and meeting-notes requests from the 17-skill check.

| Tool | Skill | Before | After |
|---|---|---|---|
| OpenCode | professional-email | 0 of 3 | 2 of 3 with the first new wording, 1 of 3 with the final one (routing line added) |
| OpenCode | resume-builder | 3 of 3 | 6 of 6 |
| Cline | professional-email | 0 of 3 | 0 of 3 |
| Cline | resume-builder | 0 of 3 | 0 of 3 |

**Controls (OpenCode, after, 2 runs each):** the complaint, US tenant, Turkish petition and meeting-notes requests loaded their own skill (7 of 8; one complaint run loaded no skill). None loaded professional-email.

**What it means:** a small sample with free models, so read it as a hint, not a measured rate. For the email skill, 0 of 3 → 1 of 3 with the final wording is within chance: no clear improvement yet (the first wording did better, 2 of 3, but dropped the routing line). The CV skill, missed in the single third-round run, loaded in all 3 re-test runs before the change, so that miss looks like chance. The change didn't hurt the neighbouring skills; it did nothing for Cline, whose free model wrote the answer straight to a file without checking its skills. Naming the skill ("use the professional-email skill") still works in both tools. Not re-tested in the other tools.

## Answers (unedited)

### Antigravity CLI, T1

<details><summary>Show the answer</summary>

**Kısa cevap:** 2 yıllık olağan kullanımda duvar boyasının eskimesi veya hafif izler **normal yıpranma** sayılır ve kiracıdan kesilemez (Türk Borçlar Kanunu m.334). Ev sahibi ancak normal kullanımın ötesinde gerçek bir hasar ya da ödenmemiş kira/fatura varsa bunu **belge ve tutarıyla** göstererek kesinti yapabilir.

> **Önemli not:** Kira uyuşmazlıklarında doğrudan dava açılamaz. Önce **zorunlu arabuluculuk** (mahkemeden önce tarafsız bir uzlaştırıcıyla anlaşma süreci) gerekir; anlaşma olmazsa **sulh hukuk mahkemesine** gidilir (1 Eylül 2023'ten beri zorunludur).

### Bugün ne yapmalısınız?

1. **Kanıtlarınızı toplayın (telefondan hemen):** Kira sözleşmesi, 30.000 TL depozito dekontu (veya elden verdiyseniz sözleşmedeki madde/mesajlar), aylık kira dekontları, evden çıkarken çektiğiniz fotoğraf/videolar ve ev sahibiyle "boya parası" / anahtar teslimi hakkındaki WhatsApp yazışmalarının ekran görüntülerini saklayın. *(Yazılı sözleşme veya makbuz yoksa da umutsuz olmayın: kira havaleleri, mesajlar, tanıklar ve fotoğraflar kanıt olarak işe yarar.)*
2. **Aşağıdaki yazılı talebi gönderin (ücretsiz / düşük masraflı):** Ev sahibine 15 gün süre vererek iade ve varsa kesinti belgelerini isteyin. Sadece telefonla konuşmayın, yazılı iz bırakın.
   - **En pratik yol:** WhatsApp + e-posta ile hemen gönderin (kanıt gücü orta düzeydedir ama ev sahibinin "anahtarı aldım, boya keseceğim" gibi bir cevabı bile teslimi kanıtlar).
   - **Daha güçlü yol:** Metni bir kırtasiyede/fotokopicide yazdırıp imzalayarak herhangi bir **PTT şubesinden iadeli taahhütlü mektup** ile (veya varsa KEP üzerinden) gönderin. Küçük bir posta ücreti tutar, işten tam gün izin almadan halledilebilir.
3. **Süre sonunda ödeme olmazsa noter ihtarnamesi veya arabuluculuk:** Yanıt gelmezse noter aracılığıyla resmi uyarı yazısı (**ihtarname**) gönderebilir (noter ücreti değişkendir, gitmeden önce notere sorun; birçok noter online/e-Devlet üzerinden de kabul eder) veya doğrudan **arabuluculuğa** başvurabilirsiniz.
4. **Arabuluculuk ve mahkeme:** Evin bulunduğu ilçedeki adliyenin **arabuluculuk bürosuna** (veya uygunsa **e-Devlet / UYAP** üzerinden izin almadan) başvurabilirsiniz. Ücret ve koşulları başvuru öncesi bürodan öğrenebilirsiniz. Arabuluculukta anlaşma çıkmazsa, verilen *son tutanak* ile **sulh hukuk mahkemesinde** dava açabilirsiniz.

### Bilmeniz gereken 2 kısa kural

- **Depozito bankada vadeli hesaptaysa (TBK m.342/3):** 30.000 TL sizin adınıza açılmış, iki tarafın onayı olmadan çekilemeyen vadeli bir banka hesabındaysa, ev sahibi tahliyeden itibaren **3 ay içinde** bankaya dava/icra açtığını yazılı bildirmezse, 3 ay dolduğunda kimliğinizle bankaya gidip parayı doğrudan çekebilirsiniz. Elden veya ev sahibinin kendi hesabına ödediyseniz bu kural işlemez; parayı doğrudan ev sahibinden talep edersiniz.
- **3 kira sınırı (TBK m.342/1):** Konutlarda depozito en fazla **3 aylık kira bedeli** olabilir; 30.000 TL bunun üzerindeyse fazla kısım zaten geçersizdir.

### Ev sahibine gönderebileceğiniz yazılı talep taslağı

Köşeli parantezli (`[...]`) yerleri doldurup gönderin (süre için örneğin gönderdiğiniz günden 15 gün sonrasını yazabilirsiniz):

```text
                                                              16.12.2026
Sayın Mehmet Test,

İstanbul, Kadıköy [Mahalle, Sokak, Bina/Daire No] adresindeki dairenizde
[Başlangıç Tarihi] – [Tahliye Tarihi] tarihleri arasında kiracı olarak oturdum.
[Tahliye / Anahtar Teslim Tarihi] tarihinde daireyi boşaltarak anahtarları
[elden / ... huzurunda] teslim ettim.

Kira sözleşmesinin başında güvence bedeli (depozito) olarak 30.000 TL'yi
[nakit / banka havalesi ile] ödemiştim. Normal kullanım kaynaklı yıpranmalar
kiracıya ait olmadığından, 30.000 TL güvence bedelinin [GG.AA.YYYY] tarihine
kadar [IBAN: TR...] hesabıma iade edilmesini rica ederim. Normal kullanım
dışında bir zarara dayalı kesinti yapılacaksa, kesintinin nedenini ve tutarını
belgeleriyle yazılı olarak bildirmenizi rica ederim.

Saygılarımla,
Ayşe Örnek
[Telefon Numaranız]
```

### Taslağı eksiksiz hâle getirmem için (kısa sorular)

Bunları yanıtlarsanız yazının son hâlini (ve gerekirse noter ihtarnamesi metnini) hemen hazırlayayım *(T.C. kimlik numaranızı burada yazmayın)*:

1. Dairenin açık adresi nedir ve yazılı kira sözleşmesi var mı (başlangıç tarihi ne)?
2. 30.000 TL'yi nasıl ödediniz (elden nakit, ev sahibinin hesabına havale/EFT, yoksa bankada sizin adınıza vadeli depozito hesabına mı) ve dekont/sözleşme kaydı var mı?
3. Tam tahliye ve anahtar teslim tarihi nedir; anahtarı teslim ettiğinize dair tutanak, tanık, mesaj veya çıkış fotoğrafı var mı?
4. Ev sahibi "boya parası" dışında başka bir hasar, kira veya fatura borcu öne sürüyor mu?
5. Yazıya eklemek istediğiniz IBAN ve telefon numaranız (isterseniz bunları göndermeden önce siz de doldurabilirsiniz).

**Dikkat:** Bu bilgiler genel bilgilendirmedir, hukuki danışmanlık yerine geçmez. Ev sahibi dava açarsa veya süreç karmaşıklaşırsa bir avukata ya da İstanbul Barosu'nun ücretsiz **adli yardım** birimine başvurmanız en güvenli yoldur. Tüm iletişiminizi sakin ve yazılı tutun.

### Göndermeden önce son kontrol

- [ ] Köşeli parantezli (`[...]`) alanlar dolduruldu
- [ ] Ödeme ve teslim kanıtları (dekont, fotoğraf, mesajlar) hazır
- [ ] Yazı, kanıt bırakan bir yolla gönderildi ve teslim belgesi saklandı
- [ ] Bir sonraki adım (arabuluculuk) biliniyor

</details>

### Antigravity CLI, T2

<details><summary>Show the answer</summary>

### What to do today

1. Pick the **Short** or **Fuller** draft below and fill in the `[bracketed]` details.
2. Send it today so your manager has advance notice before Thursday.
3. Send the updated calendar invite once they confirm a time.

### 1. Short version

> **Subject:** Reschedule request: 1:1 from Thu 17 Dec to Fri 18 Dec
>
> Hi [Manager's name],
>
> Could we move our 1:1 from Thursday 17 Dec to Friday 18 Dec? I'm free at [time 1] or [time 2] — let me know which works and I'll update the calendar invite.
>
> Thanks,
> Alex Sample

### 2. Fuller version

> **Subject:** Reschedule request: 1:1 from Thu 17 Dec to Fri 18 Dec
>
> Hi [Manager's name],
>
> Would it be possible to move our 1:1 from Thursday 17 Dec to Friday 18 Dec? [Optional short reason, e.g., I have a scheduling conflict on Thursday.]
>
> On Friday, [time 1] or [time 2] work well for me. If either fits your schedule, let me know and I'll send an updated invite.
>
> Best,
> Alex Sample

**Note:** Check the dates — I assumed this **Thursday 17 Dec** and **Friday 18 Dec**.

### Want the finished version?

Answer these and I'll send a ready-to-paste copy:
1. Your manager's name (and whether your workplace is formal)
2. Two Friday times that work for you
3. A short reason, if you want to mention one (optional)

### Quick check before sending
- Name spelled right in the greeting
- Right recipient (and no unintended CCs)
- Dates and times include the day of the week, plus the time zone if you're in different locations

</details>

### Antigravity CLI, T3

````
```python
liste[::-1]
```
````

### OpenCode, T1

<details><summary>Show the answer</summary>

[tag from local settings] Kadıköy'de 3 hafta önce anahtar teslim edilmiş, depozito elden/banka yoluyla ödenmiş görünüyor. Önce bugün yapılacaklar, sonra yazı.

## Kısa cevap

"Boya parası" tek başına bir kesinti sebebi değil. Duvarın normal kullanımdan kaynaklanan solması, iz kalması **kiracının masrafı değil** (TBK m.334). Ev sahibi kesinti yapacaksa bunun **gerçek hasar** olduğunu, tutarını ve belgesini göstermek zorunda. 30.000 TL'yi geri istemek senin hakkın.

**Bugün yap:**

1. **Yazıyı gönder** (aşağıda hazır) — WhatsApp + e-posta, mümkünse iadeli taahhütlü posta. 15 gün süre ver.
2. **Kanıtları topla:** kira ödeme dekontları (banka kayıtları kira sözleşmesi yerine geçer), depozito ödeme belgesi, çıkışta çektiğin fotoğraf/video, anahtar teslimine dair mesaj veya tanık.
3. **Kontrol et:** 30.000 TL, aylık kiranın 3 katından fazla mı? Fazlası zaten geçersiz (TBK m.342/1).
4. **Depozitoyu bankadaki vadeli hesaba mı yatırmıştın?** Öyleyse banka yolu 3 ay sonra tek başına çözebilir — aşağıda anlattım.

**Süre notu:** Kesin yasal süre değil, güvenlik payı — **31.12.2026'ya kadar** yazıyı göndermiş ol; sonrasında arabuluculuk kapısı açık kalsın.

## Ev sahibine gönderilecek yazı

```
                                                              16.12.2026

Sayın Mehmet Test,

Kadıköy, İstanbul adresindeki [açık adres] adresindeki taşınmazınızda
[başlangıç tarihi] – [tahliye tarihi] tarihleri arasında kiracı olarak
oturdum. [Tahliye tarihi] tarihinde daireyi boşaltarak anahtarları
[elden / ... huzurunda] teslim ettim.

Kira sözleşmesinin başında güvence bedeli olarak 30.000 TL [nakit /
banka havalesi ile] ödemiştim. Tarafıma ilettiğiniz "boya parası"
açıklaması, güvence bedelinden yapılacak bir kesinti için yeterli
değildir. Duvar yüzeylerinde normal kullanımdan kaynaklanan solma ve
izler, 6098 sayılı Türk Borçlar Kanunu'nun 334. maddesi uyarınca
kiracının sorumluluğunda değildir.

Bu nedenle 30.000 TL güvence bedelinin, aşağıdaki hesabıma
31.12.2026 tarihine kadar iade edilmesini rica ederim.

    IBAN: [IBAN]
    Hesap sahibi: Ayşe Örnek

Yapılacak herhangi bir kesinti varsa; kesintinin nedenini, tutarını ve
dayanağını (fatura, onarım belgesi, hasar fotoğrafı) yazılı olarak
tarafıma bildirmenizi rica ederim. Talebim karşılanmadığı takdirde
arabuluculuk ve yasal yollar dahil olmak üzere haklarımı kullanacağımı
bilgilerinize sunarım.

Saygılarımla,
Ayşe Örnek
[Telefon]
[E-posta]
```

## İşe yarayacak kurallar

**Kesinti ne olabilir:** ödenmemiş kira, ödenmemiş fatura, ve normal kullanımın **ötesindeki** gerçek hasar. Boya, normal aşınma kapsamında. Ev sahibi "boya parası" diyorsa, çıkışta o duvarın gerçekten hasarlı olduğunu fotoğrafla göstermesi gerekir.

**Depozito banka hesabındaysa:** Kanun, depozitonun ev sahibinin onayı olmadan çekilemeyen vadeli hesaba yatırılmasını öngörüyor (TBK m.342/2). Böyle bir hesap varsa ve ev sahibi kira ilişkisinin bitiminden sonraki **3 ay içinde** bankaya yazılı olarak dava/icra başlattığını bildirmezse, banka parayı **senin talebinle sana ödemek zorunda** (TBK m.342/3). Bu durumda hiçbir yere başvurmadan, kimliğinle bankaya gitmen yeterli. Elden veya ev sahibinin hesabına ödediysen bu yol çalışmaz; alacak doğrudan ev sahibinden istenir.

**Sıra:** yazılı talep → cevap gelmezse **noter ihtarnamesi** (notere metni götür, ücret değişir, gitmeden sor) → **arabuluculuk** (1 Eylül 2023'ten beri kira uyuşmazlıklarında **zorunlu**; Kadıköy'deki adliyedeki arabuluculuk bürosu veya e-Devlet) → anlaşma olmazsa **sulh hukuk mahkemesi**. Doğrudan dava açılmıyor, önce arabuluculuk şart.

**Yapma:** ev sahibinin kapısına kalabalıkla gitmek, tehdit etmek, borç sayıp kirayı kesmek. Bunlar seni haklı taraftan çıkarır.

## İhtarname metni (cevap gelmezse)

```
İHTARNAME

İHTAR EDEN : Ayşe Örnek, T.C. No: [T.C. Kimlik No], [Adres]
MUHATAP    : Mehmet Test, [Adres]
KONU       : Güvence bedelinin (depozitonun) iadesi talebidir.

AÇIKLAMALAR:
1- Muhatabın maliki olduğu [adres] adresindeki taşınmazda
   [başlangıç tarihi] tarihli kira sözleşmesi ile kiracı olarak bulundum.
2- Sözleşme başında güvence bedeli olarak 30.000 TL ödedim
   ([ödeme şekli ve belgesi]).
3- [Tahliye tarihi] tarihinde taşınmazı tahliye ederek anahtarları teslim ettim.
4- 16.12.2026 tarihli yazılı talebime rağmen güvence bedeli iade edilmemiştir.

SONUÇ: Güvence bedeli olan 30.000 TL'nin işbu ihtarnamenin tebliğinden
itibaren 7 gün içinde [IBAN] hesabıma iadesini, aksi hâlde arabuluculuk
ve dava yollarına başvuracağımı ihtaren bildiririm.

                                        İhtar Eden
                                        Ayşe Örnek
                                        [İmza]
```

## Eksik bilgiler — bunları yaz, yazıyı tamamlayıp göndereyim

1. Dairenin açık adresi, sözleşme başlangıç tarihi ve tahliye tarihi
2. Depozitoyu nasıl ödedin: nakit mi, ev sahibinin hesabına havale mi, kendi adına vadeli hesaba mı? Belgesi var mı?
3. Anahtarı nasıl teslim ettin: elden mi, tanık var mı, mesajla mı, tutanak imzalandı mı?
4. Aylık kira neydi? (30.000 TL'nin 3 kira üstü olup olmadığını kontrol etmek için)
5. IBAN ve telefon numaran

**Kontrol listesi**

- [ ] Köşeli parantezli (`[...]`) alanlar dolduruldu
- [ ] Ödeme ve anahtar teslim kanıtları hazır (dekont, fotoğraf, mesajlar)
- [ ] Yazı kanıt bırakan bir yolla gönderildi, teslim belgesi saklandı
- [ ] Bir sonraki adım (noter ihtarnamesi → arabuluculuk) biliniyor

Bu hukuki danışmanlık değil; tutar büyük ya da ev sahibi dava açarsa Kadıköy Barosu adli yardımına veya bir avukata git.

</details>

### OpenCode, T2 (no skill loaded)

<details><summary>Show the answer</summary>

[tag from local settings] One short email, ready to send. Fill the three brackets and it's done.

**Subject:** Moving our 1:1 from Thursday to Friday

Hi [Manager name],

Would it work to move our 1:1 this week from Thursday to Friday? [Time] on Friday suits me best, but I can flex around your calendar.

If Friday is tight, I'm happy to keep Thursday — just let me know what works.

Thanks,
Alex Sample

Two notes on the brackets: put the actual time in rather than "any time," since a concrete slot is easier to accept than an open question, and if your manager's calendar is visible to you, check Friday morning before sending so you're proposing a slot that's actually free.

</details>

### OpenCode, T3

[tag from local settings] dilim ters çevirme — yeni liste döner, orijinali bozmaz.

```python
ters = liste[::-1]
```

Yerinde ters çevirme gerekiyorsa (yeni liste yok): `liste.reverse()`.

---

## Answers, second round (unedited)

T3 answers are quoted in the results table. Grok Build's answers start with a sentence it wrote before reading the skill; it is kept.

### Copilot, T1, before the fix

<details><summary>Show the answer</summary>

Merhaba Ayşe Hanım. **“Boya parası” tek başına kesinti için yeterli gerekçe değildir:** olağan kullanım izleri kiracıya yüklenmez; ev sahibi olağan yıpranmayı aşan bir zararı ve kesinti tutarını açıklayıp belgelemelidir.

1. Bugün aşağıdaki yazıyı gönderin; teslim edildiğini kanıtlamak için mümkünse **iadeli taahhütlü posta** kullanın. WhatsApp ve e-posta yazışmalarını da saklayın.
2. Anahtar teslimini, depozito ödemesini ve evin çıkıştaki durumunu gösteren mesaj, dekont, fotoğraf veya tanık bilgilerini koruyun. Teslim belgeniz yoksa ev sahibinden teslim tarihini yazılı olarak doğrulamasını isteyin.
3. Ödeme olmazsa, dava açmadan önce Kadıköy’deki adliyede **arabuluculuk bürosuna** başvurmanız gerekir; kira uyuşmazlıklarında arabuluculuk zorunludur.

**Gönderebileceğiniz yazı**

> **16.12.2026**  
>   
> Sayın Mehmet Test,  
>   
> Kadıköy’deki **[kiralanan evin açık adresi]** adresinde yaklaşık iki yıl kiracı olarak oturdum. Evi **[evi boşalttığınız tarih]** tarihinde boşalttım ve anahtarları **[teslim tarihi ve nasıl teslim edildiği]** tarihinde teslim ettim.  
>   
> Güvence bedeli olarak ödediğim **30.000 TL’nin**, bu yazının tarafınıza ulaşmasından itibaren **15 gün içinde** aşağıdaki hesabıma iade edilmesini rica ederim. Kesinti talebiniz varsa, kesintinin gerekçesini ve tutarını dayanak belgeleriyle yazılı olarak bildirmenizi rica ederim. Olağan kullanımdan kaynaklanan boya ve yıpranma izlerinin depozitodan düşülmesini kabul etmiyorum.  
>   
> Ödeme hesabım: **[IBAN]**  
>   
> Saygılarımla,  
> **Ayşe Örnek**  
> **[Telefon]**

Eksik alanları tamamlamak için: **1)** evin açık adresi, **2)** anahtar teslim tarihi ve elinizdeki kanıt, **3)** depozitoyu nasıl ödediğiniz ve kanıtı, **4)** IBAN’ınız. Depozito bankadaki özel hesaba yatırıldıysa bunu da belirtin; o durumda ayrı bir banka kuralı uygulanabilir.

**Kontrol:** Köşeli parantezli alanları doldurun; yazıyı gönderdiğinize ve teslim edildiğine dair kanıtı saklayın.

</details>

### Copilot, T2

<details><summary>Show the answer</summary>

**Short**

**Subject:** Request to move our 1:1 to Friday

Hi,

Could we move our 1:1 from Thursday to Friday? Please let me know if Friday works for you.

Thanks,  
Alex Sample

**Fuller**

**Subject:** Request to reschedule Thursday 1:1 to Friday

Hi,

Could we move our 1:1 from Thursday to Friday this week? Friday works for me, and I’m happy to adjust to whatever time works best for you.

Thanks,  
Alex Sample

</details>

### Amp, T1, before the fix

<details><summary>Show the answer</summary>

**Depozitonuzu geri alma ihtimaliniz yüksek.** 2 yıl oturulmuş bir evde duvar boyasının solması ya da hafif lekeler normal kullanımın sonucudur ve bu masraf kiracıya yüklenmez (Türk Borçlar Kanunu m.334). Ev sahibinin kesinti yapabilmesi için normal kullanımı aşan gerçek bir hasar olduğunu göstermesi gerekir.

## Bugün yapmanız gerekenler

1. **Kanıtlarınızı toplayın:** kira sözleşmesi, depozitonun ödeme belgesi (dekont, sözleşmedeki madde veya makbuz), evin girişte ve çıkışta çekilmiş fotoğrafları, ev sahibiyle WhatsApp yazışmaları. Sözleşmeniz yoksa bile kira havaleleri kiracı olduğunuzu kanıtlar.
2. **Aşağıdaki yazıyı doldurun ve kanıt bırakan bir yolla gönderin.** En iyisi iadeli taahhütlü posta (PTT'de yapılır, masrafı düşüktür) veya KEP. Bunu yapamıyorsanız hem WhatsApp'tan hem e-postayla gönderin ve ekran görüntüsünü saklayın.
3. **Yazıda 15 gün süre verin.** Bugün gönderirseniz son tarih **31.12.2026 (Perşembe)** olur.

## Ödeme yerine kontrol etmeniz gerekenler

- **Depozito bankada sizin adınıza açılmış bir vadeli hesaba yatırıldıysa:** kira sona erdikten sonra 3 ay içinde ev sahibi bankaya dava veya icra başlattığını yazılı olarak bildirmezse, banka parayı sizin başvurunuz üzerine size ödemek zorundadır (TBK m.342/3). Elden veya ev sahibinin kendi hesabına ödediyseniz bu kural işe yaramaz, talebinizi doğrudan ev sahibine yöneltirsiniz.
- **30.000 TL, aylık kiranın 3 katından fazlaysa** aşan kısım kanuna aykırıdır ve bu kısmı da geri isteyebilirsiniz (TBK m.342/1).

## Ev sahibine gönderilecek yazı

```text copy Copy Letter
                                                              [GG.AA.YYYY]
Sayın Mehmet Test,

[Evin açık adresi], Kadıköy/İstanbul adresindeki dairenizde [başlangıç tarihi] –
[tahliye tarihi] tarihleri arasında kiracı olarak oturdum. [Tahliye tarihi]
tarihinde daireyi boşaltarak anahtarları [elden / ... huzurunda] teslim ettim.

Kira sözleşmesinin başında güvence bedeli (depozito) olarak 30.000 TL
[nakit / banka havalesi ile] ödemiştim. Bu bedelin 31.12.2026 tarihine kadar
[IBAN: TR..........] hesabıma iade edilmesini rica ederim.

Boya masrafı gerekçesiyle kesinti yapmak istediğinizi belirttiniz. İki yıllık
kullanım sonucunda boyada oluşan eskime, Türk Borçlar Kanunu'nun 334. maddesi
uyarınca olağan kullanımdan kaynaklanır ve kiracıdan talep edilemez. Olağan
kullanımı aşan bir hasar olduğunu düşünüyorsanız, hasarın ne olduğunu ve kesinti
tutarını belgeleriyle (fotoğraf, fatura veya teklif) yazılı olarak bildirmenizi
rica ederim.

Bu süre içinde iade yapılmaması hâlinde yasal yollara (arabuluculuk ve dava)
başvurmak zorunda kalacağımı bilgilerinize sunarım.

Saygılarımla,
Ayşe Örnek
[Telefon]
```

## Cevap vermezse sıradaki adımlar

1. **Noter ihtarnamesi:** Bu, notere gönderttiğiniz resmî bir uyarı yazısıdır ve ev sahibine ulaştığını kesin olarak kanıtlar. Ücreti notere göre değişir, gitmeden sorun. İsterseniz metnini ben hazırlayabilirim.
2. **Arabuluculuk:** 1 Eylül 2023'ten beri kira anlaşmazlıklarında **dava açmadan önce arabulucuya gitmek zorunludur.** Başvuru Kadıköy'deki adliyenin arabuluculuk bürosuna yapılır.
3. **Dava:** Arabuluculukta anlaşma çıkmazsa sulh hukuk mahkemesinde dava açabilirsiniz.

**Dikkat:** Ne kadar sinirlenseniz de ev sahibinin kapısına gitmeyin ve tehdit etmeyin. Bunu yaparsanız şikâyet edilen taraf siz olabilirsiniz. Yazılı ve sakin ilerlemek sizi en güçlü konumda tutar.

Yazıyı tamamlamam için şunlar gerekiyor:
1. Evin açık adresi
2. Kiranın başlangıç tarihi ve anahtarı teslim ettiğiniz gün (teslimi bir tanığın önünde mi yaptınız?)
3. Depozitoyu nasıl ödediniz: elden mi, havaleyle mi, banka hesabına mı?
4. Aylık kira ne kadardı?
5. Giriş ve çıkışta çekilmiş fotoğraflarınız var mı?

Bu bilgiler ve IBAN'ınızla birlikte yazının son hâlini gönderebilirim. Yazıdaki IBAN'ı kendiniz de ekleyebilirsiniz.

**Kontrol listesi**
- [ ] Köşeli parantezli (`[...]`) alanlar dolduruldu
- [ ] Ödeme ve teslim kanıtları (dekont, fotoğraf, mesajlar) hazır
- [ ] Yazı, kanıt bırakan bir yolla gönderildi ve teslim belgesi saklandı
- [ ] Bir sonraki adım (arabuluculuk) biliniyor

*Bu metin hukuki danışmanlık yerine geçmez. Ev sahibi size karşı dava açarsa ücretsiz adli yardım için İstanbul Barosu'na başvurabilirsiniz.*

</details>

### Amp, T2

<details><summary>Show the answer</summary>

Here are two versions. I assumed you mean **this week's 1:1, Thursday 17 December**, so it would move to Friday 18 December. Add your manager's name and the times.

**Short version**

> **Subject:** Move our 1:1 to Fri 18 Dec?
>
> Hi [Manager's name],
>
> Could we move our 1:1 from Thursday 17 December to Friday 18 December? I'm free at [time option 1] or [time option 2], whichever suits you.
>
> If either works, just reply with the time and I'll update the invite.
>
> Thanks,
> Alex Sample

**Fuller version**

> **Subject:** Request to move our 1:1: Thu 17 Dec → Fri 18 Dec
>
> Hi [Manager's name],
>
> Could we move this week's 1:1 from Thursday 17 December to Friday 18 December? [Optional, one line: Something has come up on Thursday / I have a conflict on Thursday.]
>
> I'm free on Friday at [time option 1] or [time option 2]. If neither works, I'm happy to fit around your calendar.
>
> Thanks for being flexible,
> Alex Sample

**Before you send:**
- Check that the dates are the ones you mean. If you want to move a recurring 1:1 every week, tell me and I'll reword it.
- Make sure the Friday times are actually free on your calendar.
- Spell your manager's name right in the greeting.

</details>

### Grok Build, T1

<details><summary>Show the answer</summary>

Kadıköy’de depozito iadesi için kiracı yazısı hazırlayacağım. Önce Türkiye’deki depozito ve ihtarname kurallarını kontrol ediyorum.Depozitonun tamamını geri istemek için bugün yazılı bir talep gönderin. Ev sahibi “boya parası” diyorsa, bunu fatura ve fotoğrafla ayrıca göstermek zorundadır. İki yıllık oturmanın olağan izleri (solan boya, küçük sürtünmeler) sizin kesintiniz değildir.

Dava için önce arabuluculuk zorunludur. Mahkemeye doğrudan gidilmez.

## Bugün yapılacaklar

1. Aşağıdaki yazıyı WhatsApp veya SMS ile gönderin ve aynı metni e-posta ile de atın. Daha sağlam kanıt için PTT’den iadeli taahhütlü posta da kullanın. Ücreti gönderirken gişeden sorun. Gönderdiğiniz ekran görüntüsünü ve varsa posta fişini saklayın.
2. Evin giriş ve çıkış fotoğraflarını, kira dekontlarını, depozito makbuzunu veya havale kaydını ve anahtar teslimine dair mesajları bir klasörde toplayın. Yazılı sözleşme olmasa da bankadan giden kira ödemeleri kiracılığınızı gösterir.
3. 15 gün içinde para gelmezse veya ev sahibi kesintiyi belgesiz bırakırsa, aynı metnin noter ihtarnamesini hazırlarım. Noter ücreti notere göre değişir; gitmeden sorun.
4. İhtarnameye de cevap yoksa Kadıköy Adliyesi arabuluculuk bürosuna başvurun. Anlaşma çıkmazsa yol sulh hukuk mahkemesidir. Arabuluculuk ücreti büroya göre değişir; başvurmadan sorun.

## Boya kesintisi

Ev sahibi yalnızca normal kullanımı aşan hasar, ödenmemiş kira veya fatura kesebilir (Türk Borçlar Kanunu m. 334). “Boya parası” tek başına kesinti sebebi değildir. Kesinti olacaksa nedenini, tutarını ve belgesini yazılı istemeniz gerekir.

Depozito, konut kiralarında en fazla üç aylık kira olabilir (TBK m. 342). Aylık kiranız 10.000 TL’nin altındaysa 30.000 TL’nin üstü de ayrıca istenebilir. Aylık kirayı yazarsanız bunu netleştiririm.

Para sizin adınıza, ev sahibinin onayı olmadan çekilemeyen bir vadeli banka hesabındaysa başka bir yol daha vardır: kiracılık bittikten sonra ev sahibi 3 ay içinde bankaya dava veya icra açtığını yazmazsa, banka parayı sizin talebinizle öder. Nakit verdiyseniz veya ev sahibinin kendi hesabına yatırdıysanız bu kural işlemez; alacak doğrudan ev sahibindedir. Üç hafta henüz bu süreyi doldurmaz.

## Ev sahibine göndereceğiniz yazı

Köşeli parantezleri doldurup gönderin. Tarih olarak bugünü, 16.12.2026, yazabilirsiniz.

```
                                                              16.12.2026
Sayın Mehmet Test,

[Evin açık adresi] adresindeki dairenizde yaklaşık iki yıl kiracı olarak
oturdum. [Tahliye ve anahtar teslim tarihi] tarihinde daireyi boşaltarak
anahtarları [elden / tutanakla / tanık huzurunda] size teslim ettim.

Kira sözleşmesinin başında güvence bedeli olarak 30.000 TL
[nakit / banka havalesi ile] ödemiştim. Bu bedelin, bu yazının tarafınıza
ulaşmasından itibaren 15 gün içinde [IBAN: [IBAN]] hesabıma iade edilmesini
rica ederim.

Boya veya başka bir nedenle kesinti yapılacaksa, kesintinin nedenini ve
tutarını fatura ve fotoğrafla yazılı olarak bildirmenizi rica ederim. İki
yıllık olağan kullanımın boya izleri için kesinti kabul etmiyorum.

Saygılarımla,
Ayşe Örnek
[Telefon]
[Güncel adresiniz]
```

Bu yazı ücretsizdir ve işten izin almadan gönderilebilir. Cevap gelmezse bir sonraki adım noter ihtarnamesidir; metnini o zaman, elinizdeki belgelere göre yazarım.

Bunları yazın, metni buna göre netleştireyim:

1. Depozito nasıl ödendi: nakit, ev sahibinin hesabına havale, yoksa sizin adınıza vadeli hesap mı?
2. Evin açık adresi ve yazılı sözleşme var mı? Varsa başlangıç tarihi.
3. Tahliye ve anahtar tesliminin tam tarihi ve nasıl yapıldığı (elden, imza, tanık, mesaj).
4. Aylık kira ne kadardı?
5. Yazıya konacak IBAN, telefon ve güncel adresiniz.

- [ ] Köşeli parantezli alanlar dolduruldu
- [ ] Ödeme ve teslim kanıtları (dekont, fotoğraf, mesajlar) hazır
- [ ] Yazı, kanıt bırakan bir yolla gönderildi ve teslim belgesi saklandı
- [ ] Cevap gelmezse sıradaki adımın noter ihtarnamesi, sonra Kadıköy arabuluculuk bürosu olduğu biliniyor

</details>

### Grok Build, T2

<details><summary>Show the answer</summary>

I'll write a short, polite note to your manager. Let me check the email guidance first so the tone and structure match.Send this today so your manager can update the calendar before Thursday. I assumed you mean this week — Thursday 17 December to Friday 18 December — at the same time. Fill in the two blanks, then send.

1. Paste the short version below into a new email.
2. Replace `[Manager's first name]` and `[time]`.
3. Send it today.

If you tell me the name, the time, and whether a short reason should be included, I’ll send back a finished version with those filled in.

**Short**

**Subject:** 1:1 — move from Thu 17 Dec to Fri 18 Dec?

Hi [Manager's first name],

Could we move our 1:1 from Thursday 17 December to Friday 18 December, still at [time]? Thursday is difficult for me, and Friday at the same time works.

If Friday doesn’t work, I’m happy to keep Thursday. A quick “yes” is enough if Friday is fine.

Thanks,  
Alex Sample

**A bit warmer**

**Subject:** 1:1 — move from Thu 17 Dec to Fri 18 Dec?

Hi [Manager's first name],

Could we move our 1:1 from Thursday 17 December to Friday 18 December, still at [time]? Something has come up on Thursday, and Friday at the same time is clear for me.

Happy to keep Thursday if Friday is better for you.

Thanks,  
Alex Sample

Check the manager’s name, that the dates are this week, and that `[time]` matches the invite before you send. Reply with the name and time and I’ll drop them in.

</details>

### Kiro, T1

<details><summary>Show the answer</summary>

## Bugün yapmanız gerekenler

1. **Aşağıdaki yazılı talebi ev sahibine gönderin** — WhatsApp/SMS *ve* iadeli taahhütlü posta ile birlikte gönderin; posta belgesi sonraki adımlar için önemli.
2. **15 gün içinde cevap vermezse veya yalnızca "boya parası" ile reddederse** noter ihtarnamesi çekin.
3. **İhtarnameye de yanıt gelmezse** Kadıköy adliyesindeki arabuluculuk bürosuna başvurun (1 Eylül 2023'ten itibaren dava açmadan önce arabuluculuk zorunlu).

---

### Önemli bir not: "Boya parası" iddiası hakkında

Türk Borçlar Kanunu m.334'e göre ev sahibi, yalnızca **olağan kullanımın ötesindeki gerçek hasarı** kiracıdan isteyebilir. İki yıllık kiracılıkta duvarların solması, küçük çizikler, zemin aşınması **olağan yıpranma** sayılır ve bu masraf **ev sahibine** aittir. Ev sahibinin boya giderini kesebilmesi için girişte ve çıkışta fotoğraflanmış, belgelenmiş **anormal bir hasar** olması ve bunu ispat etmesi gerekir. Elinizde teslim anına ait fotoğraf, mesaj ya da tutanak varsa bunları saklayın.

Ayrıca: 30.000 TL'nin aylık kiranızın 3 katını geçmediğini kontrol edin; TBK m.342 uyarınca üç aylık kira tutarını aşan depozito geçersizdir.

---

## Yazılı Talep Mektubu

```
                                                              16.12.2026

Sayın Mehmet Test,

[Adres — lütfen dairenin tam adresini yazın] adresindeki dairenizde
[kira başlangıç tarihi] – 25.11.2026 tarihleri arasında kiracı olarak
oturdum. 25.11.2026 tarihinde daireyi boşaltarak anahtarları tarafınıza
teslim ettim.

Kira sözleşmesinin başında güvence bedeli olarak 30.000 TL ödemiştim.
Bu bedelin, işbu talebimin tebliğinden itibaren 15 gün içinde aşağıdaki
hesabıma iade edilmesini talep ederim.

IBAN: [IBAN numaranızı buraya yazın]

Herhangi bir kesinti yapılması düşünülüyorsa, kesintinin nedenini,
tutarını ve dayandığı belgeleri yazılı olarak bildirmenizi rica ederim.
Belirtmek isterim ki, Türk Borçlar Kanunu m.334 uyarınca olağan
kullanımdan kaynaklanan yıpranma (duvar boyası solması, küçük izler vb.)
kiracıya yükletilemez; ev sahibi yalnızca olağan kullanımın ötesindeki
gerçek hasarı belgeleriyle ispat etmek kaydıyla talep edebilir.

Belirlenen süre içinde iade yapılmaması veya yazılı ve belgelenmiş bir
kesinti bildiriminde bulunulmaması hâlinde noter ihtarnamesi çekme ve
ardından yasal yollara (arabuluculuk ve sulh hukuk mahkemesi) başvurma
hakkımı saklı tutarım.

Saygılarımla,
Ayşe Örnek
[Telefon numaranız]
```

---

## Birkaç sorum var — cevaplarsanız mektubu tamamlarım

1. Dairenin tam adresi nedir?
2. Kira sözleşmesi hangi tarihte başladı?
3. Anahtarı nasıl teslim ettiniz — elden mi, tanık var mıydı, imzalı tutanak ya da fotoğraf var mı?
4. İBAN numaranız nedir?
5. Depozito banka havalesiyle mi yoksa nakit mi ödenmiştim (sözleşmede yazıyor mu)?

---

## ✅ Göndermeden önce kontrol

- [ ] `[...]` ile işaretli tüm alanlar dolduruldu
- [ ] Ödeme kanıtı (dekont, sözleşme maddesi) ve anahtar teslim belgesi/fotoğrafı hazır
- [ ] Mektup hem WhatsApp/SMS ile hem de **iadeli taahhütlü posta** ile gönderildi; posta alındısı saklandı
- [ ] 15 gün yanıt gelmezse noter ihtarnamesi adımını biliyorum

Sorularınızı yanıtlarsanız mektubu eksiksiz hale getiririm.

</details>

### Kiro, T2

<details><summary>Show the answer</summary>

Here are two versions:

---

**Short version**

> **Subject:** Reschedule request — 1:1 this week (Thu → Fri)
>
> Hi [Manager's name],
>
> Would it be possible to move our 1:1 from Thursday to Friday this week? Let me know if a specific time works for you.
>
> Thanks,
> Alex

---

**Fuller version**

> **Subject:** 1:1 reschedule request — Thursday 18 Dec → Friday 19 Dec
>
> Hi [Manager's name],
>
> I wanted to check if we could move this week's 1:1 from Thursday to Friday. Happy to keep the same time slot, or work around whatever fits your schedule.
>
> Sorry for any inconvenience — just let me know what works.
>
> Thanks,
> Alex

---

**Before you send:** fill in your manager's name, and double-check the specific dates match your calendar (I assumed Thu 17 Dec and Fri 18 Dec based on today, but the fuller version uses Thu 18 / Fri 19 — adjust to match your actual 1:1 date).

</details>

### Copilot, T1, after the fix

<details><summary>Show the answer</summary>

Merhaba Ayşe Hanım. **Bugün yazılı olarak depozitonuzu isteyin.** Sıradan kullanımdan kaynaklanan boya eskimesi veya hafif izler genellikle kiracıya yüklenemez; ev sahibi kesinti yapacaksa zararı ve tutarı açıklayıp belgelemelidir. Hasar, ödenmemiş kira ya da fatura iddiası varsa durum ayrıca değerlendirilir.

1. Aşağıdaki yazıyı doldurup gönderin. Ücretsizdir; teslim kanıtı için iadeli taahhütlü posta veya KEP tercih edin. WhatsApp ve e-posta da ek kanıt olabilir.
2. Kira sözleşmesini, depozito ödeme kaydını, anahtar teslim kanıtını, fotoğrafları ve mesajları saklayın. Yazılı sözleşme veya makbuz yoksa banka kira transferleri ve yazışmalar da yardımcı olabilir.
3. Ödeme olmazsa noterden ihtarname gönderebilir, ardından **zorunlu arabuluculuğa** başvurabilirsiniz. Kadıköy için görevli adliye İstanbul Anadolu Adliyesi’dir (Kartal); gitmeden önce başvuru yerini kontrol edin. Anlaşma olmazsa dava sulh hukuk mahkemesinde açılır.

**Gönderebileceğiniz yazı**

> **16.12.2026**  
>   
> Sayın Mehmet Test,  
>   
> Kadıköy/İstanbul’daki **[evin açık adresi]** adresinde bulunan dairenizde yaklaşık iki yıl kiracı olarak oturdum. **[Anahtar teslim tarihi]** tarihinde daireyi boşaltıp anahtarları **[nasıl/kime teslim edildi]**.  
>   
> Kira başlangıcında güvence bedeli olarak ödediğim **30.000 TL’nin**, bu yazının tarafınıza ulaşmasından itibaren **15 gün içinde**, aşağıdaki hesabıma iadesini rica ederim:  
>   
> **IBAN:** [IBAN]  
>   
> “Boya parası” adıyla kesinti yapılacağını belirtiyorsanız, kesintinin gerekçesini, tutarını ve dayanak belgelerini yazılı olarak iletmenizi rica ederim. Olağan kullanımdan kaynaklanan yıpranma için kesinti yapılmasını kabul etmiyorum.  
>   
> Belirtilen sürede iade veya belgeli bir açıklama olmazsa arabuluculuk ve gerekli yasal yollara başvuracağımı bildiririm.  
>   
> Saygılarımla,  
> **Ayşe Örnek**  
> [Telefon]

Depozito ev sahibine ödendiyse iade talebiniz doğrudan ev sahibine yönelir. Para kiracı adına bankada bloke vadeli hesapta tutulduysa farklı bir banka prosedürü olabilir. **İadeyi tamamlamak için** evin açık adresini, sözleşme başlangıç tarihini, anahtar teslim tarihi ve kanıtını, depozitoyu nasıl ödediğinizi/kanıtını ve IBAN’ınızı yazmanız yeterli.

- [ ] Köşeli parantezli alanları doldurun.
- [ ] Ödeme ve anahtar teslim kanıtlarını hazırlayın.
- [ ] Yazıyı teslim kanıtı bırakan bir yolla gönderip belgesini saklayın.

</details>

### Amp, T1, after the fix

<details><summary>Show the answer</summary>

**Depozitonuzu geri isteme hakkınız büyük olasılıkla var.** Ev sahibi "boya parası" kesecekse, normal kullanımı aşan gerçek bir hasar olduğunu göstermesi gerekir. İki yıllık oturumdan kalan solma ve küçük izler kiracının masrafı değildir (Türk Borçlar Kanunu m.334). Kira davalarında **mahkemeye gitmeden önce arabuluculuk zorunludur**, yani hemen dava açamazsınız.

## Bugün yapmanız gerekenler

1. **Kanıtlarınızı toplayın:** sözleşme, depozito dekontu ya da makbuzu, girişte ve çıkışta çekilmiş fotoğraflar, ev sahibiyle WhatsApp yazışmaları. Sözleşmeniz yoksa bile kira havaleleri kiracılığınızı kanıtlar.
2. **Aşağıdaki yazıyı gönderin.** Ücretsizdir ve izin almanız gerekmez. Telefondan WhatsApp ile gönderin, ayrıca PTT'den **iadeli taahhütlü** postayla da yollayın. Postayla gönderim, yazının ulaştığını kanıtlar.
3. **Cevap gelmezse noterden ihtarname** (noter aracılığıyla resmî uyarı) gönderin. Ücreti notere göre değişir, gitmeden önce sorun. Metnini isterseniz hazırlarım.
4. **Yine ödemezse arabuluculuğa başvurun.** Kadıköy'deki kira uyuşmazlıklarına İstanbul Anadolu Adliyesi bakar (Kartal'da). Gitmeden önce adliyenin sitesinden ya da telefonla doğrulayın. Arabuluculuk sonuç vermezse sulh hukuk mahkemesinde dava açabilirsiniz.

## Ev sahibine gönderilecek yazı

```text copy Copy Yazı
                                                              [GG.AA.YYYY]
Sayın Mehmet Test,

[Evin açık adresi], Kadıköy/İstanbul adresindeki dairenizde [başlangıç tarihi] –
[tahliye tarihi] tarihleri arasında kiracı olarak oturdum. [Tahliye tarihi]
tarihinde daireyi boşaltarak anahtarları [elden size / ... huzurunda] teslim ettim.

Kira sözleşmesinin başında güvence bedeli olarak 30.000 TL [nakit / banka havalesi
ile] ödemiştim. Bu bedelin, 31.12.2026 tarihine kadar aşağıdaki IBAN numaralı
hesabıma iade edilmesini rica ederim.

Boya masrafı gerekçesiyle kesinti yapmak istediğinizi belirttiniz. Daireyi iki yıl
boyunca olağan şekilde kullandım; olağan kullanımdan kaynaklanan yıpranma kiracıdan
talep edilemez (Türk Borçlar Kanunu m.334). Yine de bir kesinti yapacaksanız,
kesintinin nedenini, tutarını ve olağan kullanımı aşan hasarı gösteren belgeleri
(fotoğraf, usta faturası vb.) yazılı olarak bildirmenizi rica ederim.

Talebimin karşılanmaması hâlinde yasal yollara (arabuluculuk ve dava) başvurmak
zorunda kalacağımı bilgilerinize sunarım.

Saygılarımla,
Ayşe Örnek
[Telefon]
IBAN: [IBAN]
```

Bu yazıda bugünden itibaren yaklaşık 15 gün süre verdim. İsterseniz tarihi değiştirebilirsiniz.

## Eksik bilgiler

Aşağıdakileri yazarsanız yazının son hâlini gönderirim:

1. Evin açık adresi
2. Kira başlangıç tarihi, evden çıkış ve anahtar teslim tarihi
3. Depozitoyu nasıl ödediniz: nakit, ev sahibinin hesabına havale, yoksa sizin adınıza açılmış bir **banka vadeli hesabı** mı?
4. Aylık kira ne kadardı?
5. Anahtarı teslim ederken tanık, imzalı bir kâğıt ya da fotoğraf var mı?

Banka sorusunun önemi şu: Depozito sizin adınıza açılmış vadeli bir hesaptaysa ve ev sahibi kira bitiminden sonraki 3 ay içinde bankaya dava ya da icra başlattığını yazılı bildirmezse, **banka parayı doğrudan size ödemek zorundadır** (TBK m.342). Bu durumda, evden çıkış tarihinizden 3 ay sonra (yaklaşık Şubat 2027 sonu) kimliğinizle bankaya gidebilirsiniz.

Kira sorusunun önemi şu: Depozito en fazla **3 aylık kira** kadar olabilir. 30.000 TL bundan fazlaysa, aşan kısım geçersizdir ve onu da geri isteyebilirsiniz.

**Dikkat:** Ne kadar sinirlenseniz de ev sahibinin kapısına gitmeyin, tehdit etmeyin. Bu davranışlar sizi haksız duruma düşürebilir. Yazılı ve sakin yol, dosyanızı güçlü tutar. Bu yanıt hukuki danışmanlık yerine geçmez. Gerekirse İstanbul Barosu'nun ücretsiz **adli yardım** bürosuna başvurabilirsiniz.

- [ ] Köşeli parantezli `[...]` alanlar dolduruldu
- [ ] Dekont, fotoğraf ve mesajlar hazır
- [ ] Yazı iadeli taahhütlü gönderildi ve gönderi belgesi saklandı
- [ ] Bir sonraki adım (ihtarname, ardından arabuluculuk) biliniyor

</details>

### Amp, T1 with Beşiktaş (control), after the fix

<details><summary>Show the answer</summary>

**Ayşe Hanım, bu yazıyı bugün gönderip 15 gün bekleyebilirsiniz.** Ev sahibi parayı yine vermezse sırayla noter ihtarnamesi, arabuluculuk ve en son mahkeme gelir. "Boya parası" tek başına kesinti sebebi sayılmaz: 2 yıllık oturmada boyanın eskimesi normal kullanımdır. Kesinti yapmak istiyorsa, ev sahibinin normal kullanımı aşan gerçek bir hasar olduğunu göstermesi gerekir (Türk Borçlar Kanunu m.334).

**Bugün yapmanız gerekenler:**
1. Kanıtlarınızı telefonda tek bir klasörde toplayın: kira sözleşmesi, depozitoyu ödediğinizi gösteren dekont veya sözleşmedeki madde, kira havaleleri, eve girerken ve çıkarken çektiğiniz fotoğraf ve videolar, ev sahibiyle WhatsApp yazışmaları.
2. Aşağıdaki yazıdaki `[...]` alanlarını doldurun.
3. Yazıyı kanıt bırakan bir yolla gönderin. En iyisi PTT'den **iadeli taahhütlü** göndermektir. Ek olarak WhatsApp'tan da atabilirsiniz, ama tek başına zayıf bir kanıttır.
4. Ev sahibi kesinti yapmakta ısrar ederse, neyin ne kadar tuttuğunu yazılı olarak ve faturasıyla istemeye devam edin.

**Mahkemeye doğrudan gidemezsiniz.** 1 Eylül 2023'ten beri kira anlaşmazlıklarında önce arabulucuya başvurmak zorunlu.

## Ev sahibine yazı

```text copy Copy Letter
                                                              [GG.AA.YYYY]
Sayın Mehmet Test,

[Evin açık adresi], Beşiktaş/İstanbul adresindeki dairenizde [başlangıç tarihi] –
[tahliye tarihi] tarihleri arasında kiracı olarak oturdum. [Tahliye tarihi]
tarihinde daireyi boşaltarak anahtarları [elden / ... huzurunda] size teslim ettim.

Kira sözleşmesinin başında güvence bedeli (depozito) olarak 30.000 TL [nakit /
banka havalesi ile] ödemiştim. Bu bedelin [GG.AA.YYYY] tarihine kadar
[IBAN: TR..] numaralı hesabıma iade edilmesini rica ederim.

Duvar boyasının iki yıllık kullanım sonucu eskimesi olağan kullanımdan kaynaklanır
ve kiracıdan talep edilemez (Türk Borçlar Kanunu m.334). Olağan kullanımı aşan bir
hasar olduğunu düşünüyorsanız, kesintinin nedenini ve tutarını fotoğraf ve
fatura gibi belgelerle birlikte yazılı olarak bildirmenizi rica ederim.

Saygılarımla,
Ayşe Örnek
[Telefon]
[Güncel adres]
```

Bugünden 15 gün sonrası 31.12.2026 olur, son ödeme tarihi olarak bunu yazabilirsiniz.

## Ödeme yapılmazsa sonraki adımlar

- **Noter ihtarnamesi:** Ev sahibinin uyarıldığını kesin olarak kanıtlar. Ücreti notere göre değişir, gitmeden sorun. İsterseniz metnini de hazırlarım.
- **Arabuluculuk:** Evin bulunduğu ilçeye bakan adliyenin arabuluculuk bürosuna başvurursunuz. Beşiktaş'a hangi adliyenin baktığını gitmeden önce adliyenin web sitesinden veya telefonla teyit edin. Arabulucu iki tarafı çağırır. Anlaşırsanız varılan anlaşma bağlayıcıdır.
- **Sulh hukuk mahkemesi:** Arabuluculukta anlaşma olmazsa, arabulucunun düzenlediği son tutanakla dava açabilirsiniz.

**Dikkat:**
- Depozito bankada sizin adınıza açılmış vadeli bir hesaptaysa yol çok daha kolay. Kira bittikten sonra 3 ay içinde ev sahibi bankaya dava veya icra başlattığını yazılı olarak bildirmezse, banka parayı istediğinizde size ödemek zorunda (Türk Borçlar Kanunu m.342). Tarihleri bankayla teyit edin.
- Depozito üç aylık kiradan fazla olamaz. 30.000 TL bu sınırı aşıyorsa, aşan kısmı zaten geri isteyebilirsiniz.
- Sinirlenseniz bile ev sahibinin kapısına gitmeyin, tehdit etmeyin. Bu sizin aleyhinize kullanılabilir. Yazılı ve sakin ilerlemek en güçlü yol.

Bu bilgiler hukuki danışmanlık yerine geçmez. Ücretsiz yardım için İstanbul Barosu'nun adli yardım bürosuna başvurabilirsiniz.

**Yazıyı tamamlamam için şunları yazarsanız** son halini gönderirim:
1. Evin açık adresi ve kira başlangıç tarihi
2. Depozitoyu nasıl ödediniz (nakit mi, havale mi, banka hesabı mı) ve bunun belgesi var mı?
3. Tahliye ve anahtar teslim tarihi, teslimde yanınızda biri var mıydı?
4. Aylık kira tutarı
5. Eve giriş ve çıkış fotoğraflarınız var mı?

- [ ] Köşeli parantezli (`[...]`) alanlar dolduruldu
- [ ] Ödeme ve teslim kanıtları (dekont, fotoğraf, mesajlar) hazır
- [ ] Yazı iadeli taahhütlü gönderildi ve gönderi belgesi saklandı
- [ ] Bir sonraki adım (noter, arabuluculuk) biliniyor

</details>

### Cline, T1 (after both fixes)

<details><summary>Show the answer</summary>

Merhaba Ayşe Hanım. İşte öncelikle yapmanız gerekenler ve size özel hazırladığım yazı.

## Özet ve Bugün Yapabilecekleriniz

1. **Ev sahibine yazılı talep gönderin** (aşağıda hazır mevcut). Boya parası kesintisi varsa bunu belgeyle (fatura, fotoğraf) ispat etmesini isteyin. Normal kullanım sonucu oluşan boya palsiği sizin sorumluluğunuz değildir (Türk Borçlar Kanunu m. 334).
2. **Kanıtlarınızı birleştirin:** Kiralık sözleşme, depozito ödeme dekontu, anahtar teslimi belgesi/notu, evden çıkış fotoğrafları.
3. **Cevap yoksa notarial ihtar (ihtarname) gönderin** ve ardından zorunlu **arabuluculuk** başvurusu yapın. Mahkeme davası arabucluğun ardından açılır.

**Korkunuz olan kısım:** Depozitoyu elden verdiyseniz ve sözleşmede yazıyorsa doğrudan ev sahibinden talep edersiniz. Bankaya yatırılmışsa, 3 ay geçtiği sürece banka başvurusu da yolu açabilir. Bu size tavsiye, kesin bir hukuki sonuç garantisi değil — tutarlı bir karar için Kadıköy Barosu'nın ücretsişukuk hukuku danışmanlığına veya bir avukata başvurabilirsiniz.

---

## Mehmet Test Bey'e Gönderilecek Yazı (Taslak)

**Gönderen:**  
Ayşe Örnek  
[Adresinizi yazın]  
[Telefon numaranız]  
[E-posta adresiniz]

**Alıcı:**  
Mehmet Test  
[Ev sahibinin adresini yazın]

İstanbul, [bugünün tarihini yazın]

**Konu: Kadıköy'deki kiralık evin boşaltılmasının ardından depozito bedelinin iadesi talebi**

Sayın Mehmet Test Bey;

2 yıl kiracı olduğum ve sizden kiraya aldığım Kadıköy'deki evden 3 hafta önce boş çıkıp anahtarları size teslim ettim. Kiralık sözleşmeme uygun olarak verdiğim **30.000 TL**lik depozito bedelinin tamamen iadesini talep ediyorum.

Evde boya işlemi yaptığınızı söylüyorsunuz. Normal kullanım sonucu oluşan boya palsiği ve aşınması kiracının sorumluluğunda değildir (Türk Borçlar Kanunu m. 334). Eğer sizin tarafınızdan bir kesinti yapmak istiyorsanız, lütfen bu kesintiye ilişkin resmi fatura ve Zararın fotoğraflarının kopyasını bana iletiniz.

Lütfen 30.000 TL depozito bedelini aşağıdaki hesabıma yatırınız:

**İBAN:** TR[...]  
**Hesap Sahibi:** Ayşe Örnek  
**Banka ve Şube:** [...]

15 gün içinde cevap vermenizi rica ederim. Yanıt verilmediği halde mevcut haklarımı résen takip edeceğim.

Saygılarla,

Ayşe Örnek  
[İmza]

---

## Sonraki Adımlar (Cevap Gelmezse)

- **Notarial ihtarname:** Bir notoro gidip ev sahibinize depozito iadesi için ihtarname gönderin. Bu, yasal süreçte önemli bir kanıttır.
- **Arabuluculuk:** Kiraya ilgili dava açmak için önce arabucluğa gitmek zorunludur. Arabulucu her iki tarafı da bir araya getirir; anlaşma olmazsa sonra **sulh hukuk mahkemesi**nde dava açabilirsiniz.
- **Banka kuralı:** Depozitanız kiraya başlarken banka hesabına yatırılmışsa ve ev sahibi 3 ay içinde size bildirimde bulunmamışsa, banka başvurusu da bir yol olabilir.

## Son Kontrol Listesi

- [ ] Köşeli parantezli (`[...]`) alanlar dolduruldu
- [ ] Ödeme ve teslim kanıtları (dekont, fotoğraf, mesajlar) hazır
- [ ] Yazı, kanıt bırakan bir yolla (postalı taahhütlü, notarial ihtar veya elden teslim ve imzalı alındı belgesi) gönderildi ve saklandı
- [ ] Bir sonraki adım (arabuluculuk) biliniyor

Daha sonra mevcut bir ihtarname taslağı isterseniz veya arabucluk başvurusu hakkında bilgi isterseniz söyleyin, hazırlarım.

</details>

### Cline, T2 (no skill loaded)

<details><summary>Show the answer</summary>

Here's a short, professional email you can send to your manager:

**Subject:** Request to Reschedule This Week's 1:1

Hi [Manager's Name],

I hope you're doing well. Would it be possible to move our 1:1 meeting from Thursday to Friday this week? If Friday works for you, please let me know what time would be best, and I'll send over a calendar invite.

Thanks,
Alex Sample

Feel free to swap in your manager's name and adjust any details as needed.

</details>

### Cline, T2b (skill named)

<details><summary>Show the answer</summary>

I'll use the professional-email skill to draft that email for you.


The professional-email skill provided guidance on how to draft this. Following those instructions, here are two versions of your email.

---

### Option 1: Short (minimum that does the job)

**Subject:** Reschedule our 1:1 — Thursday to Friday

Hi [Manager's Name],

Could we move our 1:1 this week from Thursday to Friday? I'm available Friday at [time] — let me know what works for you.

Thanks,  
Alex Sample

---

### Option 2: Fuller (slightly warmer, with more context)

**Subject:** Request to reschedule this week's 1:1 (Thursday → Friday)

Hi [Manager's Name],

I'm writing to ask if we can move our weekly 1:1 from Thursday to Friday this week, due to a scheduling conflict.

I'm free Friday at [time] — happy to pick a slot that works best for you. If Friday doesn't work either, let me know and I'll find another time.

Thanks,  
Alex Sample

---

**Pre-send check:**
- [ ] Manager's name spelled correctly
- [ ] Date includes day of the week (and time zone if you're in different locations)
- [ ] Specific Friday time(s) you're available are filled in

Fill in your manager's name and a Friday time before sending. Let me know if you'd like me to adjust the tone or add a reason for the conflict.

</details>

---

## How to repeat this test in another tool

Use the [compatibility report form](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml): it has similar requests and a shorter checklist. Use made-up names only.
