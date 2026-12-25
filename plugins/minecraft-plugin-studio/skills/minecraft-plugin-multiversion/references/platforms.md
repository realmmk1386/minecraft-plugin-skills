# Platform and version decisions

## Resolve the build first

Use the server log or version output to identify the exact fork, Minecraft release, build and JVM. Read the corresponding Javadocs and resolve dependencies from the vendor. Check the actual downloaded POM and JAR. A website returning HTML with HTTP 200 is not a dependency. Record timestamped snapshot resolution or locks for reproduction.

| Requested server | Compile contract and sources |
| --- | --- |
| Bukkit / CraftBukkit | Bukkit is the API. Identify a concrete runtime. Use the matching Bukkit artifact if available or verify the Bukkit subset against that runtime. Avoid Spigot extensions. [JavaPlugin](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/plugin/java/JavaPlugin.html) |
| Spigot | Use org.spigotmc:spigot-api from [snapshots](https://hub.spigotmc.org/nexus/content/repositories/snapshots/). [26.4 API builds](https://hub.spigotmc.org/nexus/service/rest/repository/browse/public/org/spigotmc/spigot-api/26.4-R0.1-SNAPSHOT/). [Descriptor](https://www.spigotmc.org/wiki/plugin-yml/) |
| Paper | Use io.papermc.paper:paper-api from https://repo.papermc.io/repository/maven-public/ per [setup](https://docs.papermc.io/paper/dev/project-setup/). Check [26.4 signatures](https://jd.papermc.io/paper/26.4/index.html). |
| Purpur | Use Paper when sufficient. For Purpur-only features resolve org.purpurmc.purpur:purpur-api from https://repo.purpurmc.org/snapshots and isolate the integration. Verify the fork and feature configuration with [Purpur docs](https://purpurmc.org/docs/purpur/) and [build list](https://api.purpurmc.org/v2/purpur). |
| Folia | Verify actual builds and matching scheduler APIs. Use Paper API where shared. For Folia-only types check the corresponding Folia API publication first. Read [Folia](https://github.com/PaperMC/Folia) and [Paper's guide](https://docs.papermc.io/paper/dev/folia-support/). |

Use Gradle compileOnly or Maven provided for server APIs. Keep a single server API per compile classpath. Relocate conflicting bundled libraries where needed and preserve service metadata. Use the wrapper with a compatible build JVM. Select a compiler that can read the API bytecode and set --release for the oldest runtime of each module. Audit dependency bytecode too.

Paper examples for Gradle Kotlin DSL, with the version passed via -PpaperApi:

```kotlin
plugins { java }
repositories {
    mavenCentral()
    maven("https://repo.papermc.io/repository/maven-public/")
}
dependencies { compileOnly("io.papermc.paper:paper-api:" + providers.gradleProperty("paperApi").get()) }
java { toolchain.languageVersion.set(JavaLanguageVersion.of(25)) }
```

For 26.4 check the exact published build before pinning (the linked Javadocs show 26.4.build.71-alpha). Through 1.21.11 modern Paper commonly used versions like 1.21.11-R0.1-SNAPSHOT. Historical Paper group IDs and repositories vary. For Spigot Maven use its snapshot repository and, for example:

```xml
<dependency>
  <groupId>org.spigotmc</groupId>
  <artifactId>spigot-api</artifactId>
  <version>26.4-R0.1-SNAPSHOT</version>
  <scope>provided</scope>
</dependency>
```

## Boundaries worth testing

[Paper's recommended Java versions](https://docs.papermc.io/paper/getting-started/) are planning hints. Actual JVM requirements vary by build, especially inside a release family. Never infer the runtime minimum of every fork from this table.

| Paper family | Suggested JDK |
| --- | --- |
| 1.7.10 through 1.11.x | 8 |
| 1.12 through 1.16.4 | 11 |
| 1.16.5 | 16 |
| 1.17 through 1.19.x | 17 |
| 1.20 through 1.21.11 | 21 |
| 26.1 through 26.4 | 25 |

- Early releases require historical artifacts and may lack any build for the requested fork. Inspect exact signatures, event registration and scheduler availability. Keep archived test servers isolated.
- Pre-1.13 numeric data and modern namespaced materials need a mapping with explicit handling of unknowns. Keep separate legacy and modern descriptors if modern loaders reject legacy mode. Check off-hand interaction from 1.9 to avoid double effects.
- From 1.13 use a supported, quoted api-version at the lowest compatible API level. Omit it on pre-1.13. Paper accepts patch granularity starting with 1.20.5. Verify the loader's accepted values directly when [documentation](https://docs.papermc.io/paper/dev/plugin-yml/) trails the release. A lower declaration cannot fix missing symbols.
- Prefer PersistentDataContainer when present, with stable NamespacedKey and schema version. For earlier builds use a separate storage adapter. Across 1.20.5 review item components, serialization and [runtime mappings](https://docs.papermc.io/paper/dev/internals/). Do not downgrade saved worlds. Avoid internal classes when public APIs suffice.
- For 1.21.x and 26.x inspect registries and removed methods against each boundary. Never derive a CraftBukkit package from the release string. If NMS is essential, compile isolated implementations against exact mappings, check remapping requirements and refuse unsupported internals with a precise diagnostic.

## Minimal portable command

For a modern Spigot 1.16.5 baseline place this in src/main/resources/plugin.yml. Adjust the declaration for the actual target. Use plugin.yml for Bukkit portability. A Paper-only paper-plugin.yml project uses its own command registration lifecycle.

```yaml
name: BeaconCheck
version: '1.0.0'
main: example.beacon.BeaconCheck
api-version: '1.16'
commands:
  beaconcheck:
    permission: beaconcheck.use
    usage: /beaconcheck
permissions:
  beaconcheck.use:
    default: op
```

In src/main/java/example/beacon/BeaconCheck.java:

```java
package example.beacon;

import java.util.Objects;
import org.bukkit.plugin.java.JavaPlugin;

public final class BeaconCheck extends JavaPlugin {
    @Override public void onEnable() {
        Objects.requireNonNull(getCommand("beaconcheck"), "Check plugin.yml")
            .setExecutor((sender, command, label, args) -> {
                if (args.length != 0) return false;
                sender.sendMessage("BeaconCheck is active");
                return true;
            });
    }
}
```

## One JAR across multiple families

For a Spigot 1.16.5 to Paper 26.4 feature, first attempt the oldest portable API. Keep business logic and interfaces in core. Compile a separate modern adapter only for improved behavior. Wire adapters by guarded class name after a capability probe using Class.forName with initialization disabled and the plugin class loader. Check method signatures as well as classes. Keep modern types out of baseline fields, annotations, static initializers and method signatures. Ensure minimization retains reflective classes. Probe optional plugin enablement and declare softdepend. Log unexpected linkage errors instead of hiding them.

Test the same final archive on old and new runtimes. Some scanners inspect all classes even when unused. If bytecode, descriptor or mapping conflicts persist, ship labeled variants sharing core, and explain any limitation to a one-JAR request.

## Ownership and asynchronous work

| Work | Bukkit / Spigot | Modern Paper / Folia with scheduler support |
| --- | --- | --- |
| Player inventory, health, teleport initiation | Main thread | Entity scheduler, follow entity across regions |
| Fixed block or chunk | Main thread | Region scheduler for target world and coordinates |
| Global time or global operations | Main thread | Global region scheduler where documented |
| Database, file, HTTP | Bounded worker | Async scheduler or bounded worker |

A global task cannot access arbitrary regions. For Folia, events may execute simultaneously. Protect plugin-owned state with immutable snapshots or atomic operations. Locks cannot confer region ownership. Avoid touching live objects from asynchronous chat or completion callbacks. On ordinary Bukkit use BukkitScheduler.runTask for the return path.

For a delayed home teleport, capture UUID, immutable destination and request ID on the player's owner. Load data off-thread. Dispatch destination checks to the owning region. Schedule back via the entity scheduler, recheck session, cooldown and permission, then call teleportAsync where supported. Handle scheduling rejection and retirement with lightweight bookkeeping only. Never block a tick thread on a future. Dispatch completion back to the current entity owner before sending feedback. Release pending state on failure, disconnect and disable. Test against a player moving between regions during the operation.

Add folia-supported: true only after reviewing all event paths, dependencies, tasks and shutdown. Test on an actual Folia build and disclose untested paths. When targeting Spigot too, keep all region scheduler references inside an optional adapter.
