# Using these skills in the Claude app (no Claude Code needed)

**In short:** You don't need Claude Code to use the skills in this project. Download a ready-made ZIP file, upload it in the Claude app's settings, and Claude will use it whenever it fits your request. It takes about 2 minutes per skill.

## 1. Download a skill

Click a link below. A ZIP file downloads to your computer. **Don't unzip it:** you upload the ZIP as it is.

| Skill | What it does | Download |
| --- | --- | --- |
| formal-letter | Complaint, refund, repair and appeal letters | [formal-letter.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/formal-letter.zip) |
| professional-email | Rough notes → a clear, polite work email | [professional-email.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/professional-email.zip) |
| resume-builder | CV / resume and cover letter for a specific job | [resume-builder.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/resume-builder.zip) |
| plain-language | Explains contracts, official letters and medical reports simply | [plain-language.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/plain-language.zip) |
| meeting-notes | Messy notes → decisions, tasks and a follow-up message | [meeting-notes.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/meeting-notes.zip) |
| turkey-official-petition | 🇹🇷 Turkish official petitions (*dilekçe*) | [turkey-official-petition.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-official-petition.zip) |
| turkey-consumer-complaint | 🇹🇷 Faulty products and services: Tüketici Hakem Heyeti | [turkey-consumer-complaint.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-consumer-complaint.zip) |
| turkey-tenant-letter | 🇹🇷 Tenants: deposit back, repairs | [turkey-tenant-letter.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-tenant-letter.zip) |
| germany-tenant-letter | 🇩🇪 Tenants in Germany: Kaution back, repairs | [germany-tenant-letter.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-tenant-letter.zip) |
| germany-benefits-objection | 🇩🇪 Germany: objecting to a Jobcenter or benefits decision | [germany-benefits-objection.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-benefits-objection.zip) |
| germany-immigration-office | 🇩🇪 Germany: permit expiring, no appointment at the Ausländerbehörde | [germany-immigration-office.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-immigration-office.zip) |
| germany-broadcast-fee | 🇩🇪 Germany: broadcast fee (GEZ) exemption and letters | [germany-broadcast-fee.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-broadcast-fee.zip) |
| us-tenant-letter | 🇺🇸 US renters: security deposit back, repairs | [us-tenant-letter.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-tenant-letter.zip) |
| us-debt-credit-letter | 🇺🇸 US: debt collectors and credit report errors | [us-debt-credit-letter.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-debt-credit-letter.zip) |
| us-health-insurance-appeal | 🇺🇸 US: appealing a health insurance denial | [us-health-insurance-appeal.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-health-insurance-appeal.zip) |
| us-unemployment-appeal | 🇺🇸 US: appealing an unemployment denial | [us-unemployment-appeal.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-unemployment-appeal.zip) |
| us-billing-dispute | 🇺🇸 US: disputing card and bank charges | [us-billing-dispute.zip](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-billing-dispute.zip) |

## 2. Turn on file creation (one time only)

Skills need a feature called code execution, which lets Claude create and edit files.

1. Open Claude at [claude.ai](https://claude.ai) (or the desktop app).
2. Go to **Settings → Capabilities**.
3. Make sure **Code execution and file creation** is on. (In newer versions this may be called **Create and edit files**.)

On a **Team or Enterprise** plan, your organisation's admin controls this. If you can't find it, ask them.

## 3. Upload the skill

1. Go to **Customize → Skills**. (Menus move: in our test on 17 December 2026 the Turkish interface showed it under *Keşfet → Eklentileriniz → Ekle*, probably Discover → your plugins → Add in English.)
2. Click the **+** button, then **+ Create skill**.
3. Choose **Upload a skill** and select the ZIP file you downloaded.
4. The skill appears in your list. Make sure its switch is **on**.

Repeat for each skill you want.

## 4. Use it

You don't need to call the skill by name. Just ask normally, in any language:

- "My landlord won't fix the heating. Help me write a letter." → **formal-letter**
- "Turn these notes into an email to my manager: …" → **professional-email**
- "What does this contract say, and is anything in it bad for me?" → **plain-language**

Claude notices the skill fits and follows it. Skills are available on all plans, including Free.

## If something goes wrong

| Problem | What to do |
| --- | --- |
| The upload fails | Upload the ZIP exactly as downloaded. Don't unzip it, rename it or put it inside another folder. |
| I can't find Customize → Skills | Check step 2 first: skills only appear when file creation is on. Menu names sometimes change (in our December 2026 test the Turkish interface showed *Keşfet → Eklentileriniz → Ekle*, see step 1); the [official help page](https://support.claude.com/en/articles/12512180-using-skills-in-claude) always has the current steps. |
| Claude doesn't seem to use the skill | Check the skill's switch is on, then start a new chat. You can also say "use the formal-letter skill". |

> Privacy: skills only tell Claude *how* to do a job. They don't send your data anywhere. Still, avoid pasting things like passwords, card numbers or ID numbers into any chat. See the [privacy guide](09-privacy.md).

## Using Claude Code instead?

You can install all skills at once with two commands. See [Installing plugins](02-installing-plugins.md) or the [README](../README.md#how-to-use-them).

*Last checked against the official help page: 3 December 2026.*

---

← Previous: [Glossary](07-glossary.md) · [All guides](../README.md#new-to-claude-beginner-guides) · Next: [Privacy: what to share with Claude, and what not to](09-privacy.md) →
