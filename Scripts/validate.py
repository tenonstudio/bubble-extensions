#!/usr/bin/env python3
"""Validate Bubble extension packages without executing extension code."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTENSIONS = ROOT / "extensions"
ID_RE = re.compile(r"^[a-z0-9]+(\.[a-z0-9-]+)+$")
ACTION_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
OUTPUTS = {"none", "paste", "copy", "show", "status", "preview"}
INPUTS = {"text", "html", "markdown", "rtf", "urls"}
RUN_TYPES = {"javascript", "url", "shell", "applescript", "shortcut", "service", "key"}

errors: list[str] = []
seen_ids: dict[str, Path] = {}


def fail(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def validate_manifest(package: Path) -> None:
    manifest_path = package / "BubbleExtension.json"
    try:
        data = json.loads(manifest_path.read_text())
    except Exception as exc:
        fail(manifest_path, f"invalid JSON: {exc}")
        return

    for key in ("manifestVersion", "apiVersion", "id", "name", "version", "actions"):
        if key not in data:
            fail(manifest_path, f"missing `{key}`")
    if data.get("manifestVersion") != 1:
        fail(manifest_path, "manifestVersion must be 1")
    if data.get("apiVersion") != 1:
        fail(manifest_path, "apiVersion must be 1")
    ext_id = data.get("id", "")
    if not ID_RE.match(ext_id):
        fail(manifest_path, f"invalid extension id: {ext_id!r}")
    if not VERSION_RE.match(data.get("version", "")):
        fail(manifest_path, "version must be semver, for example 1.0.0")
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        fail(manifest_path, "name must be non-empty")
    if ext_id in seen_ids:
        fail(manifest_path, f"duplicate extension id (also {seen_ids[ext_id]})")
    else:
        seen_ids[ext_id] = package

    permissions = data.get("permissions", [])
    if not isinstance(permissions, list):
        fail(manifest_path, "permissions must be an array")
    else:
        for permission in permissions:
            if permission not in {
                "clipboard.read", "clipboard.write", "network", "shell",
                "automation", "apps.open", "files.read", "files.write",
                "storage", "notifications",
            }:
                fail(manifest_path, f"unknown permission: {permission!r}")

    actions = data.get("actions")
    if not isinstance(actions, list) or not actions:
        fail(manifest_path, "actions must contain at least one action")
        return

    action_ids: set[str] = set()
    for index, action in enumerate(actions):
        label = f"actions[{index}]"
        if not isinstance(action, dict):
            fail(manifest_path, f"{label} must be an object")
            continue
        action_id = action.get("id", "")
        if not ACTION_RE.match(action_id):
            fail(manifest_path, f"{label}.id is invalid: {action_id!r}")
        if action_id in action_ids:
            fail(manifest_path, f"duplicate action id: {action_id!r}")
        action_ids.add(action_id)
        if not action.get("title"):
            fail(manifest_path, f"{label}.title is required")
        output = action.get("output", "none")
        if output not in OUTPUTS:
            fail(manifest_path, f"{label}.output is invalid: {output!r}")
        for input_type in action.get("input", ["text"]):
            if input_type not in INPUTS:
                fail(manifest_path, f"{label}.input is invalid: {input_type!r}")
        run = action.get("run")
        if not isinstance(run, dict):
            fail(manifest_path, f"{label}.run must be an object")
            continue
        run_type = run.get("type")
        if run_type not in RUN_TYPES:
            fail(manifest_path, f"{label}.run.type is invalid: {run_type!r}")
        if run_type == "javascript":
            entry = run.get("entry")
            if not entry:
                fail(manifest_path, f"{label}.run.entry is required for JavaScript actions")
            elif not (package / entry).is_file():
                fail(manifest_path, f"{label}.run.entry does not exist: {entry!r}")


def validate_javascript(package: Path) -> None:
    node = shutil.which("node")
    if not node:
        return
    for path in sorted(package.rglob("*.js")):
        result = subprocess.run([node, "--check", str(path)], capture_output=True, text=True)
        if result.returncode != 0:
            fail(path, result.stderr.strip() or "JavaScript syntax error")


def main() -> int:
    packages = sorted(EXTENSIONS.glob("**/*.bubbleext"))
    if not packages:
        print("No .bubbleext packages found.", file=sys.stderr)
        return 1
    for package in packages:
        if not package.is_dir():
            continue
        validate_manifest(package)
        validate_javascript(package)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"Validated {len(packages)} extension package(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
