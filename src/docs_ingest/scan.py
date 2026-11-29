from pathlib import Path

ROOT = Path(r"C:\Users\Ziad\projects\flutter-website")


def main() -> None:
    files = [p for p in ROOT.rglob("*.md")]
    print(len(files))

    sizes = [(p, p.stat().st_size) for p in files]
    top5 = sorted(sizes, key=lambda t: t[1], reverse=True)[:5]
    for path, size in top5:
        print(size, path.relative_to(ROOT))

    counts: dict[str, int] = {}
    for p in files:
        key = "/".join(p.relative_to(ROOT).parts[:3])
        counts[key] = counts.get(key, 0) + 1

    print("--- md files per folder ---")
    top_dirs = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:10]
    for folder, n in top_dirs:
        print(n, folder)
DOCS = ROOT / "sites" / "docs" / "src" / "content"
docs = [p for p in DOCS.rglob("*.md") if "release-notes" not in p.parts]
print(len(docs))

if __name__ == "__main__":
    main()