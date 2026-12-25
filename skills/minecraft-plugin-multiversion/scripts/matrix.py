"""Plan candidate server builds in Mojang release order, without network access."""
import argparse
import csv
from pathlib import Path
import sys

versions = (Path(__file__).resolve().parents[1] / "references/releases.txt").read_text(
    encoding="utf-8-sig").split()
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("first")
parser.add_argument("last", nargs="?")
parser.add_argument("--platform", type=str.lower, nargs="+", required=True,
                    choices=["bukkit", "spigot", "paper", "purpur", "folia"])
args = parser.parse_args()
try:
    start = versions.index(args.first)
    end = versions.index(args.last or args.first)
except ValueError as exc:
    parser.error(f"{exc}. Use exact release IDs from references/releases.txt")
if start > end:
    parser.error("Reversed range")

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["release", "platform", "review", "build", "jdk", "compile", "runtime"])
for version in versions[start:end+1]:
    v = tuple(map(int, version.split(".")))
    review = ("legacy-materials" if v < (1, 13) else
              "flattened" if v < (1, 20, 5) else
              "components" if v < (26, 1) else "year-numbering")
    for server in dict.fromkeys(args.platform):
        out.writerow([version, server, review, "unknown", "unknown", "untested", "untested"])
