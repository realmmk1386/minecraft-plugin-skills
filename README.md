# Minecraft Plugin Studio

A Codex skill for developing single-version and multi-version Minecraft Java server plugins for Bukkit, Spigot, Paper, Purpur and Folia. Includes a release planner, platform selection guide, scheduler patterns and a JAR inspection tool.

## Install

Ask Codex to install [minecraft-plugin-multiversion](skills/minecraft-plugin-multiversion) from this repository into your user skills directory. Python 3.9+ runs the optional offline tools. Use the JDK and build system required by the target server.

## Try it

> $minecraft-plugin-multiversion Build a /home plugin for Spigot 1.16.5 and Paper 26.4. Keep one JAR if possible and show the evidence for each target.

> $minecraft-plugin-multiversion یک پلاگین تلپورت برای Folia بساز و جابه‌جایی بازیکن بین دو منطقه و قطع اتصال را تست کن.

## Coverage

The release list comes from [Mojang's version manifest](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json), filtered to Java releases through 26.4. A game release does not guarantee a corresponding server build. The planner starts every pairing unverified. Record API resolution, compilation and live tests separately. See the [workflow](skills/minecraft-plugin-multiversion/SKILL.md) and [technical guide](skills/minecraft-plugin-multiversion/references/platforms.md).

Independent project. No server binaries, third-party skill bundles or game assets are included.
