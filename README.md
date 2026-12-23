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

Choose your app below. The [plugin ZIP][bundle] includes both skills. Download it directly without cloning the repository.

[Claude](#claude) · [ChatGPT](#chatgpt) · [Claude Code](#claude-code) · [OpenAI Codex](#openai-codex) · [Google Antigravity](#google-antigravity) · [Other coding agents](#ask-a-coding-agent-to-install-it)

### Claude

[Download the plugin ZIP][bundle]. Keep it zipped. In [Claude](https://claude.ai/plugins), select **Plugins → Add → Upload plugin** and choose the file. Check **Your plugins** for Analyze This.

If your sidebar shows **Customize**, open **Plugins** there and use the custom upload option. If you only have a Skills uploader, download [Analyze This][single] and [Skill Audit][audit] separately. Use **Customize → Skills → + → Create skill → Upload a skill** for each ZIP. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### ChatGPT

[Download the plugin ZIP][bundle]. On ChatGPT web, open **Plugins → Add ZIP file** and select the ZIP. If the option is missing, check your [workspace permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Attaching the ZIP to an ordinary chat does not confirm installation.

### Claude Code

[Download the plugin ZIP][bundle]. For a [single session](https://code.claude.com/docs/en/cli-reference), open a terminal in the download folder and run the following command.

```sh
claude --plugin-dir ./analyze-this-plugin.zip
```

In that session, type `/analyze-this:analyze-this` followed by your link and goal. Use `/analyze-this:skill-audit` for the bonus skill. Repeat the launch command next time or use the [coding agent prompt](#ask-a-coding-agent-to-install-it) for a lasting install.

### OpenAI Codex

[Download the plugin ZIP][bundle] and use the [coding agent prompt](#ask-a-coding-agent-to-install-it). To install both skills manually, unzip it and copy the two folders inside `skills/` into `.agents/skills/` in your home folder. Start a fresh Codex session and type `$analyze-this`. [Codex skill locations](https://developers.openai.com/codex/skills)

### Google Antigravity

[Download the plugin ZIP][bundle]. Extract it into a folder named `analyze-this` with `plugin.json` directly inside. In the parent folder, run these [Antigravity CLI](https://antigravity.google/docs/plugins/?tab=ide) commands.

```sh
agy plugin install ./analyze-this
agy plugin list
```

### Ask a coding agent to install it

Try this in a coding agent that can read your Downloads folder and manage local files. It may need permission. If your agent runs on another computer, transfer the [ZIP][bundle] there first. For browser chats, use the app’s plugin uploader above.

```text
Find analyze-this-plugin.zip in my Downloads folder. If you can't
access it or find more than one copy, ask me for the exact path.
Inspect the archive and confirm it contains Analyze This and Skill Audit.
Use this app's supported plugin installer for my user account if available.
Otherwise, install the two folders under skills/ in this app's documented
user skills directory. Keep their references and folder structure intact.
Ask before replacing existing files. If neither method is supported,
stop and tell me which manual step is needed. Tell me where you installed
each skill, how to invoke it and whether I need to restart. Verify both
are discoverable if possible and say what you couldn't verify.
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
