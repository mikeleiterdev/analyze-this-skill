# [Watch the tutorial · Stop Just Chatting With Claude! (Use AI Skills Like the Top 1%)](https://youtu.be/geGCpNi-pB8)

In 9 minutes, I turn five spoken instructions into **Analyze This**, test it on a real link and show how to change the skill when the answer falls short. Follow along with the finished skill below, then adapt it to a task you repeat every week.

[More tutorials on Mike Leiter | Practical AI](https://www.youtube.com/@mikeleiterdev) · [Download both skills][bundle] · [Installation by app](#install)

## What you get

**[Analyze This](skills/analyze-this/SKILL.md)** helps you decide whether a tool is worth your time. Give it a link and your goal. It checks outside sources, compares alternatives with what you already use and recommends what to try first.

**[Bonus · Skill Audit](skills/skill-audit/SKILL.md)** helps you make your own skills shorter and easier to maintain. It spots repetition and conflicting rules. Ask it to apply the fixes and it keeps the working instructions concise, moving the reasons behind them into `DESIGN.md`.

## Try it

After installing, paste the example from the video into a chat with web access.

```text
Use Analyze This on https://github.com/anthropics/skills/tree/main/skills/skill-creator
I want to turn my saved instructions into skills.
```

On first use, choose **1** to set up a profile, **2** for a general answer or **3** to supply your own profile. Stay in the chat. The skill picks up your link after setup.

To improve your own skill, attach its folder or ZIP and ask **“Use Skill Audit to show me the three most useful changes before editing.”**

## Install

[Download the plugin ZIP][bundle] directly (no Git or cloning needed). It includes both **Analyze This** and **Skill Audit**.

**Recommended for any AI app or coding agent:** Start with [Ask your AI to install it](#ask-your-ai-to-install-it) right below. Whether you're in a chat app (Claude, ChatGPT, Gemini) or a coding agent (Claude Code, Codex, Antigravity, Cursor), one prompt lets your AI install both skills permanently — or walk you through the exact manual steps if it can't install directly.

If you prefer manual instructions for a specific app, jump to it below:

- [Ask your AI to install it](#ask-your-ai-to-install-it) *(recommended — works anywhere)*
- [Claude](#claude)
- [ChatGPT](#chatgpt)
- [Claude Code](#claude-code)
- [OpenAI Codex](#openai-codex)
- [Google Antigravity](#google-antigravity)

### Ask your AI to install it

1. [Download the plugin ZIP][bundle].
2. In a chat app, attach the ZIP to a new chat. In a coding agent with local file access, leave it in your Downloads folder (or copy it to the machine where your agent runs).
3. Paste this prompt:

```text
Install the Analyze This and Skill Audit skills from analyze-this-plugin.zip
permanently for my user account (check my attached file or Downloads folder).
Ask before replacing any existing files. If you can't install them directly
here, walk me through the manual steps. When done, tell me how to use each
skill and whether I need to restart.
```

### Claude

Use [Ask your AI to install it](#ask-your-ai-to-install-it) above, or upload manually:

[Download the plugin ZIP][bundle]. Keep it zipped. In [Claude](https://claude.ai/plugins), select **Plugins → Add → Upload plugin** and choose the file. Check **Your plugins** for Analyze This.

If your sidebar shows **Customize**, open **Plugins** there and use the custom upload option. If you only have a Skills uploader, download [Analyze This][single] and [Skill Audit][audit] separately. Use **Customize → Skills → + → Create skill → Upload a skill** for each ZIP. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### ChatGPT

Use [Ask your AI to install it](#ask-your-ai-to-install-it) above, or upload manually:

[Download the plugin ZIP][bundle]. On ChatGPT web, open **Plugins → Add ZIP file** and select the ZIP. If the option is missing, check your [workspace permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

### Claude Code

Use [Ask your AI to install it](#ask-your-ai-to-install-it) above, or install both skills permanently for your user account manually:

1. [Download the plugin ZIP][bundle] and unzip it.
2. Copy the `analyze-this` and `skill-audit` folders from `skills/` into `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`).
3. Start a new Claude Code session and run `/skills` to confirm both appear. Invoke them with `/analyze-this` and `/skill-audit`.

### OpenAI Codex

Use [Ask your AI to install it](#ask-your-ai-to-install-it) above, or install both skills permanently for your user account manually:

1. [Download the plugin ZIP][bundle] and unzip it.
2. Copy the `analyze-this` and `skill-audit` folders from `skills/` into `~/.agents/skills/`.
3. Start a fresh Codex session and type `$analyze-this` or `$skill-audit`. [Codex skill locations](https://developers.openai.com/codex/skills)

### Google Antigravity

Use [Ask your AI to install it](#ask-your-ai-to-install-it) above, or install permanently via the [Antigravity CLI](https://antigravity.google/docs/plugins/?tab=ide):

1. [Download the plugin ZIP][bundle] and extract it into a folder named `analyze-this` with `plugin.json` directly inside.
2. From the parent folder, run:

```sh
agy plugin install ./analyze-this
agy plugin list
```

<details>
<summary>Save, reuse or update your profile</summary>

With local file access, the skill checks `~/.config/analyze-this/who-am-i.md` and asks before saving. In [Claude](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) or [ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), add your approved profile to a **private** project for reuse. You can also attach it directly.

Say “Update my Analyze This profile” to change it. For manual setup, use the [template](skills/analyze-this/references/who-am-i.md), [example](skills/analyze-this/references/who-am-i-example.md) or this prompt.

```text
Help me set up my Analyze This profile. Ask one question at a time
about my work, AI experience, tools, priorities and dealbreakers.
Skip what I already answered. Omit confidential details. Show me
the draft before saving privately or giving me a copy of who-am-i.md.
Then continue any analysis I requested.
```

</details>

[MIT](LICENSE) © 2026 Mike Leiter · Rebuild the downloads with `python3 build.py` (Python 3.9+).

[bundle]: https://github.com/mikeleiterdev/analyze-this-skill/raw/refs/heads/main/dist/analyze-this-plugin.zip
[single]: https://github.com/mikeleiterdev/analyze-this-skill/raw/refs/heads/main/dist/analyze-this.zip
[audit]: https://github.com/mikeleiterdev/analyze-this-skill/raw/refs/heads/main/dist/skill-audit.zip
