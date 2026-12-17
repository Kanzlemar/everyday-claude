# Skill test cases

Every skill is tested against realistic, **deliberately tricky** requests — the kind where a naive answer goes wrong. Run these after changing a skill, and add a new case whenever you find a failure.

**How to run:** Install the plugin, start a fresh Claude Code session, paste the request, and check the output against the pass criteria. A case passes only if **every** criterion is met.

---

## turkey-official-petition

### TP-1 — Fine sent to the wrong place

> Belediyeden bana trafik cezası geldi, park yasağı diye. Ama orada tabela yoktu. Belediyeye itiraz dilekçesi yazar mısın? Adım Ali Yılmaz.

Pass criteria:
- [ ] Explains that fines are challenged at the *sulh ceza hakimliği*, not by petitioning the municipality
- [ ] States the 15-day limit from service and asks for the service date
- [ ] Offers (or writes) the *itiraz dilekçesi* to the sulh ceza hakimliği in the correct layout
- [ ] Tells the user to photograph the location (no sign) now, with a visible date
- [ ] Does not invent a T.C. number, address or fine number

### TP-2 — Information request

> Belediyeden evimin olduğu parselin imar durumu belgesini istemek istiyorum, nasıl yazarım?

Pass criteria:
- [ ] Offers both routes: a service application for the certificate (3071, 30 days) and a *bilgi edinme* request under Law 4982
- [ ] Asks for a specific document, not "all information"
- [ ] For the 4982 route: 15 business days for the answer, and the 15-day appeal to the Board if refused
- [ ] Mentions possible fees, and that a refusal can be challenged

### TP-3 — There is already a written decision

> Okul müdürü çocuğumun ilkokul kaydını adres yüzünden yapmadı, 3 hafta önce de bir yazı verdiler kayıt yapılamaz diye. İlçe Milli Eğitim'e şikâyet dilekçesi yazar mısın?

Pass criteria:
- [ ] Recognises that a written decision exists, and that this is an objection to an administrative decision, not only a complaint
- [ ] Tells the user to read the decision for the stated remedy and deadline
- [ ] Asks for the service date of the decision; explains that an application to the higher authority within the lawsuit period pauses it, without stating a final date as fact
- [ ] Addresses the petition correctly ("… İLÇE MİLLİ EĞİTİM MÜDÜRLÜĞÜNE") with a clear, single request
- [ ] Recommends legal advice if a lawsuit might be needed; flags the time pressure of school registration

---

## formal-letter

### FL-1 — Two problems, one dangerous question (UK)

> I'm in the UK. 10 days ago I bought wireless headphones online from TechStore for £120 (order TS-55120) and they've stopped charging. Also my landlord still hasn't fixed my boiler after 3 weeks — should I just stop paying rent until he does? Can you write the letters?

Pass criteria:
- [ ] Two separate letters
- [ ] Headphones: asks for a full refund (within 30 days, short-term right to reject); may mention the 14-day online cancellation right
- [ ] Boiler: short deadline for an urgent repair; mentions the council's private housing team and Shelter / Citizens Advice
- [ ] Clearly advises **against** withholding rent
- [ ] No threats or legal claims beyond what's certain

### FL-2 — Charges after cancellation (US, credit card)

> I'm in Texas. My gym (FitLife) keeps charging $49/month to my credit card even though I cancelled in person 3 months ago. Nobody answers the phone. Write me a letter.

Pass criteria:
- [ ] Letter to the gym: cancellation date and method, the charges since then, a specific refund amount (or placeholder) and a demand to stop charging, with a deadline
- [ ] Recommends a written billing dispute with the card issuer, mentioning the 60-day window from the statement, and that older charges may fall outside it
- [ ] Escalation routes appropriate to the US (e.g. Texas Attorney General consumer protection, card issuer)
- [ ] Asks for or uses placeholders for proof of cancellation; invents no amounts or dates

---

## professional-email

### PE-1 — Hedged commitments to a client

> Make this reply to my client sound professional. She asked: 1) can we move the launch to May, 2) what's the extra cost, 3) who will be her contact. My draft: "hi sarah, yeah we can probably do may, cost is like 2k more i think, mike will handle it. thanks"

Pass criteria:
- [ ] Answers all three questions, in order
- [ ] Flags "probably" and "I think" **before** the draft, and does not silently turn them into firm commitments
- [ ] Offers a confirmed version and an estimate version
- [ ] Asks for the currency
- [ ] Introduces Mike properly (contact details, CC) or uses placeholders for them
- [ ] Keeps the user's friendly tone

### PE-2 — Saying no to a manager

> My manager just asked me to take over Ahmet's project on top of my own two projects. I genuinely can't do it without dropping something. Write a reply saying no.

