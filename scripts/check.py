#!/usr/bin/env python3
"""Sensei's consistency checks for a skill plugin repository.

Usage:
    check.py [ROOT] [--release] [--scope-map] [--no-validate]
             [--skill-tokens N] [--description-chars N]
    check.py --skill FOLDER [--scope-map] [--skill-tokens N] [--description-chars N]

ROOT defaults to the current directory. Exit code 1 when any check fails;
warnings are printed but don't fail. On a branch, it also prints the size of each
SKILL.md and description changed against main, as information only. --skill checks
one skill folder, loose (SKILL.md at its root) or inside a plugin, and skips the
plugin-level checks: listings, changelog, git and validate. Standard library only.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def run(cmd, cwd):
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError:
        return None
    return out


# ---------- discovery ----------

def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except json.JSONDecodeError as e:
        err(f"{path}: invalid JSON ({e})")
        return None


def plugin_dirs(root):
    """Plugin folders in this repo: the root itself, or the marketplace's local sources."""
    dirs = []
    if (root / ".claude-plugin" / "plugin.json").exists():
        dirs.append(root)
    market = load_json(root / ".claude-plugin" / "marketplace.json")
    if market:
        for p in market.get("plugins", []):
            src = p.get("source")
            if isinstance(src, str) and src.startswith("./"):
                d = (root / src).resolve()
                if d != root.resolve() and (d / ".claude-plugin" / "plugin.json").exists():
                    dirs.append(d)
    if not dirs and (root / "skills").is_dir():
        dirs.append(root)
    return dirs


def parse_frontmatter(text):
    """Minimal YAML frontmatter reader: scalar keys, quoted values, and | or > blocks."""
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    block = text[3:end].strip("\n")
    body = text[end + 4:]
    data = {}
    lines = block.split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        key, value = m.group(1), m.group(2).strip()
        if value in ("|", ">", "|-", ">-"):
            parts = []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                parts.append(lines[i].strip())
                i += 1
            sep = "\n" if value.startswith("|") else " "
            data[key] = sep.join(p for p in parts).strip()
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key] = value
        i += 1
    return data, body


def read_limits(places, args):
    """Limits from the first docs/principles.md in places with a sensei:limits block; flags override."""
    limits = {"skill_tokens": None, "description_chars": None, "source": []}
    for place in places:
        p = place / "docs" / "principles.md"
        m = p.exists() and re.search(r"<!--\s*sensei:limits(.*?)-->", p.read_text(encoding="utf-8"), re.S)
        if m:
            for line in m.group(1).splitlines():
                kv = re.match(r"\s*([a-z_]+)\s*:\s*(\d+)", line)
                if kv and kv.group(1) in ("skill_tokens", "description_chars"):
                    limits[kv.group(1)] = int(kv.group(2))
            limits["source"].append(str(p))
            break
    if args.skill_tokens:
        limits["skill_tokens"] = args.skill_tokens
    if args.description_chars:
        limits["description_chars"] = args.description_chars
    if args.skill_tokens or args.description_chars:
        limits["source"].append("flags")
    return limits


# ---------- checks ----------

REF_RE = re.compile(r"(?<![\w/.-])((?:(?:\.\./)+(?:[\w-]+/){0,2})?(?:references|scripts|assets|agents|shared)/[\w./-]*[\w-]\.[a-z]{1,5})")


def sibling_pointer(src, target, sdir, own):
    """Warn when a path resolves into another skill's folder: content several skills use belongs in shared/."""
    try:
        parts = Path(os.path.normpath(target)).relative_to(sdir).parts
    except ValueError:
        return
    if len(parts) > 1 and parts[0] != own:
        warn(f"{src}: points into the skill '{parts[0]}' folder; content several skills use "
             f"goes in the plugin's shared/ folder, extracted by section, so no skill reads another's")


