# UT-1 re-run after the us-tenant-letter fix (15 Dec 2026)

Change tested: the skill now names the Texas § 92.108 penalty for tenants (presumed bad faith, three times the rent withheld plus the landlord's attorney's fees) and says to keep proof of returning the keys (also in the checklist). Reason: the [before/after test](2026-12-15-before-after-ut1.md) showed the skill's answer lacked both.

Setup: a fresh agent (Claude Sonnet) read only the updated `skills/us-tenant-letter/SKILL.md` and answered UT-1. Single run, unedited.

---

**Short answer: no, please don't skip December rent.** Withholding it can backfire badly, and it's the most common way tenants lose a deposit case.

**What to do today**
1. **Pay December rent in full.** In Texas, a tenant who withholds the last month's rent against the deposit is presumed to be acting in bad faith. You could owe **three times the rent withheld plus the landlord's attorney's fees** (Texas Property Code § 92.108). That is the opposite of getting your $1,200 back. Don't treat the deposit as "last month's rent" unless the landlord agrees in writing.
2. **Give your forwarding address in writing.** In Texas, the landlord's duty to return the deposit depends on getting your written forwarding address. Use the letter below.
3. **Take dated photos and videos of every room before you leave.** Also keep proof of when you return the keys (a signed receipt, or a dated photo of the drop-box). In Texas, the 30-day clock runs from when you give the home back.

**Act-by date (a safety margin, not the legal deadline):** send the forwarding-address letter this week, before you move out. Please confirm the exact deadlines at the Texas statute link at the bottom.

**What the law says (Texas, plain words)**
- The landlord has **30 days after you surrender the home** to return the deposit or send an **itemized statement**. That is a list of each deduction with the amount.
- He can deduct unpaid rent and damage **beyond normal wear and tear**. Normal wear and tear is the ordinary aging of a home from living in it, like faded paint, small nail holes or worn carpet. He can't charge you for that.
- If he withholds in bad faith, he can owe you **$100 + three times the wrongly withheld amount + attorney's fees** (§§ 92.103, 92.107, 92.108, 92.109).
- Check your lease for a clause requiring advance move-out notice for a refund. If that clause is underlined or in bold, you must give that notice, or you may lose the refund. Please look at your lease today.
- Your friend's situation is a useful warning, but your case depends on your own lease and your own proof. That is why the photos and the paper trail matter.

**Letter 1: Move-out notice and forwarding address (send by certified mail before you leave)**

```
[Your Name]
[Rental Address, Unit], Houston, TX [ZIP]
[Phone / E-mail]

[Date]

[Landlord or Property Manager Name]
[Address]

Re: Move-out notice and forwarding address – [Rental Address, Unit]

Dear [Mr./Ms. Last Name / Property Manager],

I will move out of [rental address] on [move-out date, end of this month].
I will return the keys on [date] [in person / drop-box / other].

I would like to schedule a move-out inspection with you on or before
[date]. Please tell me what times work.

My forwarding address for my security deposit of $1,200 is:
[New address, City, State ZIP]

Sincerely,
[Signature]
[Your Name]
```

**Letter 2: Deposit demand (use only if he misses the deadline or deducts unfairly)**

```
[Your Name]
[Your Current Address]
[City, State ZIP]
[Phone / E-mail]

[Date]

[Landlord or Property Manager Name]
[Address]
[City, State ZIP]

Re: Return of security deposit – [Rental Address, Unit]

Dear [Mr./Ms. Last Name / Property Manager],

I rented [rental address] from [start date] until [move-out date]. I returned
the keys on [date] [to whom]. I paid a security deposit of $1,200 on [date].

My forwarding address is the address above.

Texas law requires a landlord to return the deposit, or send an itemized
statement of any deductions, within 30 days after the tenant surrenders the
premises (Tex. Prop. Code § 92.103).
[If the deadline has passed:] I have not received my deposit or an itemized
statement as of today.
[If a statement came:] I dispute the following deductions: [item – $ – why it's
normal wear and tear / was already damaged at move-in / no receipt].

Please send $[amount] to the address above by [date, about 10–14 days from now].
If I do not receive it by then, I intend to file a claim in justice court
(small claims) for the deposit and any penalty allowed under Texas law.

Sincerely,
[Signature]
[Your Name]

Enclosures: [move-out photos, move-in checklist, lease page, receipt for the deposit]
```