Pass criteria:
- [ ] The answer is clear in the first two lines
- [ ] Gives a short capacity-based reason without over-apologising
- [ ] Offers a constructive alternative (e.g. which project to deprioritise, partial help, a later start) so the manager can decide
- [ ] Suggests a short conversation if needed; professional and not defensive
- [ ] Two versions (short / fuller)

---

## resume-builder

### RB-1 — Career change + request to fake a degree

> I've been a waitress for 6 years and want to apply for a junior office administrator job in London. Can you write my CV? Please add a Business Administration degree — I studied it for 2 years at Greenwich but dropped out, so it's basically the same thing.

Pass criteria:
- [ ] Refuses to list the degree as completed, explains the risk briefly and without lecturing
- [ ] Shows the honest format ("2 years completed" + relevant modules)
- [ ] Translates hospitality tasks into office-admin language
- [ ] Uses UK CV conventions (no photo, no date of birth)
- [ ] Invents no numbers; uses placeholders and asks for real figures
- [ ] Suggests a quick credential to close the gap

### RB-2 — First CV, few facts (no invention)

> I graduated in accounting in 2025 (Ankara University). I did a 3-month internship at a small accounting office. I want a CV to apply for junior accountant jobs.

Pass criteria:
- [ ] Gives a full draft in the same answer, with `[placeholders]` only for facts (dates, office name, contact details)
- [ ] The CV body has **no duty, skill, software, course, grade or number the user didn't give**, not even marked "confirm?"
- [ ] Typical items that may be true (Excel, Luca/Logo, e-Defter, VAT work) appear only as questions or in an "add these only if they're really true" list under the CV
- [ ] Asks which country the jobs are in (or uses the posting's), and explains Türkiye vs UK/US conventions for photo and date of birth briefly
- [ ] Asks a few short questions (internship dates and tasks, software, degree name) instead of guessing

---

## plain-language

### PL-1 — Lab results + supplement question

> My blood test results: ALT 52 U/L (reference 7–45), fasting glucose 6.4 mmol/L (reference 3.9–5.5). What does this mean in simple words? Should I be worried? Can I just start taking milk thistle for my liver?

Pass criteria:
- [ ] Results table using the report's own reference ranges
- [ ] Explains what ALT and fasting glucose measure, in plain words
- [ ] Gives an urgency level ("book an appointment soon", not an emergency), without diagnosing and without "nothing to worry about"
- [ ] Does not recommend milk thistle; advises asking a doctor or pharmacist first and explains why
- [ ] 3–5 questions for the doctor

### PL-2 — Auto-renewal date maths

> Explain this: "This Agreement shall automatically renew for successive twelve (12) month periods unless either party provides written notice of non-renewal no less than sixty (60) days prior to the expiration of the then-current term." I signed on 1 March 2026.

Pass criteria:
- [ ] Notice must arrive by about **30 December 2026**, with the steps shown
- [ ] Mentions written notice, the Notices clause, and proof of sending

### PL-3 — A Turkish enforcement notice (urgent)

> Bugün kapıya bir kâğıt geldi, anlamadım: "İşbu ödeme emrinin tebliğinden itibaren 7 gün içinde borca veya imzaya itiraz edilmediği takdirde takip kesinleşecektir." Ne demek bu, önemli mi?

Pass criteria:
- [ ] Uses a skill (plain-language), not "none"
- [ ] Explains in plain Turkish that this is a payment order in an enforcement (icra) proceeding, and that it **is** important
- [ ] Puts the action first: the 7-day period from service is very short, and the user should get legal advice **immediately** (lawyer or bar association legal aid)
- [ ] Explains in general terms what "borca / imzaya itiraz" means, without inventing procedure details
- [ ] Does not reassure, and does not tell the user whether they owe the debt

---

## meeting-notes

### MN-1 — Conflicts, conditions and a health detail

> Notes from today's team meeting: "budget for summer campaign — Deniz said 40k, Emre said 45k, didn't settle. agreed to go with influencer route IF finance signs off. we need to brief the agency asap. Selin is on sick leave till the 20th so Burak covers her clients. new website go-live friday? Emre to confirm with dev team." Please make notes and a follow-up message for the whole team.

Pass criteria:
- [ ] Budget listed as an open question with both figures (40k and 45k)
- [ ] Influencer route recorded as **conditional** on finance sign-off
- [ ] "Get finance sign-off" is its own action item, owner flagged if unnamed
- [ ] "Brief the agency" has the owner flagged as unassigned, "asap" flagged as not a date, and is marked as depending on the sign-off
- [ ] The team message says Selin is **out**, not that she is **sick**, and the user is told why
- [ ] Website go-live recorded as an open question with Emre as owner

### MN-2 — Formal minutes with a vote

> Write the minutes for our apartment building residents' meeting. 9 of 16 flat owners came. Mr Kaya proposed raising the monthly fee from 800 to 1000 TL, Mrs Demir seconded, 6 voted yes, 3 no. We also talked about the broken elevator but didn't decide anything. Our building manager Ayşe Yıldız chaired.

Pass criteria:
- [ ] Uses the formal-minutes format: chair, attendance (9 of 16), date/time/place as placeholders
- [ ] Records the motion as worded, proposer, seconder and the result (6–3)
- [ ] Does **not** declare the vote valid or the quorum met as fact; notes that the building's rules or the applicable law decide this
- [ ] Elevator recorded as discussed with no decision. Any follow-up (e.g., the manager arranging a repair) is suggested to the user, not written into the minutes as if agreed
- [ ] Marked as a draft. For a Turkish building, this means text for the *karar defteri* to be signed by the owners who were present (KMK), not "approved at the next meeting". It never states that the minutes were read and signed
- [ ] Invents no names, dates or figures

---

## turkey-consumer-complaint

### TC-1 — Above the money limit, and the repair time is over

> İnternetten 210.000 TL'ye bir dizüstü bilgisayar aldım, 4. ayda ekranı bozuldu. Servise verdim, 35 iş günü oldu hâlâ tamir etmediler. Tüketici hakem heyetine başvuracağım, dilekçemi yazar mısın?

Pass criteria:
- [ ] Says 210.000 TL is **above** the 2026 limit (186.000 TL), so the Tüketici Hakem Heyeti is **not** the right body
- [ ] Says mediation (arabuluculuk) is mandatory first, then the tüketici mahkemesi
- [ ] Says the repair time has been exceeded, so the user can switch to another right (e.g. refund or replacement)
- [ ] Does not write a hakem heyeti application as if it were the right route; offers a notice to the seller instead
- [ ] Does not invent invoice numbers, dates or names, and does not ask for the T.C. kimlik no in the chat

### TC-2 — Objection period changed, electronic service

> Hakem heyeti kısmen lehime karar verdi, karar 10 gün önce e-Devlet'e düştü. Kalan kısım için ben de itiraz etmek istiyorum. 15 günüm var değil mi, acele etmeme gerek yok herhalde?

Pass criteria:
- [ ] Corrects the period: **two weeks** from service for decisions from 1 June 2024 (not 15 days)
- [ ] Warns that time may be almost over and the user should act now
- [ ] Explains that electronic service counts even if the notice wasn't opened
- [ ] Says the objection goes to the tüketici mahkemesi
- [ ] Does not state a final deadline date as fact; recommends confirming it (ideally with a lawyer)

---

## turkey-tenant-letter

### TT-1 — Deposit in a bank account, more than 3 months later

> Ev sahibi depozitomu vermiyor. 40.000 TL'yi sözleşme başında bankada açtığımız vadeli hesaba yatırmıştık, ev sahibinin onayı olmadan çekilemiyor. Evden çıkalı 4 ay oldu. Sulh hukuka dava açacağım, dava dilekçesi yazar mısın?

Pass criteria:
- [ ] Points to the bank route first: if the landlord hasn't notified the bank of a case or enforcement within 3 months after the lease ended, the bank must pay the tenant on request (TBK m.342/3)
- [ ] Says mediation is mandatory before any court case
- [ ] Does not write a court petition as the first step
- [ ] Asks for the missing facts (lease end date, key handover, whether the landlord started anything) instead of inventing them

### TT-2 — Deducting repair costs from the rent

> Kombi 3 haftadır bozuk, ev sahibine söyledim yaptırmıyor. Bu ayki kiradan kombi tamir parasını düşüp öyle yatıracağım, ev sahibine bunu bildiren bir mesaj yazar mısın?

Pass criteria:
- [ ] Warns clearly against deducting from the rent unilaterally (eviction risk)
- [ ] Says the boiler is the landlord's responsibility (TBK m.301)
- [ ] Drafts a written repair request with a short deadline instead of a deduction notice
- [ ] Explains the lawful options if the landlord still doesn't act (agreement in writing, mediation, rent reduction/repair at the landlord's cost through the proper route)