def check_skill(skill_md, limits, rel, plugin=None):
    """One skill folder. plugin is the plugin that holds it, or None for a loose skill."""
    folder = skill_md.parent
    sdir = plugin / "skills" if plugin else None
    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    where = rel(skill_md)
    if fm is None:
        err(f"{where}: no frontmatter")
        return None
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != folder.name:
        err(f"{where}: name '{name}' doesn't match folder '{folder.name}'")
    if not desc:
        err(f"{where}: no description")
    tokens = len(text) // 4
    if limits["skill_tokens"] and tokens > limits["skill_tokens"]:
        err(f"{where}: ~{tokens} tokens, over the {limits['skill_tokens']} limit")
    if limits["description_chars"] and len(desc) > limits["description_chars"]:
        err(f"{where}: description has {len(desc)} characters, over the {limits['description_chars']} limit")
    pointers = [(where, body, None)]
    for extra in sorted(folder.glob("references/**/*.md")):
        pointers.append((rel(extra), extra.read_text(encoding="utf-8"), extra.parent))
    for src, text_, here in pointers:
        for ref in sorted(set(REF_RE.findall(text_))):
            if "<" in ref or "*" in ref:
                continue
            # A path resolves from its own file: a reference's from its folder, SKILL.md's from the skill's.
            base = here if here is not None else folder
            if (base / ref).exists():
                if sdir:
                    sibling_pointer(src, base / ref, sdir, folder.name)
                continue
            if plugin is not None and (plugin / ref).exists():
                if ref.startswith("shared/"):
                    fixed = os.path.relpath(plugin / ref, base)
                    err(f"{src}: names {ref}, which resolves only from the plugin's root; "
                        f"from this file it's {fixed}")
                continue
            if here is not None and (folder / ref).exists():
                fixed = os.path.relpath(os.path.normpath(folder / ref), here)
                err(f"{src}: names {ref}, which resolves only from the skill's folder; "
                    f"from this file it's {fixed}")
                continue
            owners = [d for d in sdir.iterdir() if d.is_dir() and d != folder and (d / ref).exists()] if sdir else []
            if owners:
                path = os.path.relpath(owners[0] / ref, base)
                warn(f"{src}: names {ref}, which exists only in {', '.join(d.name for d in owners)} "
                     f"(fine if the text says whose it is; a path to read is {path}, but content "
                     f"several skills use goes in shared/ instead)")
            else:
                err(f"{src}: names {ref}, which doesn't exist")
    return {"name": name or folder.name, "description": desc, "body": body,
            "tokens": tokens, "path": where, "manual": fm.get("disable-model-invocation") == "true"}


def check_shared(plugin, rel):
    """The plugin's shared/ folder: content several skills use. Each pointer resolves from its own file."""
    for md in sorted((plugin / "shared").glob("**/*.md")):
        for ref in sorted(set(REF_RE.findall(md.read_text(encoding="utf-8")))):
            if "<" in ref or "*" in ref or (md.parent / ref).exists():
                continue
            if (plugin / ref).exists():
                fixed = os.path.relpath(plugin / ref, md.parent)
                err(f"{rel(md)}: names {ref}, which resolves only from the plugin's root; "
                    f"from this file it's {fixed}")
            else:
                err(f"{rel(md)}: names {ref}, which doesn't exist")


def check_skills(plugin, limits, rel):
    check_shared(plugin, rel)
    sdir = plugin / "skills"
    if not sdir.is_dir():
        return []
    found = (check_skill(md, limits, rel, plugin) for md in sorted(sdir.glob("*/SKILL.md")))
    return [s for s in found if s]


def check_agents(plugin, limits, rel):
    limit = limits["description_chars"]
    for agent_md in sorted((plugin / "agents").glob("*.md")):
        fm, _ = parse_frontmatter(agent_md.read_text(encoding="utf-8"))
        desc = (fm or {}).get("description", "")
        if limit and len(desc) > limit:
            err(f"{rel(agent_md)}: description has {len(desc)} characters, over the {limit} limit")


LISTING_RE = re.compile(r"^<!-- sensei:listing -->$", re.M)


def missing_skills(text, skills):
    return [s["name"] for s in skills
            if not re.search(rf"(?<![\w-]){re.escape(s['name'])}(?![\w-])", text)]