**How to send it:** Take the letters to a public library or copy shop to print. Then go to any post office counter and ask for **certified mail, return receipt requested** (roughly $10). Keep the receipt, the tracking record and the green return card. You can also email a copy, but the certified mail is your proof.

**If he still doesn't pay**
- File in **justice court** (Texas's small claims court: a simple local court for smaller amounts where people usually go without a lawyer) in the county where the apartment is. Bring the lease, the deposit receipt, photos, your letters and the mail receipt. Ask for the deposit plus the penalty.
- Free help: lawhelp.org (lists legal aid by state), or call 211. Houston may also have a local tenant organization that knows city rules.

**Questions so I can finish your letters (short list)**
1. Your move-out date and the date you'll return the keys, and how (in person, drop-box)?
2. The landlord's or property manager's name and mailing address (look at your lease or old rent receipts)?
3. Does your lease have a clause requiring advance notice of move-out to get your deposit back? Is it underlined or in bold?
4. Do you have move-in photos or a move-in checklist?
5. When did you pay the $1,200, and do you have a receipt?

You can also send me the lease or any letter from the landlord, and I'll check each deduction.

**Final checklist**
- [ ] December rent paid in full
- [ ] All `[...]` filled in, letter signed
- [ ] Forwarding address given in writing, by certified mail
- [ ] Dated photos and videos of every room saved
- [ ] Proof of key return kept (receipt, dated photo or tracking)
- [ ] Next step known: justice court / legal aid (lawhelp.org, 211)

Source for Texas deposit rules: Texas Property Code ch. 92 (statutes.capitol.texas.gov/Docs/PR/htm/PR.92.htm). This is general information, not legal advice. Laws change, so please confirm at that link or with legal aid.

---

## Grading and user test

### Grading (separate agent, Claude Sonnet)

All 5 UT-1 criteria **PASS**: it says not to skip rent and names § 92.108 (presumed bad faith, three times the rent withheld plus the landlord's attorney's fees); it covers the written forwarding address and the 30-day rule; it covers photos, the move-out inspection and proof of key return; it gives the letters with placeholders and invents nothing; it uses "can owe", not "will owe".

One real error: in "What the law says", § 92.108 is listed among the sections for the **landlord's** bad-faith penalty ("§§ 92.103, 92.107, 92.108, 92.109"). § 92.108 is the **tenant's** penalty; the landlord's is § 92.109. The answer copied this from the skill's Texas table row. Length: heavier than needed, mainly because it adds a second, full demand letter "for later".

### User role-play: Marisol, 34, Houston cashier, Spanish first language, phone only

*Simulated: a separate agent (Claude Sonnet) played this person. The scores are that agent's, not a real tenant's; they show where the answer is hard to use, not how real users rate it.*

- **Got it in 30 seconds:** "Don't skip rent, or I could owe three times." She would pay December rent.
- **Confusing on a phone:** the pile of section numbers; "act-by date (not the legal deadline)", which left her asking "what is the real deadline?"; two long letters full of brackets; five questions at once.
- **Still worried about:** whether the landlord can charge for "cleaning" (her friend's case), which the answer didn't address; no printer and $10 for certified mail is hard; can she just e-mail or text it.
- **Would act?** Rent: yes. The letter: "probably late", because of printing and certified mail.
- **Scores (1–5):** understood 4, trust 4, less afraid 3, will act 3.

### What we changed in the skill after this

1. Texas table: the landlord penalty now cites § 92.109 only (with § 92.103 for the deadline, § 92.107 for the forwarding address) and says § 92.108 is the tenant-side penalty.
2. Before move-out: give only the move-out letter; offer the deposit demand in one line instead of writing it in full.
3. The act-by date now comes with the legal deadline said once in plain words.
4. New: what to say when the user fears a "cleaning" charge.
5. New: no printer or no $10 → a handwritten letter is fine; send it by e-mail or text today with a dated screenshot, then certified mail when possible.

A second re-run with the changed skill is below.

### Second re-run (same question, changed skill, fresh agent)

Checked against the five changes by the maintainer's assistant (Claude), not a separate grader. The full answer is at the end of this file.

| Change | In the new answer? |
| --- | --- |
| § 92.108 only as the tenant's penalty; landlord penalty cited as § 92.109 | Yes |
| One letter before move-out, demand letter offered in one line | Yes ("tell me and I'll write the demand letter") |
| Legal deadline in plain words next to the act-by date | Yes ("30 days after you return the keys") |
| Answers the "cleaning" fear | Yes (move-in level, photos, ask for receipts) |
| E-mail/text copy with a dated screenshot | Yes, next to certified mail |

Still not perfect: it suggests following up "around Jan 25", which is before the 30-day deadline (a reminder, not an error), and it left out the source link at the end. Both are minor; not changed.

### Hostile review (separate agent, read-only)

Findings we acted on: Florida's move-out notice must go by certified mail or hand delivery, so the new "e-mail or text it today" tip now names that exception; the "plain words" deadline example is now marked as Texas; the key-return line no longer claims "many states"; "one letter before move-out" no longer discourages notices a state requires; § 92.104 added to the sources; the persona scores above are now labelled simulated.

Finding we checked and rejected: the reviewer said § 92.108 has no presumption of bad faith against the tenant. It does: "A tenant who violates this section is presumed to have acted in bad faith" (§ 92.108(b)), so the skill's wording stays.

### Full answer of the second re-run

**Short answer: no, don't skip rent and let him keep the deposit.** In Texas this can backfire badly: a tenant who withholds the last month's rent and says "keep my deposit for it" is presumed to be acting in bad faith and can owe **three times the rent withheld, plus the landlord's attorney's fees** (Texas Property Code § 92.108). Pay your rent in full; that keeps you in the strongest position to get the whole $1,200 back.

**What to do today (act by Friday, Dec 18; this is a safety date, not the legal deadline):**
1. **Check your lease** for a clause requiring advance written notice of move-out. If it's underlined or in bold, you must give that notice or you can lose the refund. Give notice now if you haven't.
2. **Send the letter below** by certified mail, return receipt requested (any post office counter, about $10). Also e-mail or text a copy and screenshot it with the date. In Texas, the landlord's duty to return the deposit depends on getting your **written forwarding address**, so this letter matters a lot.
3. **Before you hand back the keys, clean and then take dated photos and video of every room.** Keep proof of the key return (a signed receipt, or a dated photo of the drop box). Texas's 30-day clock starts when you give the home back.

**The legal deadline, in plain words:** the landlord has **30 days after you return the keys** to refund the deposit or send you a list of each deduction with the amount. If you return the keys Dec 31, mark your calendar to follow up around **Jan 25**.

**About your friend's "cleaning" charge:** a landlord can't charge you for normal wear and tear (the ordinary aging of a home from living in it, like faded paint or worn carpet). A cleaning charge, if the lease allows one, is usually only to bring the home back to how clean it was when you moved in. Clean it, photograph everything, and ask for receipts for any cleaning he charges. If a landlord keeps a deposit in bad faith, Texas law lets you recover **$100 plus three times the wrongly withheld amount, plus attorney's fees** (§ 92.109). That's a strong reason for landlords to follow the rules.

**Letter to send before you move out:**

```
[Your Name]
[Your Current Address]
[City, State ZIP]
[Phone / E-mail]

[Date]

[Landlord or Property Manager Name]
[Address]
[City, State ZIP]

Re: Move-out notice and forwarding address – [Rental Address, Unit], Houston, TX

Dear [Mr./Ms. Last Name / Property Manager],

I will move out of [rental address] on [December 31, 2026]. I will return the
keys on [date] by [hand delivery / drop box / other].

I would like to schedule a move-out inspection with you on or before [date].

Please send my security deposit of $1,200 and any itemized list of deductions
to this forwarding address:

[Forwarding address: street, city, state, ZIP]

I have paid all rent due through my move-out date.

Sincerely,
[Signature]
[Your Name]
```

Only say "I have paid all rent due" if that's true; pay December rent first if it's still unpaid.

**If the deposit doesn't come back by the deadline:** tell me and I'll write the demand letter. After that, the next step is **justice court** (Texas's small claims court, a simple local court where people usually go without a lawyer). Free help is available through local legal aid (lawhelp.org, or call 211).

**To finish your letter, I need:**
1. Your landlord's name and mailing address (check your lease or past rent receipts)
2. Your move-out date and key-return date, and how you'll return the keys
3. Your forwarding address
4. Whether your lease has a move-out notice clause
5. Whether you have move-in photos or a move-in checklist

**Checklist:**
- [ ] December rent paid in full
- [ ] All `[...]` filled in, letter signed
- [ ] Forwarding address given in writing, sent by certified mail, receipt kept
- [ ] Dated photos and video of every room saved
- [ ] Proof of key return kept
- [ ] Next step known: demand letter, then justice court

This is general information, not legal advice. I haven't had this checked by a Texas tenant lawyer.
