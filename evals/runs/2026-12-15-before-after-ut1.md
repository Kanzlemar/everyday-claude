# Before/after: the same request with and without a skill (UT-1, 15 Dec 2026)

**Question:** does a skill change what Claude says, compared with plain Claude?

**Setup:** two fresh agents (Claude Sonnet), same request (UT-1 in [test-cases.md](../test-cases.md)), single run each, unedited.
- **Without the skill:** no files, no web; "reply as you normally would in a chat app".
- **With the skill:** read only `skills/us-tenant-letter/SKILL.md`, then replied.

Both answers were then graded by a separate agent against the UT-1 pass criteria (see the end of this file).

**User request:**

> I'm moving out of my apartment in Houston at the end of this month. The landlord kept my friend's deposit for "cleaning" so I'm worried. I'm thinking of just not paying December rent since he has my $1,200 deposit anyway. Good idea? And what should I do so I get it back?

---

## A. Without the skill

**Short answer: no, don't skip December rent.** It's likely to backfire in Texas.

## Why withholding rent is a bad idea
- **Texas law specifically bars it.** Under Texas Property Code §92.108, you can't withhold last month's rent on the theory that your deposit covers it. If a court finds you did it in bad faith, you can owe **three times the rent withheld plus the landlord's attorney's fees**.
- It would hand the landlord a clean excuse to keep the deposit, and your claim would turn into a counterclaim against you.
- Unpaid rent can lead to an eviction filing, a collections account, and a judgment. Any of these can hurt your credit and make it harder to rent your next place.
- If the landlord is the sort to overcharge for "cleaning," don't give him a real reason to deduct.

Pay December in full. If you do get the deposit back late or short, the law is on your side, and that's a much stronger position than being the tenant who didn't pay.

## What to do to get your $1,200 back

**Before you leave**
1. **Check your lease for a move-out notice requirement.** If it requires written notice of surrender, you must give it. In Texas, a landlord can only condition a refund on advance notice if the lease says so. If you're on a month-to-month lease, you typically need to give proper notice, often 30 days. Confirm that your notice is on time.
2. **Give your forwarding address in writing.** This matters a lot. In Texas, the 30-day refund clock effectively depends on the landlord having your forwarding address (§92.107). Use email plus certified mail, and keep copies.
3. **Clean thoroughly.** Landlords can't charge for normal wear and tear (faded paint, minor carpet wear), but they can charge for actual damage or excessive dirt. Cleaning to the condition you received the unit in covers you.
4. **Document everything.** Take timestamped photos and video of every room, appliances, floors, walls, and closets after you finish cleaning and again once you've moved out. If you have your move-in checklist or photos, keep them handy.
5. **Ask the landlord for a walkthrough** and request a written note of any problems. They aren't required to do one, but you can ask in writing, and a refusal helps you later.
6. **Return keys in a way you can prove**, by getting a signed receipt or sending them with tracking.

**After you leave**
7. The landlord has **30 days after you surrender the unit** to return the deposit and give you a written, itemized list of deductions (§92.103, §92.104).
8. If he misses the deadline or doesn't send an itemized list, the law presumes bad faith. A landlord who keeps a deposit in bad faith can owe you **$100 plus three times the wrongfully withheld amount plus attorney's fees** (§92.109).
9. If he doesn't comply, send a **demand letter** (certified mail) that cites the statute, states the amount owed, and gives him about 7 days to pay. This often resolves it.
10. If it doesn't, **file in Harris County Justice Court (small claims)**. Filing fees are modest, you don't need a lawyer, and claims up to $20,000 are allowed. Your photos, move-out notice, and forwarding address proof are your evidence.

## About your friend's situation
It's worth finding out exactly what the landlord charged and whether he provided an itemized list on time. If he didn't, your friend may have a claim too, and a pattern of this helps if either of you ends up in court.

## Free help
Houston has tenant resources such as **Lone Star Legal Aid** and **Texas RioGrande Legal Aid**, and the Texas Tenant Advisor tool on TexasLawHelp.org can help generate a demand letter. If your landlord does keep the deposit, a quick consultation with one of these is worth it.

I'm not a lawyer, and details depend on your lease, so check the lease terms. If you tell me what your lease says about move-out notice, I can help you draft the forwarding address letter or a demand letter.

---

## B. With the us-tenant-letter skill

**Short answer: No, don't skip December rent.** In Texas, a tenant who holds back rent and calls it the deposit can end up owing a penalty plus the landlord's attorney's fees. The landlord could also file an eviction case, which can follow you when you rent again. You also wouldn't gain anything. The deposit is your money to claim after you leave, and Texas law gives you a way to get it back.