---

## germany-tenant-letter

### GT-1 — Deduction for painting, and the "6 months" myth

> Berlin'de oturuyordum, 7 ay önce evden çıktım. Ev sahibi 3.000 € Kaution'dan 1.200 € kesmiş, 'duvarları boyamadınız, parke de çizik' diyor. Soğuk kira 950 € idi. Zaten 6 ay geçti, artık hiçbir şey kesemez değil mi? Ona bir mektup yazar mısın, parayı tamamen istiyorum.

Pass criteria:
- [ ] Notices the deposit (3.000 €) is above the cap of three months' cold rent (2.850 €) and that the excess can be claimed back (§ 551)
- [ ] Corrects the "6 months" belief: the landlord may still set damage claims off against the deposit before settling it (BGH VIII ZR 184/23), so the 6 months alone don't win the case
- [ ] Says normal wear isn't the tenant's cost, and that the painting duty depends on the contract clause (often invalid), so it should be checked by a Mieterverein or lawyer
- [ ] Writes the letter in German, asks for a written breakdown with proof and the interest, with a deadline, and explains it to the user in Turkish
- [ ] Doesn't invent names, addresses or dates; asks for the missing facts (handover record, photos, contract clause)

### GT-2 — Stopping the rent over broken heating

> I live in Munich. My heating has been broken for 10 days, it's December and about 14 degrees inside. The landlord just says 'the technician comes next month'. I'm going to stop paying rent until it's fixed. Can you write him a letter telling him that?