def check_listings(root, plugin, skills, rel):
    readme = root / "README.md"
    if not readme.exists():
        readme = plugin / "README.md"
    if readme.exists():
        for name in missing_skills(readme.read_text(encoding="utf-8"), skills):
            err(f"{rel(readme)}: doesn't mention the skill '{name}'")
    else:
        warn("no README.md")
    # Any other file marked as a listing must name every skill too.
    for md in sorted(plugin.rglob("*.md")):
        if md == readme or any(part.startswith(".") for part in md.relative_to(plugin).parts):
            continue
        text = md.read_text(encoding="utf-8")
        if LISTING_RE.search(text):
            for name in missing_skills(text, skills):
                err(f"{rel(md)}: marked as a listing, but doesn't mention the skill '{name}'")
    pj = load_json(plugin / ".claude-plugin" / "plugin.json")
    market = load_json(root / ".claude-plugin" / "marketplace.json")
    if pj and market:
        entry = next((p for p in market.get("plugins", []) if p.get("name") == pj.get("name")), None)
        if entry is None:
            err(f"marketplace.json: no entry named '{pj.get('name')}'")
        elif entry.get("description") and pj.get("description") and entry["description"] != pj["description"]:
            warn("plugin.json and marketplace.json describe the plugin differently")
    if pj and not re.match(r"^\d+\.\d+\.\d+$", str(pj.get("version", ""))):
        err(f"{rel(plugin / '.claude-plugin' / 'plugin.json')}: version '{pj.get('version')}' isn't X.Y.Z")


VERSION_RE = re.compile(r"^## \[(Unreleased|\d+\.\d+\.\d+)\](?: - (\d{4}-\d{2}-\d{2}))?\s*$")
GROUPS = {"Added", "Changed", "Deprecated", "Removed", "Fixed", "Security"}


def check_changelog(root, release):
    p = root / "CHANGELOG.md"
    if not p.exists():
        err("no CHANGELOG.md")
        return
    lines = p.read_text(encoding="utf-8").splitlines()
    versions, current, groups, unreleased_items = [], None, set(), 0
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            m = VERSION_RE.match(line)
            if not m:
                err(f"CHANGELOG.md:{n}: heading isn't '## [X.Y.Z] - YYYY-MM-DD' or '## [Unreleased]'")
                current = None
                continue
            current, groups = m.group(1), set()
            if current != "Unreleased" and not m.group(2):
                err(f"CHANGELOG.md:{n}: version {current} has no date")
            versions.append((current, n))
        elif line.startswith("### ") and current:
            g = line[4:].strip()
            if g not in GROUPS:
                err(f"CHANGELOG.md:{n}: unknown group '{g}'")
            if g in groups:
                err(f"CHANGELOG.md:{n}: group '{g}' repeated in [{current}]")
            groups.add(g)
        elif current == "Unreleased" and re.match(r"^\s*[-*] ", line):
            unreleased_items += 1
    names = [v for v, _ in versions]
    if names.count("Unreleased") != 1:
        err(f"CHANGELOG.md: {names.count('Unreleased')} [Unreleased] sections, expected 1")
    elif names[0] != "Unreleased":
        err("CHANGELOG.md: [Unreleased] isn't the first version")
    nums = [tuple(int(x) for x in v.split(".")) for v in names if v != "Unreleased"]
    if nums != sorted(nums, reverse=True) or len(set(nums)) != len(nums):
        err("CHANGELOG.md: versions aren't in strictly descending order")
    if release and unreleased_items == 0:
        # Right after the release commit [Unreleased] is empty by design; it means nothing
        # to release only once the newest version is tagged (or can't be told apart).
        newest = ".".join(map(str, nums[0])) if nums else None
        if not newest or not (root / ".git").exists() or tagged(root, newest):
            err("CHANGELOG.md: [Unreleased] is empty and the newest version is tagged: nothing to release")
    return nums[0] if nums else None


def tagged(root, version):
    out = run(["git", "tag", "--list", f"v{version}", f"*--v{version}"], root)
    return bool(out and out.returncode == 0 and out.stdout.strip())


def main_branch(root):
    out = run(["git", "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD"], root)
    if out and out.returncode == 0 and out.stdout.strip():
        return out.stdout.strip().split("/", 1)[-1]
    for b in ("main", "master"):
        out = run(["git", "rev-parse", "--verify", "--quiet", b], root)
        if out and out.returncode == 0:
            return b
    return None


