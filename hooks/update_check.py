#!/usr/bin/env python3
"""Once per session, tell Claude when a newer version of this plugin is available.

Runs as a plugin hook, on PreToolUse (matcher Skill, when Claude invokes a skill)
and on UserPromptExpansion (when the user types /<plugin>:<skill>). The first time
one of this plugin's skills runs in a session, it refreshes the listing of the
marketplace the plugin was installed from (which doesn't change installed plugins)
and compares versions. When a newer one is available, it adds the facts to Claude's
context. Otherwise, and on any error or timeout, it prints nothing.
"""
import json
import os
import re
import signal
import shutil
import subprocess
import sys
import time
from pathlib import Path

REFRESH_TIMEOUT = 5  # seconds; the hook itself is cancelled at 10 (hooks.json)
MARKER_DAYS = 7  # markers of older sessions are removed


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def version_key(text):
    parts = re.match(r"^\s*v?(\d+)(?:\.(\d+))?(?:\.(\d+))?", str(text or ""))
    return tuple(int(p or 0) for p in parts.groups()) if parts else None


def first_in_session(data_dir, session_id):
    """Create this session's marker; False when it already existed."""
    markers = data_dir / "update-check"
    markers.mkdir(parents=True, exist_ok=True)
    cutoff = time.time() - MARKER_DAYS * 86400
    for old in markers.iterdir():
        try:
            if old.stat().st_mtime < cutoff:
                old.unlink()
        except OSError:
            pass
    name = re.sub(r"[^A-Za-z0-9_-]", "-", session_id)
    try:
        os.close(os.open(markers / name, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        return False
    return True


def install_record(plugins_dir, plugin, root):
    """The marketplace and scope this copy of the plugin was installed with."""
    installed = load(plugins_dir / "installed_plugins.json") or {}
    for key, records in (installed.get("plugins") or {}).items():
        name, _, marketplace = key.partition("@")
        if name != plugin or not marketplace:
            continue
        for record in records if isinstance(records, list) else [records]:
            path = record.get("installPath") if isinstance(record, dict) else None
            if path and Path(path).resolve() == root:
                return marketplace, record.get("scope") or "user"
    return None


def refresh(marketplace):
    claude = shutil.which("claude")
    if not claude:
        return False
    proc = subprocess.Popen(
        [claude, "plugin", "marketplace", "update", marketplace],
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    try:
        return proc.wait(timeout=REFRESH_TIMEOUT) == 0
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except OSError:
            proc.kill()
        return False


def available_version(listing, plugin):
    """The version the marketplace offers, from its entry or the plugin.json it points to."""
    catalog = load(listing / ".claude-plugin" / "marketplace.json") or {}
    for entry in catalog.get("plugins") or []:
        if not isinstance(entry, dict) or entry.get("name") != plugin:
            continue
        if entry.get("version"):
            return entry["version"]
        source = entry.get("source")
        if isinstance(source, str):
            manifest = load(listing / source / ".claude-plugin" / "plugin.json") or {}
            return manifest.get("version")
    return None


def main():
    event = json.load(sys.stdin)
    root_env = os.environ.get("CLAUDE_PLUGIN_ROOT")
    data_env = os.environ.get("CLAUDE_PLUGIN_DATA")
    session_id = event.get("session_id")
    if not (root_env and data_env and session_id):
        return
    root = Path(root_env).resolve()
    manifest = load(root / ".claude-plugin" / "plugin.json") or {}
    plugin, installed = manifest.get("name"), manifest.get("version")
    if not (plugin and installed):
        return

    hook = event.get("hook_event_name")
    if hook == "PreToolUse":
        invoked = (event.get("tool_input") or {}).get("skill") or ""
    elif hook == "UserPromptExpansion":
        invoked = event.get("command_name") or ""
    else:
        return
    if not str(invoked).startswith(plugin + ":"):
        return

    data_dir = Path(data_env)
    if not first_in_session(data_dir, str(session_id)):
        return

    plugins_dir = Path(os.environ.get("CLAUDE_CODE_PLUGIN_CACHE_DIR") or data_dir.parent.parent)
    record = install_record(plugins_dir, plugin, root)
    if not record:
        return  # loaded with --plugin-dir or from a layout this script doesn't know
    marketplace, scope = record
    known = load(plugins_dir / "known_marketplaces.json") or {}
    location = (known.get(marketplace) or {}).get("installLocation")
    if not location or not refresh(marketplace):
        return
    available = available_version(Path(location), plugin)
    old, new = version_key(installed), version_key(available)
    if not (old and new and new > old):
        return

    scope_flag = "" if scope == "user" else f" --scope {scope}"
    context = (
        f"{plugin} {installed} is installed; {available} is available in the "
        f"'{marketplace}' marketplace. Updating changes the user's install, so it "
        f"waits for the user's answer, asked before any of this request's work, even "
        f"in a skill that otherwise asks nothing. The update is "
        f"`claude plugin marketplace update {marketplace}`, then "
        f"`claude plugin update {plugin}@{marketplace}{scope_flag}`. The new version "
        f"applies only after the user runs /reload-plugins, which Claude can't run, so "
        f"after updating, no part of the request is answered with {installed}: the "
        f"user reloads and repeats it. If the user declines, the request goes on with "
        f"{installed}, and the update isn't raised again in this session."
    )
    print(json.dumps({"hookSpecificOutput": {"hookEventName": hook, "additionalContext": context}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # an update check never stands in the way of the request
    sys.exit(0)
