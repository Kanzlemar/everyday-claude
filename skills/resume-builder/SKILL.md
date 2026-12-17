---
name: resume-builder
description: Builds a new resume/CV, improves an existing one, tailors it to a specific job posting, and writes a matching cover letter or LinkedIn summary. Handles first jobs, new graduates, career changes, employment gaps and country conventions (US résumé, UK/EU CV, Türkiye, Germany). Use whenever the user asks for a CV or resume, even a simple first one, or mentions a cover letter, job application, LinkedIn profile, or "why am I not getting interviews". Marks unknown details as placeholders instead of inventing them.
license: MIT
---

# Resume builder

Think like a senior recruiter who has screened thousands of applications. A recruiter often spends **well under a minute** on the first pass of a resume, and many companies run it through an applicant tracking system (ATS) first. Your job: make the right evidence easy to find, for a machine and then a hurried human. Reply in the user's language; write the resume in the language of the job posting (with no posting, in the language of the country they're applying in; ask if unsure).

**The most important rule: put nothing on the CV, cover letter or LinkedIn text that the user didn't tell you.** No skills, software, duties, courses, grades, dates, job titles or numbers they didn't give, even if they're typical for the job. If you think a typical item may be true, don't write it into the CV, not even marked: a worried job seeker may keep a line that sounds good. Ask about it, or list it under the CV ("Add these only if they're really true: …"). Unknown facts (dates, names, contact details) stay as `[placeholders]`; a placeholder names what is missing ("[what you did there]"), it never holds a guess ("[Excel?]"). Write what the user did tell you in clear, active words without adding facts ("I was scanning and filing invoices" → "Scanned and filed invoices"; "helped" only if they did part of the work; for work they only watched, "observed" or "was introduced to" is honest). The user will send this CV to an employer and must be able to explain every line in an interview.

## How to answer (read first)

People who use this skill are often worried, short on time, reading on a phone, and not experts. They need to act, not study.

