"""Check plugin archive layout and baseline class versions. Does not load code."""
import argparse
from collections import Counter
import zipfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("jar")
parser.add_argument("--java", required=True, type=int)
args = parser.parse_args()
errors = []
with zipfile.ZipFile(args.jar) as jar:
    names = Counter(jar.namelist())
    descriptors = {"plugin.yml", "paper-plugin.yml"}.intersection(names)
    if not descriptors:
        errors.append("Missing root descriptor")
    count = 0
    for name, copies in names.items():
        if copies > 1 and (name in descriptors or name.endswith(".class")):
            errors.append("Duplicate " + name)
        if not name.endswith(".class") or name.startswith("META-INF/versions/") or name == "module-info.class":
            continue
        count += 1
        if name.startswith(("org/bukkit/", "io/papermc/paper/", "net/minecraft/",
                            "org/spigotmc/", "org/purpurmc/purpur/")):
            errors.append("Bundled server class " + name)
        with jar.open(name) as stream:
            header = stream.read(8)
        if len(header) != 8 or header[:4] != bytes.fromhex("cafebabe"):
            errors.append("Invalid class header " + name)
        elif int.from_bytes(header[6:], "big") > args.java + 44:
            errors.append(f"Above Java {args.java} baseline (review isolated adapters) " + name)
        elif header[4:6] == b"\xff\xff":
            errors.append("Preview bytecode " + name)
    if not count:
        errors.append("No base classes")
print(f"{count} base classes, descriptors: {sorted(descriptors)}")
if errors:
    print(*errors[:15], sep="\n")
    raise SystemExit(f"{len(errors)} findings")
print("Basic archive checks passed. Verify YAML, versioned entries and linkage separately.")
