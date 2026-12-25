"""Install the portable skill, refresh distribution copies or verify them."""
import argparse
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = "minecraft-plugin-multiversion"
PLUGIN = ROOT / "plugins/minecraft-plugin-studio"
SOURCE = ROOT / "skills" / NAME
HOSTS = {"codex": ".agents/skills", "claude": ".claude/skills",
         "antigravity": ".agents/skills"}
MIRRORS = [ROOT / path / NAME for path in dict.fromkeys(HOSTS.values())]
MIRRORS.append(PLUGIN / "skills" / NAME)


def inventory(folder):
    return {f.relative_to(folder): f.read_bytes().replace(b"\r\n", b"\n")
            for f in folder.rglob("*") if f.is_file()
            and "__pycache__" not in f.parts and f.suffix != ".pyc"}


def check():
    source = inventory(SOURCE)
    for folder in MIRRORS:
        actual = inventory(folder)
        if actual != source:
            changed = [str(p) for p in source.keys() | actual.keys()
                       if source.get(p) != actual.get(p)]
            sys.exit(f"Out of sync: {folder} {sorted(changed)}")
    market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    entry = market["plugins"][0]
    if ROOT / entry["source"]["path"] != PLUGIN:
        sys.exit("Wrong marketplace path")
    manifests = [json.loads((PLUGIN / f".{host}-plugin/plugin.json").read_text())
                 for host in ("codex", "claude")]
    if (any(m["name"] != entry["name"] for m in manifests)
            or manifests[0]["version"] != manifests[1]["version"]
            or PLUGIN / manifests[0]["skills"] != PLUGIN / "skills"):
        sys.exit("Plugin metadata mismatch")
    print(f"Verified {len(source)} files in each of 3 mirrors and both manifests.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "sync", "install"])
    parser.add_argument("host", nargs="?", choices=HOSTS)
    parser.add_argument("--project", type=Path)
    args = parser.parse_args()
    if not (SOURCE / "SKILL.md").is_file():
        sys.exit("Missing source skill")
    if args.action == "install":
        if not args.host or not args.project or not args.project.is_dir():
            parser.error("Use install HOST --project EXISTING_DIRECTORY")
        project = args.project.resolve()
        dest = project / HOSTS[args.host] / NAME
        if not dest.resolve().is_relative_to(project) or dest.exists() or dest.is_symlink():
            sys.exit(f"Refusing existing or redirected destination: {dest}")
        shutil.copytree(SOURCE, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"Installed {dest}")
        return
    if args.host or args.project:
        parser.error("Host and --project are for install only")
    if args.action == "sync":
        for mirror in MIRRORS:
            for path, data in inventory(SOURCE).items():
                target = mirror / path
                if not target.resolve().is_relative_to(ROOT):
                    sys.exit(f"Unexpected path: {target}")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
    check()


if __name__ == "__main__":
    main()