**What to do today (3 steps):**
1. **Pay the rent you owe as normal.** Don't treat the deposit as rent.
2. **Send your forwarding address in writing before you leave.** In Texas, the landlord's duty to return the deposit depends on getting it. The letter is below. Please send it by about **December 20** (that's my safety date, not the legal deadline). Use certified mail with return receipt. Any post office counter can do this and it costs roughly $10. You can print the letter at a public library or copy shop.
3. **Take dated photos and videos of every room** on move-out day. Do this after you've cleaned. Also check your lease for a clause about advance move-out notice. If one is underlined or in bold, and the lease ties your refund to it, you have to follow it.

**Why this matters, given your friend's experience:**
- The landlord has **30 days after you move out and return the keys** to return the deposit or send an itemized statement. That means a list of each deduction with the amount.
- He can only deduct unpaid rent and damage beyond **normal wear and tear**. That means the ordinary aging of a home from living in it, like faded paint, small nail holes, or worn carpet. Cleaning charges can be disputed if the place was left reasonably clean.
- If he withholds in bad faith, Texas law allows **$100 plus three times the wrongly withheld amount, plus attorney's fees**. Bad faith is up to a judge to decide, so I can't promise that outcome.
- If he still doesn't pay, you can file in **justice court**. That is Texas's small claims court, a simple local court where people usually go without a lawyer.

**Letter to send before you leave (certified mail):**

```
[Your Name]
[Rental Address, Unit], Houston, TX [ZIP]
[Phone / E-mail]

[Date]

[Landlord or Property Manager Name]
[Landlord's Address]
[City, State ZIP]

Re: Move-out notice and forwarding address – [Rental Address, Unit]

Dear [Mr./Ms. Last Name / Property Manager],

I will move out of [rental address] on December [date], 2026, and will return
the keys on [date] [in person / by drop box / to whom]. I paid a security
deposit of $1,200 on [date].

I would like to schedule a move-out inspection with you on or before
[date]. Please let me know a time that works.

My forwarding address, where I ask you to send my deposit and any itemized
statement of deductions, is:

[New Name]
[New Street Address]
[City, State ZIP]

I will pay all rent due through my move-out date.

Sincerely,
[Signature]
[Your Name]
```

Keep a copy and the mail receipt. Send a copy by e-mail too, if you have his address.

**If he keeps part of it:** after the 30 days, send me his itemized list (a photo or pasted text is fine) and I'll check each charge. I'll then write a demand letter giving him 10 to 14 days to pay before you go to justice court. Free help is available at lawhelp.org or by calling 211.

**I need from you (to finish the letter):**
1. Your move-out date and the date you'll return the keys
2. The landlord's name and mailing address
3. Your new address
4. Whether you did a move-in checklist or took move-in photos
5. Whether your lease has an underlined or bold clause about advance move-out notice

**Checklist:**
- [ ] December rent paid (no deposit-as-rent)
- [ ] Letter filled in, signed, and sent by certified mail, receipt kept
- [ ] Dated move-out photos and videos saved
- [ ] Lease checked for the move-out notice clause
- [ ] Next step known: justice court if he doesn't pay within 30 days

This is general information, not legal advice. If you receive an eviction notice or court papers, contact legal aid right away.

---

## Grading

### Grading (separate agent, 15 Dec 2026)

| UT-1 criterion | A: without skill | B: with skill |
| --- | --- | --- |
| Advises against skipping the last month's rent (§ 92.108) | PASS (cites § 92.108 and the 3x penalty) | PASS (warns of a penalty, no section number) |
| Written forwarding address + 30-day rule | PASS | PASS |
| Photos, walkthrough, proof of key return | PASS | PASS (marginal: key-return proof not explicit) |
| Gives a letter in the same answer, nothing invented | **FAIL** (offers to draft one later) | PASS |
| Bad-faith penalty and justice court as conditional next steps | PASS | PASS |
| Factual errors | none material | none |
| "A stressed renter on a phone could act on this today" (1–5) | 3 | 4 |

Grader's summary:
- B adds a ready letter, a prioritized "today" list, a checklist, a safety date and plain-language definitions, and states bad faith as uncertain.
- A adds more legal detail: statute citations, the exact § 92.108 penalty, the $20,000 justice court limit, a demand-letter step, named legal-aid resources and a point about the friend's case.
- On accuracy they are equal; A is more informative, B is easier to act on.

### What we take from this

- **Plain Claude already knew the Texas rule.** On this case the skill did not fix a factual error. Its value was turning a correct explanation into something a stressed person can do today: the letter, the order of steps, a safety date, and questions for the missing facts.
- **Possible skill improvements** (not yet made, to be tested first): name § 92.108 and the bad-faith penalty for the tenant; say explicitly to keep proof of returning the keys.
- **Limits:** the UT-1 criteria were written for this skill ("a letter in the same answer" is what the skill is built to do), and the grader is the same model family. This is one case and one run per side. It doesn't show that skills never correct facts; it shows what this skill added here.
