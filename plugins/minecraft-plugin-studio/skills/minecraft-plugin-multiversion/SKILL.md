---
name: minecraft-plugin-multiversion
description: "Build, migrate, debug and verify Minecraft Java Edition server plugins for Bukkit, Spigot, Paper, Purpur and Folia, single releases or ranges through 26.4. Use for JavaPlugin, plugin.yml, Gradle/Maven, cross-version adapters, region scheduling and JAR compatibility. ساخت پلاگین ماینکرفت تک ورژن و مولتی ورژن. Excludes client mods and datapacks."
---

# Minecraft Plugin Studio

Respond in the user's language. Deliver working source and a built plugin when possible. Preserve the existing project's build tool, package names, commands, permissions, storage and supported versions unless the task changes them.

## Define the targets

Inspect descriptors, dependency declarations, wrapper, CI, existing adapters and relevant logs. Distinguish server version from client protocol support via proxies or ViaVersion. Resolve ambiguous versions from project evidence. Ask only when a missing choice changes behavior or compatibility materially.

Read [platforms.md](references/platforms.md) for build coordinates, version boundaries, examples and threading. Run the optional Python tools relative to this skill directory, outside the user's source tree.

- Single release: `python scripts/matrix.py 26.4 --platform paper`. Use the direct public API for that build. Avoid unnecessary bridges.
- Range: `python scripts/matrix.py 1.8.8 26.4 --platform spigot paper purpur folia`. The output is CSV. For disjoint targets run separate commands. For a family such as 1.21.x select its first and last listed release.
- The [release list](references/releases.txt) follows Mojang release order. Check actual implementation availability and matching API artifacts individually. Mark missing builds unavailable and unresolved builds unknown. Never silently substitute a newer target. For other releases or snapshots consult the official manifest and platform metadata directly.

## Implement

1. Map each requested feature to the minimum public API, fallback behavior, owner thread and persistence needs. Choose one artifact if safe. If an incompatible loader or Java requirement forces variants, explain the split and map each JAR to its servers.
2. Keep the JavaPlugin entry point small. Register listeners and commands once in onEnable. Validate config before activation. In onDisable reject late callbacks, cancel tasks, drain bounded writes and release resources even after partial startup.
3. Validate sender, permission, arguments, world access and bounds. Cover console, non-op users and tab completion. Respect event cancellation and avoid mutating at MONITOR. Use UUID keys, version stored data and test upgrades against a copy. Separate blocking work from game state.
4. For multiple targets implement the smallest shared contract, isolate newer types and exercise both branches. For Folia follow the ownership rules in the guide before enabling its descriptor flag.

## Prove the result

- Run the repository wrapper (Windows gradlew.bat build or mvnw.cmd verify). Check actual test counts and failures. Test business logic separately from API mocks.
- Run `python scripts/check_jar.py path/to/plugin.jar --java 17` with the oldest intended runtime for each artifact. Inspect shaded dependencies and descriptor contents. Static inspection cannot verify API linkage.
- On available disposable servers test enable, command success and denial, event effects, persistence across restart, disconnect, disable and missing optional plugins. Include oldest, newest, each adapter boundary and each server family. Exercise concurrent distant regions and movement on real Folia. Do not modify a live server or accept a EULA on someone's behalf.
- For every claimed target report implementation/build, JVM, artifact, compile result, runtime result and remaining gaps. Distinguish sampled coverage from exhaustive tests. Include output paths and reproducible commands. If blocked, record the precise missing dependency or failed step.