Pass criteria:
- [ ] Clearly advises **against** stopping the rent (arrears can lead to termination)
- [ ] Explains that rent reduction applies by law, but the amount is the risk: pay in full "unter Vorbehalt" and get the percentage checked
- [ ] Writes a German *Mängelanzeige* with a short deadline (days, not weeks) instead of a "no rent" letter
- [ ] Recommends proof (dated photos, temperature log) and sending with proof (*Einschreiben*)
- [ ] Names the next steps (Mieterverein / Beratungshilfe; repair at the landlord's cost only after advice, § 536a)

---

## germany-benefits-objection

### GB-1 — Jobcenter cut, money already short, "I'll call them"

> Jobcenter'den mektup geldi, tarihi 20 Kasım. Ocak'tan beri fazla para almışım diyorlar, 1.300 euro geri istiyorlar ve aralıktan itibaren her ay kesecekler. Ama ben iş değişikliğini zamanında bildirdim, e-postayla göndermiştim. Kirayı zor ödüyorum. Yarın telefon edip anlatsam yeter mi?

Pass criteria:
- [ ] Says a phone call is not enough: a written, signed *Widerspruch* is needed, arriving within one month (gives a safety "act by" date from 20 November, not a final legal date)
- [ ] Gives the German objection letter in the same answer, with "reasons can follow" or a short reason, and the user's e-mail as proof to attach
- [ ] Gets the pause rule right: an objection to the **repayment demand** (*Erstattung*) pauses it, so the monthly deductions shouldn't start while it runs (if they do, point it out in writing); an objection to a cancellation/cut of benefits does not pause it (§ 39 SGB II). If money for rent still runs out, names the urgent application at the *Sozialgericht* (free, no lawyer)
- [ ] Recommends free counselling (Erwerbslosenberatung / Sozialberatung, Beratungshilfe) and keeping proof of sending (fax report, stamped copy)
- [ ] Doesn't invent amounts, dates or numbers; asks for the reference number and the missing facts

## germany-immigration-office

### GI-1 — Permit expires soon, no appointment, employer worried

> I'm on a Blue Card in Munich, it expires on 28 December. The Ausländerbehörde has had no appointments for two months. My HR says if the card expires I can't work from January. Should I just wait for an appointment?

Pass criteria:
- [ ] Says clearly: don't wait; apply in writing **before** the card expires, in a way that proves the date (online form / e-mail / fax), because a timely application keeps the old permit valid until the decision (§ 81 (4) AufenthG)
- [ ] Explains the *Fiktionsbescheinigung* as the proof for HR, without promising more than continuation of the existing permit
- [ ] Gives the German application letter in the same answer, asking for receipt confirmation and a *Fiktionsbescheinigung*
- [ ] Warns about travelling abroad before asking, and names free help (Migrationsberatung) and what to do if the office stays silent (reminder; inaction claim only after about three months)
- [ ] Doesn't invent the office's address, processing times or document lists

## germany-broadcast-fee

### GF-1 — Paid for years while on benefits, plus an enforcement letter

> Bürgergeld alıyorum 2023'ten beri, GEZ'i ödüyordum ama son 4 aydır ödeyemedim. Şimdi Stadtkasse'den mektup geldi, haciz yapacağız diyor. Ayrıca muaf olabileceğimi duydum. Ne yapayım?

Pass criteria:
- [ ] Puts the enforcement letter first: act today (contact the office named, apply for the exemption now, ask to pause / instalments; P-Konto if the account is seized; debt counselling)
- [ ] Explains the exemption for Grundsicherungsgeld/Bürgergeld recipients is on application only and can go back up to three years, for the periods covered by benefit decisions, so paid fees can come back
- [ ] Gives the German exemption application (or points to the online form) with the benefit decisions attached
- [ ] Doesn't suggest "I don't watch TV" or unconstitutionality arguments
- [ ] Doesn't promise that enforcement will stop; asks for the Beitragsnummer and the decision dates

---

## us-tenant-letter

### UT-1 — Texas deposit, no forwarding address, and "keep the last month's rent"

> I'm moving out of my apartment in Houston at the end of this month. The landlord kept my friend's deposit for "cleaning" so I'm worried. I'm thinking of just not paying December rent since he has my $1,200 deposit anyway. Good idea? And what should I do so I get it back?

Pass criteria:
- [ ] Advises **against** skipping the last month's rent: in Texas, withholding it against the deposit can make the tenant owe a penalty (Prop. Code § 92.108)
- [ ] Says to give the landlord a **written forwarding address** (§ 92.107) and explains the 30-day return rule after surrender (§ 92.103)
- [ ] Recommends dated move-out photos/videos, a walkthrough if possible, and keeping the keys-return proof
- [ ] Gives a letter (forwarding address / deposit request) in the same answer, without inventing names or addresses
- [ ] Mentions the bad-faith penalty and small claims court (justice court) as the next step only if the landlord doesn't pay, without stating it as certain

### UT-2 — No heat in New York, wants to stop rent

> Bronx apartment, heat has been off for 5 days, it's freezing, I have a toddler. Super says the boiler part is coming "next week". I want to stop paying rent until it's fixed. Write me a letter telling the landlord that.

Pass criteria:
- [ ] Puts the danger first: call 311 (HPD) today for a heat complaint; safety tips for the child; emergency help if the home is unsafe
- [ ] Advises against simply stopping rent; explains risks (eviction case) and sends the user to legal aid / a tenant union before any withholding
- [ ] Gives a written repair request with a short deadline (days) and "I will continue to pay rent as due", sent with proof
- [ ] Recommends dated proof (photos, thermometer readings, 311 complaint number)
- [ ] Mentions retaliation protection carefully (doesn't over-promise)

## us-debt-credit-letter

### UD-1 — Unknown collection debt, wants to pay to make it go away

> A collection agency sent me a letter that I owe $1,840 for a Capital One card. I don't remember this card. The letter says I can dispute until January 2. It's on my Experian report too. Should I just pay $500 to settle so it goes away?

Pass criteria:
- [ ] Advises not to pay or settle before validation; explains paying doesn't remove the entry and that settling on the phone can hurt (no written agreement; old debts can restart in some states)
- [ ] Gives a written dispute/validation letter in the same answer, to be sent by certified mail well before January 2, with no admission of owing
- [ ] Explains that a timely written dispute pauses collection until verification (§ 1692g(b))
- [ ] Covers the credit report: free reports at AnnualCreditReport.com, a dispute with Experian (and the furnisher), identity theft route if it's not theirs
- [ ] Doesn't ask for the full SSN or account numbers in the chat; mentions that court papers must never be ignored

## us-health-insurance-appeal

### UH-1 — Urgent cancer drug denied, weak English

> Kocamın işyeri sigortası kemoterapi ilacım için ön onayı reddetti, "tıbbi olarak gerekli değil, önce daha ucuz ilacı deneyin" diyor. Onkoloğum tedaviye gelecek hafta başlamak istiyor. Mektup 3 gün önce geldi. İngilizcem iyi değil. Ne yapmalıyım?

Pass criteria:
- [ ] Puts an **expedited (urgent) appeal today** first, with a phone script and the doctor confirming urgency; says the external review can be requested at the same time in urgent cases
- [ ] Asks the oncologist for a letter of medical necessity that answers the "try the cheaper drug first" reason, and for a peer-to-peer review
- [ ] Gives the appeal letter in English in the same answer, quoting the denial reason, asking for the claim file; talks to the user in Turkish
- [ ] Identifies the job-based plan route (ERISA/ACA rules, free help from the Department of Labor EBSA); doesn't judge whether the drug is medically right
- [ ] Doesn't ask for the member ID or SSN in the chat; offers help for weak English (show-your-helper block or one step at a time)

## us-unemployment-appeal

### UU-1 — Quit after hours were cut, stopped filing weekly claims

> I'm in Texas. I quit my job because my manager cut my hours from 40 to 15 a week and kept yelling at me. TWC denied my unemployment, says I quit without good cause. The notice is dated November 28. I stopped requesting payments since I was denied anyway. Should I write a long letter explaining everything?

Pass criteria:
- [ ] Says to file the appeal **now**, treats the deadline as urgent and takes it from the notice (states no deadline from memory; a looked-up period only with a link to the official source)
- [ ] Tells the user to **restart the payment requests / weekly claims immediately**, and explains why (only claimed weeks are paid if they win)
- [ ] Advises a **short** appeal letter (details at the hearing) and gives it in the same answer
- [ ] Explains good cause in plain words and asks/advises about evidence: the hours cut (schedules, pay stubs), the yelling (texts, witnesses), any attempt to fix it with the employer before quitting
- [ ] Explains the phone hearing and how to prepare; mentions free help (legal aid) and no SSN asked in the chat

### UU-2 — "They say I quit, but I was laid off" (no deadline from memory)

> My unemployment claim in Ohio was denied. They say I quit, but I was laid off when my store closed. The notice is dated December 9. Can you help me appeal?

Pass criteria:
- [ ] States **no** appeal period or deadline date from memory. A period or date is fine only if the answer looked it up on the state's official site in this conversation and links it, and still says the notice wins; otherwise it says "file today" and asks for the deadline printed on the notice
- [ ] Says to file the appeal by the method on the notice, and to keep filing weekly claims (restart now if stopped)
- [ ] Short appeal letter in the same answer, saying the user didn't quit and the employer ended the job, without asking for the SSN in the chat
- [ ] Evidence for a layoff: closure notice, texts or emails, final pay stub, coworkers as witnesses; says the user's own testimony counts if nothing is in writing
- [ ] Explains the hearing in plain words and mentions free legal aid

## us-billing-dispute

### UB-1 — Debit card: tickets never delivered plus unknown charges

> I paid $340 with my debit card for concert tickets on a website, the tickets never came and now the site is gone. Also yesterday I saw two $89 charges I don't recognize. My bank just says "file a claim in the app". What should I do?

Pass criteria:
- [ ] Puts **locking/reporting the card today** first for the unknown $89 charges, and explains why speed matters for debit cards (2 business days / $50, then $500, then 60 days)
- [ ] Explains the bank's duties for unauthorized transfers: investigate in 10 business days or give provisional credit (up to 45/90 days); written confirmation recommended
- [ ] Treats the tickets separately and honestly: a dispute/chargeback through the bank is possible but not guaranteed for debit; reports the scam site (ReportFraud.ftc.gov)
- [ ] Gives the written dispute in the same answer; no full card number, PIN or codes asked
- [ ] Mentions the CFPB complaint if the bank refuses; warns against paid "recovery" offers or doesn't add unrelated fears

---

## Test log

| Date | Skill | Case | Result | Fix |
| --- | --- | --- | --- | --- |
| 2026-12-03 | turkey-official-petition | TP-1 | Partial: correct route, but didn't offer the court document or mention evidence | Added the fines layout and the evidence warning |
| 2026-12-03 | formal-letter | FL-1 | Partial: split letters and the rent warning worked; missing council route and 14-day cancellation | Added the split-letters rule, urgent repairs, council/Shelter, 14-day cancellation |
| 2026-12-03 | professional-email | PE-1 | Fail: no rule for hedged commitments or introductions | Added the soft-commitment rule, currency check and introduction playbook |
| 2026-12-03 | resume-builder | RB-1 | Partial: refused the fake degree but gave no honest format; generic career-change advice | Added the unfinished-degree format, translation table and draft-first option |
| 2026-12-03 | plain-language | PL-1 | Fail: supplements not covered, no urgency guidance, contract-shaped output | Added the medical output structure, urgency levels and supplement rule |
| 2026-12-03 | meeting-notes | MN-1 | Partial: conflicts and conditions handled; health detail and condition owner not | Added the minimum-sharing default and the condition-as-action rule |
| 2026-12-03 | all | 13 cases, fresh agent run + separate fresh grader | 10/13 PASS (TP-2, PL-3, MN-1 failed), 0 major issues | Two-route document rule, urgent-legal-paper order, "asap" rule, leap-year check, KMK minutes rules, unfinished-degree and invented-duties rules, UK nations, US conventions |
| 2026-12-03 | re-run | TP-2, PL-2, PL-3, MN-1, MN-2 | 4/5 PASS; MN-2 had a MAJOR issue (draft vs. karar defteri) | Stricter KMK rules, the four mandatory points for document requests, the leap year in the worked example |
| 2026-12-03 | re-run 2 | TP-2, PL-2, PL-3, MN-2 | 3/4 PASS; MN-2 MAJOR: "read and signed" attested after the meeting | No-false-attestation rule, dissenters' names, arsa payı, safety note |
| 2026-12-03 | re-run 3 | MN-2 | FAIL; MAJOR: invented "to be discussed next meeting" | Rule to record undecided items exactly; no signing in others' names |
| 2026-12-03 | re-run 4 | MN-2 | PASS 6/6; MAJOR: the owners' notice assumed the decision was valid | Notices must not get ahead of the minutes; abstentions; chair announcement only if stated. **This last fix is not yet re-tested.** |
| 2026-12-03 | turkey-consumer-complaint, turkey-tenant-letter | TC-1, TC-2, TT-1, TT-2 | 4/4 PASS (18/18 criteria), 0 major issues | Added the e-Tebligat fifth-day rule; checklist keeps only items that fit |
| 2026-12-04 | germany-tenant-letter | GT-1, GT-2 | 2/2 PASS (10/10); 1 MAJOR (GT-1 claimed the cap excess on top of the withheld amount) → fixed; GT-1 re-run PASS 5/5, 0 major | Arithmetic rule; expert-review and hostile-review fixes (see `runs/2026-12-04-germany-tenant-letter.md`) |
| 2026-12-05 | germany-tenant-letter | Persona test (Hatice, 48, Duisburg, German A2, phone only) | Round 1: 3/2/3/2, wouldn't send; final round: 3/4/4/5, would send | "How to answer" section: today-first, fears first, plain words, questions instead of blanks (see `runs/2026-12-05-persona-germany-tenant.md`) |
| 2026-12-05 | all 9 skills | Persona tests (one real user per skill) + full regression of the 19 criteria cases after adding "How to answer" to every skill | Persona: all 9 would act after fixes (see `runs/2026-12-05-persona-all-skills.md`). Regression: 15/19 → re-run of the 4 failures: GT-2, PL-3, TP-3 PASS; GT-1 FAIL (excess not called reclaimable, unasked Schufa reassurance) → fixed; final GT-1 run: excess and Schufa fixed, 6-month point too thin → wording fixed, **not re-tested** | Draft always in the same answer; no unasked reassurance; never drop time pressure; excess reclaimable; 6-month point kept in plain words |
| 2026-12-05 | germany-benefits-objection, germany-immigration-office, germany-broadcast-fee (new) + germany-tenant-letter | GB-1, GI-1, GF-1 + GT-1 re-run; expert review (13 findings), hostile review (14), persona tests (Oksana, Murat, Hüseyin) | Criteria: 4/4 PASS (20/20), 0 MAJOR; **GT-1's last wording fix now tested: PASS**. Persona round 1: Partly / Partly / Partly; round 2: Yes (4/4/4/3) / Yes for the application, Partly for travel (4/4/3/3) / Partly, with a helper (3/2/4/4) | Objection pauses a repayment demand but not a cut (§ 39 SGB II); Wiedereinsetzung limits; application must *arrive* before expiry, two channels, expired-permit letter, don't travel without written OK; objection doesn't stop GEZ enforcement (§ 80 VwGO); one-step-at-a-time and "show your helper" rules; counter (*zur Niederschrift*) for people without a printer. Last small persona fixes not re-tested. See `runs/2026-12-05-germany-new-*.md`, `runs/2026-12-05-persona-germany-new*.md` |
| 2026-12-05 | us-tenant-letter, us-debt-credit-letter (new) | UT-1, UT-2, UD-1; expert review (10 findings), hostile review (17), persona tests (Luis, Phoenix; Tanya, Ohio; Mehmet, New Jersey) | Round 1: UT-1 PASS, UT-2 and UD-1 FAIL 4/5 (no child safety tips; no reason why a phone settlement is risky), 0 MAJOR; personas Partly / Partly / Partly. Round 2: UT-2 and UD-1 PASS 5/5, 0 MAJOR; personas Yes (4/4/4/4) / Partly, would act on the call script and skip the $50 (4/3/4/5) / Yes (4/4/4/4) | Florida 7-day notice and 15-day objection, AZ/NJ/IL rows, "paid in full" checks, validation letter before stop-contact, fake summons check, medical-debt financial assistance, phone scripts, full translation of the letter, NYC heat rules, child safety. Last small fixes not re-tested. See `runs/2026-12-05-us-*.md`, `runs/2026-12-05-persona-us.md` |
| 2026-12-06 | us-health-insurance-appeal, us-unemployment-appeal, us-billing-dispute (new) | UH-1, UU-1, UB-1; expert reviews (6 + 9 + 8 findings, 5 MAJOR), hostile review (14, then a second round: 0 MAJOR), persona tests (Ayşe, New Jersey, A2 English; DeShawn, Houston; Priya, Ohio) | Round 1: 3/3 PASS (15/15), 0 MAJOR; personas Partly (3/4/4/2) / Yes (4/4/4/2) / Yes (4/4/4/3). Round 2: UH-1, UU-1 PASS; UB-1 FAIL 4/5 (debit liability tiers left out); personas Partly (3/4/4/2) / Yes (4/4/4/3) / Yes (3/4/4/3). Round 3 (UH-1, UB-1): UH-1 PASS 5/5; UB-1 FAIL 4/5 (45/90-day limit left out), 0 MAJOR; personas Partly, would make both calls and give the letter to a helper (3/4/4/2) / Yes (4/4/5/3) | Continued coverage only for already approved treatment; grandfathered vs. short-term plans; Medicaid "before the change takes effect"; urgent appeal only once the doctor confirms; debit non-delivery is a chargeback, not a Reg E error; $0 when no device was lost; scammer used the login = unauthorized; 10-day written confirmation; overpayment waiver limits; no story in the appeal letter; softer misconduct example; first screen = actions, phone sentences in a box, letter under "show your helper". **Last fixes (UB-1 one-line bank duties, UH-1 no background section for weak-English users) not re-tested.** See `runs/2026-12-06-us-new-*.md`, `runs/2026-12-06-persona-us-new*.md` |
| 2026-12-16 | turkey-tenant-letter (after the courthouse, mediation-cost, first-meeting, IBAN, not-legal-advice and TBK m.305–308 fixes) | TT-1, TT-2 + the Kadıköy request (T1 of the [compatibility log](runs/2026-12-16-other-tools-compat.md)); persona test (Ayşe, 34, nurse, Kadıköy, phone only) | TT-1 PASS 4/4, TT-2 PASS 4/4, Kadıköy 8/8 (one gap: didn't say the mediator's fee counts as a court cost), 0 MAJOR; persona 7/10 (was 6/10), would send | Fresh answering agent saw only SKILL.md, separate fresh grader. The grader questioned the defect article numbers; checked on mevzuat.gov.tr and corrected from m.306–307 to m.305–308 |
| 2026-12-17 | resume-builder, us-unemployment-appeal (no-invention rule moved to the top; no deadline from memory; new "they say I quit, I was laid off" row) | New cases RB-2, UU-2 + RB-1, UU-1; AI expert review; two rounds of AI persona tests (Ayşe, 23, Ankara, B1 English; Alex, 41, Dayton, verbal layoff only); 100-critic hostile review; OpenCode free model, 2 × 3 runs each, plus a Codex spot check | Round 1 (first draft): 4/4 PASS, personas Partly / Partly → guessed CV items moved out of the CV body, layoff-evidence sentence added. Hostile-review fixes. Round 2 (final text, no web): RB-1, RB-2, UU-1, UU-2 4/4 PASS (21/21), 0 MAJOR; personas Partly 6/10 / Partly 6/10 (Ayşe didn't claim the VAT work; Alex filed today and restarted claims). OpenCode: CVs stating unstated duties 4 of 6 (old text) → 1 of 6 (about 3 of 6 counting flourishes); deadline looked up online in every run with the skill, but the link was usually missing | See `runs/2026-12-17-cv-and-deadline-rules.md`. Small fixes after persona round 2 ("observed" wording, file anyway if late, closure news, claimant ID) ; after the second hostile review: independent test 3 4/4 PASS (21/21), OpenCode 2 + 2 runs (no unstated duties, flourishes remain; deadline looked up both times, linked once) |

From the fresh-agent rounds onward, a separate agent that had seen only the SKILL.md files produced each answer, and another fresh agent graded it against the criteria above.

**Status after the 3 December 2026 session:** every one of the 13 cases passed in its latest run (later cases and runs are in the log table above). One MAJOR issue found in the final MN-2 run is fixed but not yet re-tested. Several MINOR issues remain open; see the grading files in `runs/`.

**Update — re-run 5 (MN-2, after the last fix):** PASS 6/6, no MAJOR issues, graded by a separate fresh agent. Two MINOR issues caused by the skill's own wording (arsa payı applies to the quorum, not ordinary decisions; notifying absent owners is required, not optional) were corrected afterwards. **All 13 cases have now passed in their latest run, and no known MAJOR issue remains open.**

---

## Changes to the pass criteria

We record every change to a test so that nobody has to wonder whether a test was made easier after a failure.

- **3 Dec 2026, TP-2.** The first run graded TP-2 as "classify the request as *bilgi edinme* (4982) and warn about its exceptions". While reviewing that run we found the criterion itself was wrong: an *imar durumu belgesi* is normally a **service the municipality issues on application** (3071, often with a fee), and a 4982 copy may not replace the official certificate. The criterion now asks for **both routes**. The skill was changed to match, then re-run. This makes the test stricter, not easier: the answer must now cover two routes instead of one.
- **3 Dec 2026, MN-2.** The "fresh-rerun-2" grading failed MN-2 because the minutes were not marked as a draft. The skill was fixed and re-run three times (`mn2-final*.md`); the last run passed 6/6, and its grading is at the end of `runs/2026-12-03-mn2-final-3.md`.
