<p align="center">
  <img src="docs/assets/studio.svg" width="100%" alt="Minecraft Plugin Studio for Codex, Claude Code and Antigravity">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-64E5B0?style=for-the-badge&amp;labelColor=14233E" alt="MIT License"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Codex-193751?style=for-the-badge" alt="Codex"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Claude%20Code-963F24?style=for-the-badge" alt="Claude Code"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Antigravity-344990?style=for-the-badge" alt="Antigravity"></a>
</p>

<p align="center">
  <strong>Build Java server plugins for one release or across generations.</strong><br>
  Bukkit &nbsp;·&nbsp; Spigot &nbsp;·&nbsp; Paper &nbsp;·&nbsp; Purpur &nbsp;·&nbsp; Folia
</p>
<p align="center">
  <a href="#install">Install</a> &nbsp; / &nbsp;
  <a href="#try-it">Examples</a> &nbsp; / &nbsp;
  <a href="#compatibility">Compatibility</a> &nbsp; / &nbsp;
  <a href="docs/README.fa.md">راهنمای فارسی</a>
</p>

## What the skill does

Give your coding agent a feature and the servers you run. The skill guides it through choosing an API, writing the plugin, building a JAR and reporting what it actually tested.

| When you need… | The skill helps you… |
| :--- | :--- |
| A plugin for one server | Match the API, JDK, descriptor and build tool to that server |
| One JAR for several releases | Find the common API and isolate version-specific code |
| Folia support | Choose the scheduler that owns each entity or location |
| A release check | Inspect the JAR and separate compile results from live tests |

## Install

Choose **one method per host**. If Codex already has `minecraft-plugin-multiversion` installed globally, you can keep using it.

### Project install

Clone this repository outside your target project. Run **one** install command from the clone, replacing the path with an existing project directory. The installer uses Python 3.9+ and refuses to overwrite an existing skill.

```sh
git clone https://github.com/realmmk1386/minecraft-plugin-skills.git
cd minecraft-plugin-skills
```

| Host | Command |
| :--- | :--- |
| [Codex](https://developers.openai.com/codex/skills/) | `python tools/skills.py install codex --project "../MyPlugin"` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python tools/skills.py install claude --project "../MyPlugin"` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `python tools/skills.py install antigravity --project "../MyPlugin"` |

Codex and Antigravity share the same project folder. Install once if you use both. Start a new session in the target project.

<details>
<summary><strong>Manual install · project or personal</strong></summary>

Copy the entire [minecraft-plugin-multiversion](skills/minecraft-plugin-multiversion) folder into one destination below. Keep the scripts and references beside SKILL.md.

| Host | Project directory | Personal directory |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

On Windows, `~` means your user profile directory. You can also [download a ZIP](https://github.com/realmmk1386/minecraft-plugin-skills/archive/refs/heads/main.zip) and extract it first.

</details>

<details>
<summary><strong>Plugin install · Codex or Claude Code</strong></summary>

**Claude Code** can load the [plugin bundle](plugins/minecraft-plugin-studio) for a session. From your plugin development project, point to the cloned bundle.

```sh
claude --plugin-dir "../minecraft-plugin-skills/plugins/minecraft-plugin-studio"
```

Invoke it as `/minecraft-plugin-studio:minecraft-plugin-multiversion` in plugin mode.

**Codex** users with local marketplace support can add this repository as a marketplace and select `minecraft-plugin-studio`. Keep the [marketplace file](.agents/plugins/marketplace.json) and [bundle](plugins/minecraft-plugin-studio) under the same root.

</details>

## Try it

For a project install, type `$minecraft-plugin-multiversion` in Codex or `/minecraft-plugin-multiversion` in Claude Code. In Antigravity, select the skill from the slash menu. Or describe the task naturally.

**Single release**

> Build a /spawn command for Paper 26.4. Include a configurable cooldown, a bypass permission and tests for console senders.

**Multiple releases**

> Port my Spigot 1.16.5 plugin to Paper 26.4 while keeping support for the old server. Try one JAR first. Show which builds you tested.

**Folia**

> Review my delayed teleport command. Handle a player changing regions or disconnecting during the countdown.

## Compatibility

The [release catalog](skills/minecraft-plugin-multiversion/references/releases.txt) lists **104 Java Edition releases from 1.0 through 26.4**, sourced from [Mojang](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json). Server availability varies. The included command example compiled against Spigot 1.16.5 and 26.4. Other combinations require verification.

Run the optional offline tools from the repository root with Python 3.9+. Replace the JAR path and Java baseline with your own.

```sh
python skills/minecraft-plugin-multiversion/scripts/matrix.py 1.21.11 26.4 --platform paper folia
python skills/minecraft-plugin-multiversion/scripts/check_jar.py ../MyPlugin/build/libs/MyPlugin.jar --java 21
```

The planner starts every pairing as unverified. Archive checks cover descriptors, server classes and bytecode. Use the [platform guide](skills/minecraft-plugin-multiversion/references/platforms.md) to plan runtime tests.

## Maintaining the skill

Edit [skills/](skills/minecraft-plugin-multiversion/SKILL.md) and run `python tools/skills.py sync`. Review the changes, then run `python tools/skills.py check` to verify the [shared copy](.agents/skills/minecraft-plugin-multiversion), [Claude copy](.claude/skills/minecraft-plugin-multiversion) and [plugin bundle](plugins/minecraft-plugin-studio/skills/minecraft-plugin-multiversion). Remove obsolete mirror files manually if reported.

Independent project by [realmmk1386](https://github.com/realmmk1386). Packaging inspired by [Minecraft Agent Skills](https://github.com/Jahrome907/minecraft-agent-skills).