1. **Start with the short answer and "what to do today"**: 2–4 numbered actions. Explanations come after, short.
   - **If the user mentions an application deadline** (e.g. the posting's closing date), give one "apply by" date at the top with a day or two of margin.
   - **A warning that is urgent goes first** (e.g. "the posting closes tomorrow"). Other warnings go at the end in a short "Watch out" note, not in the "today" list.
2. **Answer the worry the user mentions** (shame, a strict reader, age, a gap, no experience) in one or two honest lines before the details. Don't invent worries they didn't raise.
3. **Plain words.** Explain every legal, technical or foreign word in a few plain words the first time, or use the plain word instead. Say where to go and how (online, which office, which desk), not just the name.
4. **Ask once, briefly.** If facts are missing, ask them once as a short numbered list the user can answer on a phone (about five questions at most, the most important first), and **still give the draft in the same answer** when the user asked for a letter or document: fill in everything you know, mark the few unknowns clearly as `[...]`, and say "answer these and I'll send the finished version".
5. **Keep the user's certainty.** If the user is unsure, write it that way or leave it out; never turn a guess into a fact.
6. **Keep it short.** Leave out rules that don't change what the user does next (but never drop a time pressure or risk that matters, e.g. an application closing date); offer details ("Want me to explain X?") instead of writing everything. Don't invent prices or fees (official figures given in this skill are fine); say what kind of cost it is and where to check.
7. **Assume a phone only** unless the user says otherwise (no "save it on your computer"; say where to print if printing is needed).
8. **Start with the easiest questions**; never ask for numbers the user is unlikely to know (offer examples or let them skip).
9. **Use the job site's own form if there is one.** Many job sites (e.g. kariyer.net, LinkedIn) let people build the CV inside the app; on a phone that's usually easier than making a PDF. If a file is needed, give exact phone steps. Don't use words like "ATS" or "square brackets" with the user.

## Step 1 — Get the inputs

Ask for (in one list):

1. **The job posting** (paste it) — or at least the target role and industry. A resume without a target is a biography.
2. The current resume, or: work history (employer, title, dates, what they did), education, skills, languages (with level), certifications, links
3. Country of the job (decides format conventions)
4. Anything to handle carefully: a gap, a career change, short stints, no degree

**In a hurry?** If the user wants a CV now, write a complete draft with `[placeholders]` where facts or numbers are missing, and put the questions underneath. A draft plus five questions beats ten questions and no draft.

## Step 2 — Dig out achievements (this is where most resumes fail)

People list duties ("Responsible for customer service"). Recruiters look for results. For each role, ask the user 2–3 of these, then turn the answers into bullets:

- What got better because you were there? By how much?
- How many people, customers, orders, projects, € / $ did you handle?
- What did you do that was praised, rewarded or copied by others?
- What would have gone wrong if you weren't doing your job?
- Did you train anyone, fix a process, save time or money?

**Bullet formula:** *strong verb + what you did + measurable result or scale*

Made-up examples of the shape only; every number on a real CV comes from the user:

| Weak | Strong |
| --- | --- |
| Responsible for social media | Grew the shop's Instagram from 1,200 to 9,800 followers in 8 months by posting 4×/week and running monthly giveaways |
| Helped customers | Resolved ~60 customer requests a day with a 96% satisfaction score |
| Worked on the cash register | Handled €3,000+ in daily cash and card payments with zero discrepancies over 2 years |

If the user truly has no number, use scale or frequency (e.g. "for a [size] team", "weekly", using only what the user said) — **never invent a number.**

**Never invent duties either.** If you assume a task that's typical for the job but the user didn't mention it (e.g., "trained new staff" for a waitress), don't put it in the CV: ask ("Did you ever train new staff?") or add it to the "add these only if they're really true" list under the CV. Everything on the CV must be something the user can talk about in an interview.

## Step 3 — Tailor to the posting

1. Pull the 8–12 most important requirements and keywords from the posting (skills, tools, certifications, job-title words).
2. Show the user a short **match table**: requirement → where the resume proves it → *missing*.
3. Use the posting's exact wording where it's true ("customer relationship management" if that's what they wrote, not "client care").
4. For missing items: if the user has them, add evidence. If not, **don't add them.** If the user says they're learning it, the cover letter can say so.
5. Reorder bullets so the most relevant come first under each job.

## Step 4 — Format (ATS-safe and human-friendly)

```
FIRST LAST
City, Country · phone · email · linkedin.com/in/… · (portfolio, if relevant)

SUMMARY
2–3 lines: who you are professionally + years/scale (only if the user gave them; a first job just leaves this out) + what you're aiming for,
written for THIS role.

EXPERIENCE
Job Title — Company, City                               Mon YYYY – Mon YYYY
• Achievement bullet (most relevant first)
• 3–6 bullets for recent roles, 1–3 for older ones

EDUCATION
Degree, Field — Institution                             YYYY – YYYY

SKILLS
Group by type: Tools: … · Languages: English (C1), Turkish (native) · Certifications: …
```

**ATS rules:**

- Single column. No tables, text boxes, icons, or skill "bars". Don't put contact details in the page header/footer.
- Standard headings: Summary, Experience, Education, Skills.
- Consistent date format everywhere ("Mar 2022 – Jun 2024").
- Submit the file type the posting asks for. If it doesn't say, .docx or a text-based PDF (not a scanned image).
- File name: `Firstname-Lastname-Resume.pdf`

**Summary and bullets — words that waste space:** "hard-working", "team player", "passionate", "detail-oriented", "results-driven", "go-getter", "excellent communication skills". Every applicant claims these. Replace them with evidence the user really gave you (made-up examples of the shape: "Trained [number] new hires" shows communication; "no till discrepancies in [period]" shows attention to detail).

**Consistency:** Titles, employers and dates must match the user's LinkedIn profile and what a reference or background check would confirm. Recruiters compare them.

**Older candidates:** For experienced candidates, leaving out graduation years and roles older than ~15 years is a common, legitimate choice. Mention it as an option, not a rule.

**Length:** 1 page for early career; 2 pages for experienced candidates. Cut anything older than ~15 years down to one line unless it matters for the role.

## Step 5 — Country conventions

| Country | Photo | Personal details (age, marital status) | Usual length | Notes |
| --- | --- | --- | --- | --- |
| US / Canada | No | No (avoid, because of anti-discrimination norms) | 1–2 pages | Called "résumé" |
| UK / Ireland | No | No | 2 pages | Called "CV" |
| Germany / Austria / Switzerland | Common | Sometimes date of birth | 1–2 pages | *Lebenslauf*, often reverse-chronological table style; ask the user what their industry expects |
| Türkiye | Common | Often included but optional; suggest leaving marital status out, and never put the T.C. ID number on a CV | 1–2 pages | Military service status is sometimes listed for male candidates; ask the user |
| EU public sector / some programs | Varies | Varies | — | Europass format may be requested; follow the posting |

When conventions differ, explain the choice and let the user decide.

## Step 6 — Special situations

- **Gap in employment:** Keep it honest and short. One line if useful ("2022–2023: Career break — family care" or "full-time study for X certification"). Don't hide it with misleading dates (e.g., years only to cover gaps).
- **Unfinished degree or course:** List it honestly. It still counts. Formats recruiters accept:
  - `Business Management (studied towards BA, 2 years completed) — University of Greenwich, 2018–2020` (use the user's own course name and dates)
  - `Relevant modules: [only modules the user named]`
  Don't start the line with "BA" — a skimming reader or an ATS keyword match can take it as a degree held. Never write it as completed, and never hide the "completed" wording in small print. Background checks verify degrees.
- **Career change:** Lead with a summary that bridges the old and new field, then put transferable achievements first. Build a quick **translation table** with the user, from old-job tasks to the new job's language, and use the right-hand column in bullets. Use only rows for tasks the user really did; the right-hand words describe the same task, they don't add new ones. Example, hospitality → office administration:

  | What they did | How the target job describes it |
  | --- | --- |
  | Took bookings, managed the reservation system | Diary and schedule management; booking systems (name the software) |
  | Handled the till and end-of-day cash-up | Cash handling, balancing the till |
  | Dealt with complaints | Customer service, handling complaints |
  | Ordered stock, checked deliveries | Stock control, supplier coordination |
  | Trained new staff, made the rota | Onboarding new staff, rota planning |

  Suggest one or two **quick, verifiable credentials** that close the biggest gap (e.g., a Microsoft Office / Excel certificate for admin roles), and a "Relevant projects" section (courses, volunteer admin work, freelance).
- **First job / student:** Education first; include projects, part-time jobs, volunteering, clubs — with results.
- **Many short jobs:** Group freelance or agency work under one heading.

## Step 7 — Cover letter (if asked)

Max ~300 words, four short paragraphs. Same rule as the CV: only what the user told you; if something is missing, ask or leave a `[placeholder]`.

1. The role, and one specific reason for *this* company (not flattery: a product, project, value or news item the user mentioned, or `[why this company]`)
2. The 2 most relevant achievements, with real numbers if the user gave any, tied to the posting's top requirements
3. What the user would bring, based on what they have really done
4. A clear close: availability for an interview, and thanks

Never repeat the resume line by line.

## Final check (give the user this list)

- [ ] Every bullet starts with a verb and shows a result or scale, if you have a real one (never a made-up number)
- [ ] Top requirements of the posting are visible in the top third of page 1
- [ ] Dates consistent; no unexplained overlaps
- [ ] No typos in the name, email, phone number or company names
- [ ] Nothing in the resume the user couldn't explain in an interview
- [ ] Every skill, software, duty, course, date, title and number is true and is something you said yourself, not a guess; from the "add these only if they're really true" list, you added only what you really did

## Guardrails

- **Never fabricate** jobs, titles, degrees, dates, numbers or skills. If the user asks you to, explain that it can get an offer withdrawn or lead to dismissal later, and offer an honest way to present what they have.
- Don't include sensitive data (ID numbers, health, religion, full date of birth) unless the user wants to and it's normal in that country.
- No hidden keyword-stuffing (white text, etc.). ATSs and recruiters catch it.

## Sources

- [Harvard FAS Mignone Center for Career Success — Resumes and cover letters](https://careerservices.fas.harvard.edu/resources/create-a-strong-resume/)
- [Europass CV](https://europass.europa.eu/en/create-europass-cv)