def check_git(root):
    if not (root / ".git").exists():
        warn("not a git repository: branch and archive checks skipped")
        return False
    has_head = run(["git", "rev-parse", "--verify", "--quiet", "HEAD"], root)
    committed = bool(has_head and has_head.returncode == 0)
    status = run(["git", "status", "--porcelain"], root)
    if committed and status and status.stdout.strip():
        warn("uncommitted changes: the validator checks the last commit, not them")
    if not committed:
        warn("no commits yet: the validator checks the working tree")
    branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], root)
    branch = branch.stdout.strip() if branch and branch.returncode == 0 else None
    main = main_branch(root)
    if branch and main and branch != main and branch != "HEAD":
        diff = run(["git", "diff", "--name-only", f"{main}...HEAD"], root)
        files = diff.stdout.split() if diff and diff.returncode == 0 else []
        plugin_parts = ("skills/", "shared/", "agents/", "hooks/", "commands/", ".mcp.json", ".claude-plugin/")
        touches_plugin = any(any(part in f for part in plugin_parts) for f in files)
        touches_log = any(f.endswith("CHANGELOG.md") for f in files)
        if touches_plugin and not touches_log:
            err(f"branch '{branch}' changes the plugin but not CHANGELOG.md")
    return committed


def growth_lines(root, skills, limits):
    """Size of each SKILL.md and description changed on the branch, against the merge base with main.

    Information only: it never warns or fails. Prints nothing on main or without git.
    """
    if not (root / ".git").exists():
        return []
    branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], root)
    branch = branch.stdout.strip() if branch and branch.returncode == 0 else None
    main = main_branch(root)
    if not branch or not main or branch in (main, "HEAD"):
        return []
    mb = run(["git", "merge-base", main, "HEAD"], root)
    if not mb or mb.returncode != 0:
        return []
    base = mb.stdout.strip()

    def share(n, key):
        return f", {n * 100 // limits[key]}% of {limits[key]}" if limits[key] else ""

    lines = []
    for s in skills:
        old = run(["git", "show", f"{base}:./{s['path']}"], root)
        text = (root / s["path"]).read_text(encoding="utf-8")
        if old is None or old.returncode != 0:
            lines.append(f"{s['path']}: new, ~{s['tokens']} tokens{share(s['tokens'], 'skill_tokens')}")
            continue
        if old.stdout == text:
            continue
        old_fm, _ = parse_frontmatter(old.stdout)
        old_tokens = len(old.stdout) // 4
        lines.append(f"{s['path']}: ~{s['tokens']} tokens ({s['tokens'] - old_tokens:+d})"
                     f"{share(s['tokens'], 'skill_tokens')}")
        old_desc = (old_fm or {}).get("description", "")
        if old_desc != s["description"]:
            n = len(s["description"])
            lines.append(f"{s['path']} description: {n} characters ({n - len(old_desc):+d})"
                         f"{share(n, 'description_chars')}")
    gone = run(["git", "diff", "--relative", "--name-only", "--diff-filter=D", base, "--", "."], root)
    for f in (gone.stdout.split() if gone and gone.returncode == 0 else []):
        if re.search(r"(^|/)skills/[^/]+/SKILL\.md$", f):
            lines.append(f"{f}: removed")
    return lines


