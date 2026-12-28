"""Build the exact allowlist of Markdown paths exposed by the static reader.

Include tracked Markdown (the existing public corpus) and newly registered reports;
exclude untracked, unregistered files. Never include document contents or absolutes.
"""
from pathlib import Path, PurePosixPath
import json
import subprocess

ROOTS = {"agent-researches", "catalog", "audits", "formalization", "sources", "provenance"}

def included(root, name):
    path = PurePosixPath(name)
    if (not name or "\\" in name or path.is_absolute()
            or any(x.startswith(".") or x == ".." for x in path.parts)
            or path.suffix.lower() != ".md"
            or (len(path.parts) > 1 and path.parts[0] not in ROOTS)):
        return False
    candidate = root / Path(*path.parts)
    return candidate.resolve().is_relative_to(root.resolve()) and candidate.is_file()

def build(root):
    root = Path(root).resolve()
    tracked = subprocess.check_output([
        "git", "-c", "safe.directory=" + root.as_posix(), "-C", str(root),
        "ls-files", "-z", "--", "*.md"
    ]).decode("utf-8").split("\0")
    inventory = json.loads((root / "catalog/inventory.json").read_text("utf-8"))
    registered = [
        row["path"] for row in inventory["files"]
        if row["catalog_status"] in {"cataloged", "source_recorded_separately"}
    ]
    cards = [
        path.relative_to(root).as_posix()
        for path in (root / "catalog/artifacts").glob("A*/card.md")
    ]
    generated = ["catalog/README.md", "catalog/topics.md", "catalog/previews/REGISTER.md"]
    files = sorted({name for name in tracked + registered + cards + generated if included(root, name)})
    target = root / "catalog/markdown-manifest.json"
    target.write_text(json.dumps({"version": 1, "files": files}, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8", newline="\n")
    return len(files)

if __name__ == "__main__":
    print(f"Markdown reader: {build(Path(__file__).resolve().parents[1])} documents")
