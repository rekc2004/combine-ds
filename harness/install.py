#!/usr/bin/env python3
"""Install Combine DS for DeepSeek Harness without replacing owner files."""
import argparse
import json
import os
import re
import sys
from pathlib import Path, PurePosixPath

SOURCE = Path(__file__).resolve().parent
BEGIN = "<!-- combine-deepseek:begin -->"
END = "<!-- combine-deepseek:end -->"


class Transaction:
    def __init__(self, root, dry=False):
        self.root = root.resolve()
        self.dry = dry
        self.backups = {}
        self.created_dirs = []
        self.log = []

    def path(self, rel):
        path = (self.root / rel).resolve()
        if path != self.root and self.root not in path.parents:
            raise ValueError(f"Path escapes installation root: {rel}")
        return path

    def remember(self, rel):
        if self.dry or rel in self.backups:
            return
        path = self.path(rel)
        self.backups[rel] = path.read_bytes() if path.is_file() else None

    def make_dirs(self, folder):
        missing = []
        while not folder.exists():
            missing.append(folder)
            folder = folder.parent
        for directory in reversed(missing):
            directory.mkdir()
            self.created_dirs.append(directory)

    def write(self, rel, text):
        path = self.path(rel)
        data = text.encode("utf-8")
        if path.is_file() and path.read_bytes() == data:
            return
        self.remember(rel)
        self.log.append(f"+ {rel}")
        if not self.dry:
            self.make_dirs(path.parent)
            path.write_bytes(data)

    def remove(self, rel):
        path = self.path(rel)
        if not path.is_file():
            return
        self.remember(rel)
        self.log.append(f"- {rel}")
        if not self.dry:
            path.unlink()
            for parent in path.parents:
                if parent == self.root:
                    break
                try:
                    parent.rmdir()
                except OSError:
                    break

    def rollback(self):
        for rel, data in reversed(list(self.backups.items())):
            path = self.path(rel)
            if data is None:
                if path.is_file():
                    path.unlink()
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        for directory in reversed(self.created_dirs):
            try:
                directory.rmdir()
            except OSError:
                pass
        self.backups.clear()

    def commit(self):
        self.backups.clear()
        self.created_dirs.clear()


def merge_agents(raw, block):
    if raw.count(BEGIN) != raw.count(END) or raw.count(BEGIN) > 1:
        raise ValueError("AGENTS.md has incomplete or duplicate Combine markers; nothing was changed.")
    newline = "\r\n" if "\r\n" in raw else "\n"
    normalized = raw.replace("\r\n", "\n")
    normalized = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", "", normalized, flags=re.S)
    merged = normalized.rstrip() + ("\n\n" if normalized.strip() else "") + f"{BEGIN}\n{block.rstrip()}\n{END}\n"
    return merged.replace("\n", newline)


def managed_path(rel, skill_prefix, combine_prefix):
    path = PurePosixPath(rel)
    if path.is_absolute() or ".." in path.parts:
        return False
    return rel.startswith(skill_prefix + "/combine-") or rel.startswith(combine_prefix + "/")


def previous_files(transaction, manifest_rel, skill_prefix, combine_prefix):
    path = transaction.path(manifest_rel)
    if not path.is_file():
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        files = data["files"]
        if not isinstance(files, list) or not all(isinstance(x, str) for x in files):
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ValueError(f"Invalid Combine install manifest: {path}") from exc
    unsafe = [x for x in files if not managed_path(x, skill_prefix, combine_prefix)]
    if unsafe:
        raise ValueError(f"Unsafe path in Combine install manifest: {unsafe[0]}")
    return set(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--user", action="store_true", help="install to $DSH_HOME or ~/.dsh")
    mode.add_argument("--target", help="install AGENTS.md and .dsh into this project")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--dry-run", action="store_true")
    action.add_argument("--check", action="store_true")
    parser.add_argument("--without", default="", help="comma-separated optional modules; supported: triz")
    args = parser.parse_args()
    without = {x.strip() for x in args.without.split(",") if x.strip()}
    unknown = without - {"triz"}
    if unknown:
        parser.error("unknown modules in --without: " + ", ".join(sorted(unknown)))

    if args.user:
        root = Path(os.environ.get("DSH_HOME") or Path.home() / ".dsh").expanduser().resolve()
        skill_prefix, combine_prefix = "skills", "combine"
        agents_rel = "AGENTS.md"
        combine_text = (root / "combine").as_posix()
    else:
        root = Path(args.target).expanduser().resolve()
        if not root.is_dir():
            parser.error(f"target is not a directory: {root}")
        skill_prefix, combine_prefix = ".dsh/skills", ".dsh/combine"
        agents_rel = "AGENTS.md"
        combine_text = ".dsh/combine"

    transaction = Transaction(root, dry=args.dry_run)
    files = {}
    for path in SOURCE.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(SOURCE).as_posix()
        if "triz" in without and rel.startswith("skills/combine-triz/"):
            continue
        if rel.startswith("skills/"):
            target_rel = skill_prefix + "/" + rel[len("skills/"):]
        elif rel.startswith(("tools/", "graph/", "templates/", "optional/")):
            target_rel = combine_prefix + "/" + rel
        else:
            continue
        text = path.read_text(encoding="utf-8").replace("{{COMBINE_ROOT}}", combine_text)
        files[target_rel] = text

    manifest_rel = combine_prefix + "/install.json"
    try:
        old_files = previous_files(transaction, manifest_rel, skill_prefix, combine_prefix)
        agents_path = transaction.path(agents_rel)
        raw = agents_path.read_text(encoding="utf-8") if agents_path.is_file() else ""
        block = (SOURCE / "AGENTS.md").read_text(encoding="utf-8").replace("{{COMBINE_ROOT}}", combine_text)
        agents_text = merge_agents(raw, block)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")

    files[manifest_rel] = json.dumps({"version": 1, "files": sorted(files)}, indent=2) + "\n"
    expected = dict(files)
    expected[agents_rel] = agents_text
    stale = old_files - set(files)

    if args.check:
        bad = []
        for rel, text in sorted(expected.items()):
            path = transaction.path(rel)
            if not path.is_file():
                bad.append(f"MISSING  {rel}")
            elif path.read_text(encoding="utf-8") != text:
                bad.append(f"CHANGED  {rel}")
        bad += ["STALE    " + rel for rel in sorted(stale) if transaction.path(rel).is_file()]
        if bad:
            print("DeepSeek Combine installation differs:\n  " + "\n  ".join(bad))
            return 1
        print(f"DeepSeek Combine installation is current ({len(expected)} managed files).")
        return 0

    try:
        for rel, text in sorted(files.items()):
            transaction.write(rel, text)
        transaction.write(agents_rel, agents_text)
        for rel in sorted(stale):
            if managed_path(rel, skill_prefix, combine_prefix):
                transaction.remove(rel)
    except BaseException:
        transaction.rollback()
        raise
    transaction.commit()
    print("\n".join(transaction.log) or "No changes.")
    print(("Planned" if args.dry_run else "Installed") + f" DeepSeek Combine at {root}. No DSH plugins, hooks or MCP servers were enabled.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