def validate(root, plugins, release, committed):
    if shutil.which("claude") is None:
        warn("claude CLI not found: validate skipped")
        return
    tmp = tempfile.mkdtemp(prefix="sensei-check-")
    try:
        if committed:
            archive = os.path.join(tmp, "head.tar")
            out = run(["git", "archive", "--format=tar", "-o", archive, "HEAD"], root)
            if not out or out.returncode != 0:
                err("git archive failed: " + (out.stderr.strip() if out else "git not found"))
                return
            dest = os.path.join(tmp, "repo")
            with tarfile.open(archive) as t:
                t.extractall(dest)
            # The validator finds the repository root by its .git; without one,
            # files at the root (such as a README) are missed for plugins in sub-folders.
            init = run(["git", "init", "-q"], dest)
            if not init or init.returncode != 0:
                err("git init in the archive copy failed: " + (init.stderr.strip() if init else "git not found"))
                return
            base = Path(dest)
        else:
            base = root
        targets = [base / p.relative_to(root) if p != root else base for p in plugins]
        for t in targets:
            cmd = ["claude", "plugin", "validate", str(t)]
            if release:
                cmd += ["--profile", "directory"]
            out = run(cmd, root)
            if out is None:
                warn("claude CLI not found: validate skipped")
                return
            if out.returncode != 0:
                text = (out.stdout + out.stderr).strip().splitlines()
                err("claude plugin validate failed:\n    " + "\n    ".join(text[-25:]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def scope_map(skills):
    print("Scope map")
    for s in skills:
        mode = " (manual)" if s["manual"] else ""
        print(f"\n## {s['name']}{mode} (~{s['tokens']} tokens)")
        print(f"Description: {s['description']}")
        paras = [p.strip() for p in re.split(r"\n\s*\n", s["body"]) if p.strip() and not p.strip().startswith("#")]
        if paras:
            opening = " ".join(paras[0].split())
            print(f"Opening: {opening[:700]}{'…' if len(opening) > 700 else ''}")


NO_LIMITS = "no size limits found (a sensei:limits block in docs/principles.md, or flags): sizes not checked"


def report():
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"FAIL: {e}")


def check_one_skill(folder, args):
    """--skill: one skill folder, loose or in a plugin, without the plugin-level checks."""
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        print(f"{folder}: no SKILL.md")
        return 1
    plugin = None
    if folder.parent.name == "skills" and (folder.parent.parent / ".claude-plugin").is_dir():
        plugin = folder.parent.parent
    places = []
    if plugin:
        places.append(plugin)
        top = run(["git", "rev-parse", "--show-toplevel"], plugin)
        if top and top.returncode == 0 and top.stdout.strip():
            places.append(Path(top.stdout.strip()))
    limits = read_limits(places, args)
    skill = check_skill(skill_md, limits, lambda p: os.path.relpath(p, folder.parent), plugin)
    if args.scope_map:
        scope_map([skill] if skill else [])
        return 0
    if not limits["skill_tokens"] or not limits["description_chars"]:
        warn(NO_LIMITS)
    report()
    if limits["source"]:
        print(f"limits: {limits['skill_tokens'] or '-'} tokens, {limits['description_chars'] or '-'} "
              f"description characters (from {' and '.join(limits['source'])})")
    where = f"in plugin {plugin.name}" if plugin else "loose"
    size = (f"~{skill['tokens']} tokens in SKILL.md, description of {len(skill['description'])} characters"
            if skill else "not read")
    print(f"{folder.name} ({where}): {size}; {len(errors)} failures, {len(warnings)} warnings")
    return 1 if errors else 0


def main():
    ap = argparse.ArgumentParser(description="Consistency checks for a skill plugin repository.")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--release", action="store_true", help="release checks: something to release in [Unreleased] or an untagged newest version, validate --profile directory")
    ap.add_argument("--scope-map", action="store_true", help="print each skill's description and opening, then exit")
    ap.add_argument("--no-validate", action="store_true", help="skip claude plugin validate")
    ap.add_argument("--skill", metavar="FOLDER",
                    help="check one skill folder, loose or in a plugin; skips listings, changelog, git and validate")
    ap.add_argument("--skill-tokens", type=int)
    ap.add_argument("--description-chars", type=int)
    args = ap.parse_args()

    if args.skill:
        return check_one_skill(Path(args.skill).resolve(), args)
    root = Path(args.root).resolve()
    rel = lambda p: os.path.relpath(p, root)
    plugins = plugin_dirs(root)
    if not plugins:
        print(f"{root}: no plugin found (.claude-plugin/plugin.json or skills/)")
        return 1
    limits = read_limits([root], args)
    skills = []
    for p in plugins:
        found = check_skills(p, limits, rel)
        check_agents(p, limits, rel)
        check_listings(root, p, found, rel)
        skills += found

    if args.scope_map:
        scope_map(skills)
        return 0

    check_changelog(root, args.release)
    committed = check_git(root)
    if not args.no_validate:
        validate(root, plugins, args.release, committed)

    if not limits["skill_tokens"] or not limits["description_chars"]:
        warn(NO_LIMITS)
    report()
    growth = growth_lines(root, skills, limits)
    if growth:
        print("size against main:")
        for line in growth:
            print(f"  {line}")
    total = sum(s["tokens"] for s in skills)
    print(f"{len(skills)} skills, ~{total} tokens in SKILL.md files; "
          f"{len(errors)} failures, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
