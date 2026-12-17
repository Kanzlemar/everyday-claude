# Use these skills with other AI tools (Codex, OpenCode, ZCode, Gemini, Copilot…)

**In short:** the skills in this project are plain text files in the open [Agent Skills](https://agentskills.io) format: a folder with one `SKILL.md` file inside. Many AI tools besides Claude read this format. For most of them, you install the skills by copying the skill folders into **one shared folder** on your computer: `.agents/skills` in your home folder.

**What has been tested:** see the [compatibility table](../README.md#use-with-other-ai-tools) in the README. Besides Claude, nine tools are **verified** in their command-line versions (we ran our skills in them once per check, mostly from a project folder rather than the home folder used below). The others are **documented only**: their official docs say they read this format, but use is not verified yet. If you use one of them, you can [report how it went](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml) (no coding).

Using Claude? You don't need this guide: see [How to use them](../README.md#how-to-use-them). These steps need a computer; on a phone, use the Claude app ([guide 8](08-skills-in-the-claude-app.md)).

---

## 1. Which folder does my tool read?

Most tools read the shared folder. Pick the row for your tool. **For you (all projects)** is a folder in your home folder: the skills work everywhere. **Only one project** is a folder inside that project's folder: the skills work only there.

| Your tool | For you (all projects) | Only one project | Official docs |
| --- | --- | --- | --- |
| OpenAI Codex, OpenCode, Antigravity CLI, Gemini CLI, Qwen Code, GitHub Copilot, Goose, Amp, Windsurf / Devin Desktop | **`~/.agents/skills`** (the shared folder) | `.agents/skills` | [Codex](https://developers.openai.com/codex/skills) · [OpenCode](https://opencode.ai/docs/skills/) · [Antigravity](https://antigravity.google/docs/skills/) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) · [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) · [Goose](https://goose-docs.ai/docs/guides/context-engineering/using-skills/) · [Amp](https://ampcode.com/docs/customize/skills) · [Devin Desktop](https://docs.devin.ai/desktop/cascade/skills) |
| Cursor / Grok Build, **Agents Window** | **`~/.agents/skills`** | `.agents/skills` | [Grok Build](https://docs.grok.com/build/agents-window/skills) |
| Cursor / Grok Build, **Terminal UI** | **`~/.agents/skills`** | `.grok/skills` | [Grok Build](https://docs.grok.com/build/agents-window/skills) |
| Kiro CLI 3.7.1 or newer | `~/.agents/skills` or `~/.kiro/skills` | `.kiro/skills` | [kiro.dev](https://kiro.dev/docs/skills/) |
| Kiro IDE | `~/.kiro/skills` (or Import, see [section 4](#4-check-that-it-works)) | `.kiro/skills` | [kiro.dev](https://kiro.dev/docs/skills/) |
| ZCode (Z.ai) | `~/.zcode/skills` (or Import, see [section 4](#4-check-that-it-works)) | `.zcode/skills` | [zcode.z.ai](https://zcode.z.ai/en/docs/skill) |
| Cline | `~/.cline/skills` | `.cline/skills` | [docs.cline.bot](https://docs.cline.bot/features/skills) |
| Claude Code | `~/.claude/skills` (or the plugin) | `.claude/skills` | [code.claude.com](https://code.claude.com/docs/en/skills) |
| Claude app (claude.ai, desktop, phone) | no folder: upload a ZIP ([guide 8](08-skills-in-the-claude-app.md)) | no folder | [support.claude.com](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |

Not sure? Use the **For you** folder: it's the easy choice, and sections 2 and 3 below install there.

`~` means your home folder:

- **Windows:** `C:\Users\YOUR-NAME` → the shared folder is `C:\Users\YOUR-NAME\.agents\skills`
- **Mac:** `/Users/YOUR-NAME` → `/Users/YOUR-NAME/.agents/skills`
- **Linux:** `/home/YOUR-NAME` → `/home/YOUR-NAME/.agents/skills`

Each skill must sit in its **own folder, named exactly like the skill**, with `SKILL.md` directly inside:

```
.agents
└── skills
    ├── resume-builder
    │   └── SKILL.md
    ├── professional-email
    │   └── SKILL.md
    └── (your other skills stay as they are)
```

**Only for one project? Three steps by hand:**

1. **Make the folder.** Open your project's folder in your file manager and create the folder from the **Only one project** column, for example `.agents`, and inside it `skills`. Names start with a dot: on Windows, if the name is refused, type `.agents.` (Windows drops the last dot). On a Mac, Finder refuses dot names, so open **Terminal**, type `cd ` (with a space), drag the project folder into the window, press Enter, then paste `mkdir -p .agents/skills && open .agents/skills` and press Enter (change `.agents` to your tool's folder if it's different).
2. **Copy the skills in.** Put each skill folder (with its `SKILL.md` directly inside) into that `skills` folder, the same way as in [section 2, step B](#step-b-one-skill-drag-it-in).
3. **Check.** Open your AI tool **in that project folder**, start a new session, and ask for the list of skills ([section 4](#4-check-that-it-works)).

Anyone who gets a copy of that project folder also gets the skills in it.

**Found is not the same as used.** If the tool lists the skill, it has *found* it. Whether its AI then *uses* it for your question is a separate step: if it doesn't, name the skill in your request ([section 4](#4-check-that-it-works)).

---

## 2. Without the terminal (by hand)

### Step A: open the skills folder (once)

The folder's name starts with a dot, so it's easiest to create and open it with one line:

- **Windows:** open **PowerShell** from the Start menu, paste this line and press Enter. A folder window opens.

  ```powershell
  New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null; explorer "$HOME\.agents\skills"
  ```

- **Mac:** open **Terminal** (Applications → Utilities), paste this line and press Enter. A Finder window opens.

  ```bash
  mkdir -p ~/.agents/skills && open ~/.agents/skills
  ```

- **Linux (no terminal):** open your file manager (often called **Files**) and go to your **Home** folder. Press **Ctrl + H** to show hidden folders (their names start with a dot; in most file managers the same keys hide them again). If there is no `.agents` folder, right-click an empty spot → **New Folder** and name it `.agents` (with the dot). Open it, create a folder named `skills` the same way if it isn't there, and open that too.

Keep that window open. (Using ZCode, Cline or Kiro IDE? Use their folder from section 1 instead of `.agents\skills`.)

### Step B, one skill: drag it in

1. **Download the skill's ZIP** from the [skills list in the README](../README.md#countries) (for example `resume-builder.zip`).
2. **Open the ZIP:** on Windows, double-click it (it opens like a folder; don't use "Extract All"). On a Mac, double-click it (it unpacks next to the ZIP).
3. You'll see **one folder** named like the skill (`resume-builder`), with `SKILL.md` inside.
4. **Drag that folder** into the skills folder from step A.
5. If your computer says a folder with that name **already exists, choose Skip, No or Cancel**, don't replace or merge it: it may be a different skill. See [Updating](#5-updating-to-a-new-version).

```
resume-builder.zip                 your skills folder (step A)
└── resume-builder    ── drag ──▶  skills
    └── SKILL.md                   └── resume-builder
                                       └── SKILL.md
```

### Step B, all skills: drag them in

1. **Download [the whole project as a ZIP](https://github.com/Potatohh/everyday-claude/archive/refs/heads/main.zip).**
2. **Open it** (double-click, as above), then open `everyday-claude-main` → `skills`.
3. **Select all the folders** inside (Ctrl + A on Windows, Cmd + A on a Mac) and **drag them** into the skills folder from step A. If asked about existing folders, **skip** them (choose Skip, No or Cancel; don't replace or merge).

Then restart your AI tool.

---

## 3. With the terminal (faster, never replaces anything)

These commands **never replace or delete** anything: a folder that's already there is skipped, and you're told. Run the **download** block first, then **one** of the install blocks, **in the same window**. If you close the window, start again with the download block: until then the other blocks just say so and do nothing.

Each download goes into a **new, empty temporary folder**. If the download fails, you're told, and the other blocks do nothing (an older download is never used).

Using ZCode, Cline or Kiro IDE? In the **download** block, change `.agents\skills` (or `.agents/skills`) to your tool's folder from section 1, for example `.zcode\skills`. The install, update and remove blocks then use that folder too.

### Windows (PowerShell)

Open **PowerShell** from the Start menu, paste a block, press Enter.

**1. Download** (nothing is installed yet):

```powershell
$ecSrc = $null; $ecDest = "$HOME\.agents\skills"; $ProgressPreference = "SilentlyContinue"
try { $ecWork = Join-Path ([IO.Path]::GetTempPath()) ("everyday-claude-" + [guid]::NewGuid().ToString("N")); New-Item -ItemType Directory -Path $ecWork -ErrorAction Stop | Out-Null; Invoke-WebRequest "https://github.com/Potatohh/everyday-claude/archive/refs/heads/main.zip" -OutFile "$ecWork\main.zip" -UseBasicParsing -ErrorAction Stop; Expand-Archive -LiteralPath "$ecWork\main.zip" -DestinationPath "$ecWork\unzipped" -ErrorAction Stop; $s = "$ecWork\unzipped\everyday-claude-main\skills"; if (-not (Test-Path -LiteralPath $s -PathType Container)) { throw "no skills folder in the download" }; $ecSrc = $s; Get-ChildItem -LiteralPath $ecSrc -Directory -Name } catch { $ecSrc = $null; "Download failed, nothing was installed: $($_.Exception.Message)" }
```

You should see the list of skill names.

**2a. Install all skills:**

```powershell
if (-not $ecSrc -or -not $ecDest -or -not (Test-Path -LiteralPath $ecSrc -PathType Container)) { "Run the download block first, in this same window. Nothing was done." } else { New-Item -ItemType Directory -Force -Path $ecDest -ErrorAction Stop | Out-Null; Get-ChildItem -LiteralPath $ecSrc -Directory | ForEach-Object { $t = Join-Path $ecDest $_.Name; if (Test-Path -LiteralPath $t) { "skipped $($_.Name): a folder with this name is already there" } else { Copy-Item -LiteralPath $_.FullName -Destination $t -Recurse -ErrorAction Stop; "installed $($_.Name)" } } }
```

**2b. Install one skill** (change `resume-builder` to the skill you want):

```powershell
$ecName = "resume-builder"
if (-not $ecSrc -or -not $ecDest -or -not (Test-Path -LiteralPath $ecSrc -PathType Container)) { "Run the download block first, in this same window. Nothing was done." } elseif ($ecName -notmatch '^[a-z0-9-]+$' -or -not (Test-Path -LiteralPath (Join-Path $ecSrc "$ecName\SKILL.md") -PathType Leaf)) { "Skill not found: check the name. Nothing was done." } elseif (Test-Path -LiteralPath (Join-Path $ecDest $ecName)) { "skipped ${ecName}: a folder with this name is already there" } else { New-Item -ItemType Directory -Force -Path $ecDest -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath (Join-Path $ecSrc $ecName) -Destination (Join-Path $ecDest $ecName) -Recurse -ErrorAction Stop; "installed $ecName" }
```

### Mac and Linux (Terminal)

Open **Terminal**, paste a block, press Enter.

**1. Download** (nothing is installed yet):

```bash
EC_SRC=""; EC_DEST="$HOME/.agents/skills"
if EC_WORK=$(mktemp -d "${TMPDIR:-/tmp}/everyday-claude.XXXXXX") && curl -fsSL -o "$EC_WORK/main.zip" https://github.com/Potatohh/everyday-claude/archive/refs/heads/main.zip && unzip -q "$EC_WORK/main.zip" -d "$EC_WORK/unzipped" && [ -d "$EC_WORK/unzipped/everyday-claude-main/skills" ]; then EC_SRC="$EC_WORK/unzipped/everyday-claude-main/skills"; ls "$EC_SRC"; else echo "Download failed, nothing was installed."; fi
```

You should see the list of skill names. (On Linux, if it says `unzip: command not found`, install it first, for example `sudo apt install unzip`, then run the download block again.)

**2a. Install all skills:**

```bash
if [ -z "$EC_SRC" ] || [ -z "$EC_DEST" ] || [ ! -d "$EC_SRC" ]; then echo "Run the download block first, in this same window. Nothing was done."; else mkdir -p "$EC_DEST" && for d in "$EC_SRC"/*/; do n=$(basename "$d"); if [ -e "$EC_DEST/$n" ] || [ -L "$EC_DEST/$n" ]; then echo "skipped $n: a folder with this name is already there"; else cp -R "${d%/}" "$EC_DEST/$n" && echo "installed $n"; fi; done; fi
```

**2b. Install one skill** (change `resume-builder` to the skill you want):

```bash
EC_NAME=resume-builder
if [ -z "$EC_SRC" ] || [ -z "$EC_DEST" ] || [ ! -d "$EC_SRC" ]; then echo "Run the download block first, in this same window. Nothing was done."; elif ! printf '%s' "$EC_NAME" | grep -Eq '^[a-z0-9-]+$' || [ ! -f "$EC_SRC/$EC_NAME/SKILL.md" ]; then echo "Skill not found: check the name. Nothing was done."; elif [ -e "$EC_DEST/$EC_NAME" ] || [ -L "$EC_DEST/$EC_NAME" ]; then echo "skipped $EC_NAME: a folder with this name is already there"; else mkdir -p "$EC_DEST" && cp -R "$EC_SRC/$EC_NAME" "$EC_DEST/$EC_NAME" && echo "installed $EC_NAME"; fi
```

Then restart your AI tool.

The temporary download folders aren't deleted; your computer clears its temporary files over time.

**"skipped" for a skill?** You already have a folder with that name. If it's an older copy of our skill, see [Updating](#5-updating-to-a-new-version). If it's a different skill of yours, leave it: our copy wasn't installed.

The download is the current version of the project on GitHub (the `main` branch). It can include small fixes made since the last [release](https://github.com/Potatohh/everyday-claude/releases).

---

## 4. Check that it works

1. **Restart** the tool (or start a new session).
2. Ask: *"List the skills you can use."* Our skills (formal-letter, plain-language, us-tenant-letter…) should be in the list. Some tools have a command for this (below), which is more reliable than asking.
3. Ask normally, for example *"My landlord won't return my deposit, help me write to him."* A good tool picks the matching skill by itself. If it doesn't, name it: *"Use the us-tenant-letter skill."*

Tool-specific notes, from each tool's official docs (not tested by us unless the [table](../README.md#use-with-other-ai-tools) says so):

- **OpenAI Codex:** call a skill on purpose with `$` and its name, for example `$resume-builder`. If a new skill doesn't show up, restart Codex. In our test (a pre-release Codex CLI on Windows, one run per skill), Codex picked and opened the right skill by itself for all 17 skills, and followed it fully in 12 ([test log](../evals/runs/2026-12-16-other-tools-compat.md#codex-cli-17-skill-run-17-december-2026)). If it ever doesn't use a skill, name it with `$`. On Windows, Codex reads skill files through its Windows sandbox; if it refuses to run commands, set up its Windows sandbox as the Codex documentation describes. [Docs](https://developers.openai.com/codex/skills)
- **OpenCode:** no setup needed; it also reads `~/.claude/skills`. [Docs](https://opencode.ai/docs/skills/)
- **ZCode:** instead of copying, you can open **Settings → Skills**, choose **Import**, and import skills you already installed for Claude Code or Codex CLI. After copying by hand, click **Refresh** on the Skills page and check the skill is turned on. [Docs](https://zcode.z.ai/en/docs/skill)
- **Antigravity CLI:** it also reads `~/.gemini/config/skills`. [Docs](https://antigravity.google/docs/skills/)
- **Gemini CLI:** `gemini skills list --all` shows the skills it found. In our test (16 Dec 2026) it no longer accepted a personal Google sign-in and pointed us to Antigravity; with a free Gemini API key it used the right skill by itself for 14 of 15 requests in our unfinished run. [Docs](https://geminicli.com/docs/cli/skills/)
- **Qwen Code:** it also reads `~/.qwen/skills`. Its free sign-in (Qwen OAuth) ended on 15 April 2026; you now need a paid plan or an API key. In our test, with a free Gemini API key (`--auth-type gemini`), it picked the right skills, but 7 of 17 answers broke off with an API error. [Docs](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/)
- **Cursor / Grok Build:** Cursor was renamed Grok Build on 30 November 2026 ([announcement](https://grok.com/news/cursor-is-now-grok-build)). It also reads `~/.cursor/skills`. The folder name must match the skill name (ours do). In our test of the terminal version, skills in a project's folder loaded only after the project was trusted; skills in `~/.agents/skills` loaded without that. [Docs](https://docs.grok.com/build/agents-window/skills)
- **GitHub Copilot:** works in the Copilot CLI and agent mode; support in an IDE depends on its version. It also reads `~/.copilot/skills`. Copilot keeps the list of skills under a size limit (15,000 characters in our test). Ours fit, but if Copilot warns that skills "exceeded the skill prompt budget", remove skills you don't use. [Docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
- **Goose:** no extension to turn on. In our test, with a free Gemini API key, it used the right skill by itself for 15 of 17 requests. [Docs](https://goose-docs.ai/docs/guides/context-engineering/using-skills/)
- **Free Gemini API key (Gemini CLI, Qwen Code, Goose):** keep it in an environment variable; never paste it into a chat, a skill or a file you share. A key from a Google Cloud project with billing turned on can cost money, and the free tier's daily limits can change. **Privacy:** on the free tier, Google may use what you send to improve its products, and human reviewers may read it ([terms](https://aistudio.google.com/docs/terms)), so don't use it for letters with personal details you wouldn't want anyone else to see.
- **Amp:** `amp skills list` shows the skills it found. [Docs](https://ampcode.com/docs/customize/skills)
- **Windsurf / Devin Desktop:** Windsurf's skills docs now point to Devin Desktop's, which still read `.windsurf/skills` in a project. It also reads `~/.config/devin/skills`. [Docs](https://docs.devin.ai/desktop/cascade/skills)
- **Kiro:** in the IDE you can import instead of copying: in the Kiro panel, under **Agent Steering & Skills**, click **+** → **Import a skill** → **from a folder**, and pick the skill's folder. [Docs](https://kiro.dev/docs/skills/)
- **Cline:** skills are on when found; each has a switch in the Skills menu. In the CLI, loading a skill needs approval like any other tool: in our test, a run with `--auto-approve false` couldn't load skills, while Cline's default could. [Docs](https://docs.cline.bot/features/skills)

---

## 5. Updating to a new version

The install steps never replace a folder, so to update: **move our old folders out of the way, then install again.**

**By hand:** in the skills folder, move our skill folders (for example `resume-builder`) into a new folder outside `skills`, for example `.agents\skills-old`. Then install again (section 2). When the new version works, you can delete `skills-old`.

**With the terminal:** in the same window, run the **download** block from section 3 first (so you have the new version), then the **move** block below for **one skill you choose**. It **doesn't delete anything**: it moves only that skill's folder into a new backup folder next to `skills` (named `skills-old-` plus the date, time and skill name), which your AI tools don't read. It does nothing if the name isn't one of our skills, or if the installed folder has no `SKILL.md` with that name. Then install that skill again (section 3, block 2b). **Repeat for each skill** you want to update.

Before moving, check that the folder is really our skill, not your own skill with the same name: open its `SKILL.md` and compare it with ours. If you moved your own skill by mistake, move it back from the backup folder.

**Windows (PowerShell)** (change `resume-builder` to the skill you want):

```powershell
$ecName = "resume-builder"
if (-not $ecSrc -or -not $ecDest -or -not (Test-Path -LiteralPath $ecSrc -PathType Container)) { "Run the download block first, in this same window. Nothing was moved." } elseif ($ecName -notmatch '^[a-z0-9-]+$' -or -not (Test-Path -LiteralPath (Join-Path $ecSrc "$ecName\SKILL.md") -PathType Leaf)) { "Not one of our skills: check the name. Nothing was moved." } elseif (-not (Test-Path -LiteralPath (Join-Path $ecDest "$ecName\SKILL.md") -PathType Leaf) -or -not (Select-String -LiteralPath (Join-Path $ecDest "$ecName\SKILL.md") -Pattern "^name:\s*$ecName\s*$" -Quiet)) { "No installed skill named $ecName in $ecDest. Nothing was moved." } else { $ecBackup = Join-Path (Split-Path $ecDest) ("skills-old-" + (Get-Date -Format yyyyMMdd-HHmmss) + "-" + $ecName); New-Item -ItemType Directory -Path $ecBackup -ErrorAction Stop | Out-Null; Move-Item -LiteralPath (Join-Path $ecDest $ecName) -Destination $ecBackup -ErrorAction Stop; "moved $ecName to $ecBackup" }
```

**Mac and Linux (Terminal)** (change `resume-builder` to the skill you want):

```bash
EC_NAME=resume-builder
if [ -z "$EC_SRC" ] || [ -z "$EC_DEST" ] || [ ! -d "$EC_SRC" ]; then echo "Run the download block first, in this same window. Nothing was moved."; elif ! printf '%s' "$EC_NAME" | grep -Eq '^[a-z0-9-]+$' || [ ! -f "$EC_SRC/$EC_NAME/SKILL.md" ]; then echo "Not one of our skills: check the name. Nothing was moved."; elif ! grep -Eq "^name:[[:space:]]*$EC_NAME[[:space:]]*$" "$EC_DEST/$EC_NAME/SKILL.md" 2>/dev/null; then echo "No installed skill named $EC_NAME in $EC_DEST. Nothing was moved."; else EC_BACKUP="$(dirname "$EC_DEST")/skills-old-$(date +%Y%m%d-%H%M%S)-$EC_NAME"; mkdir "$EC_BACKUP" && mv "$EC_DEST/$EC_NAME" "$EC_BACKUP/" && echo "moved $EC_NAME to $EC_BACKUP"; fi
```

---

## 6. Removing the skills

- **By hand:** open the skills folder (section 2, step A) and move the skill's folder (for example `resume-builder`) out of `skills`, for example into `.agents\skills-old`.
- **With the terminal:** run the download block and the **move** block from [Updating](#5-updating-to-a-new-version) for each skill you want to remove, and don't install it again. The skill ends up in a `skills-old-…` backup folder. Nothing is deleted; you can delete the backup yourself when you're sure.
- **Kiro, ZCode or Cline:** do the same with the folder you used, or turn the skill off in the tool's skills settings.

---

## 7. Did you try it? Tell us

Whatever happened, it helps. [Report a result](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml): which tool, which skill, and whether it found and followed the skill. Please use made-up names and details in your test, never your own.

The same safety advice applies in every tool: the skills give information, not legal advice; check important things with a professional, and read [what to share and what not to](09-privacy.md).

*Folders and steps last checked against each tool's official docs: 16 December 2026. Tools change fast: if a step is out of date, please [tell us](https://github.com/Potatohh/everyday-claude/issues/new/choose).*

---

← Previous: [Summarise a long PDF or document](10-summarise-a-pdf.md) · [All guides](../README.md#new-to-claude-beginner-guides)
