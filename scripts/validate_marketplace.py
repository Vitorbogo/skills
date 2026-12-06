#!/usr/bin/env python3
"""Validate that .claude-plugin/marketplace.json, each plugin.json, and each
SKILL.md agree. Exits 0 and prints PASS, or exits 1 and prints FAIL plus every
problem found."""
import glob
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def frontmatter(path):
    """Top-level `key: value` pairs of a markdown file's frontmatter."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "\t", "-")):
            meta[key.strip()] = value.strip().strip("\"'")
    return meta


def check_plugin(name, entry, plugin_dir, errors):
    plugin_json_path = os.path.join(plugin_dir, ".claude-plugin", "plugin.json")
    if not os.path.isfile(plugin_json_path):
        errors.append(f"{name}: missing {plugin_json_path}")
        return
    with open(plugin_json_path) as f:
        pj = json.load(f)
    if pj.get("name") != name:
        errors.append(f"{name}: plugin.json name '{pj.get('name')}' != marketplace entry '{name}'")
    if pj.get("description") != entry.get("description"):
        errors.append(f"{name}: plugin.json and marketplace.json descriptions differ")

    # A plugin is one root SKILL.md, or several listed under "skills".
    skill_paths = pj.get("skills", ["."])
    for skill in skill_paths:
        skill_md = os.path.normpath(os.path.join(plugin_dir, skill, "SKILL.md"))
        if not os.path.isfile(skill_md):
            errors.append(f"{name}: missing {skill_md}")
            continue
        meta = frontmatter(skill_md)
        expected = name if skill == "." else os.path.basename(os.path.normpath(skill))
        if meta.get("name") != expected:
            errors.append(f"{name}: {skill_md} frontmatter name '{meta.get('name')}' != '{expected}'")
        if not meta.get("description"):
            errors.append(f"{name}: {skill_md} has no description")
        # A single-skill plugin repeats the skill's description in its manifests.
        if skill == "." and meta.get("description") != pj.get("description"):
            errors.append(f"{name}: SKILL.md and plugin.json descriptions differ")

    for agent_md in sorted(glob.glob(os.path.join(plugin_dir, "agents", "*.md"))):
        meta = frontmatter(agent_md)
        if not meta.get("name") or not meta.get("description"):
            errors.append(f"{name}: {agent_md} needs a name and a description")


def main():
    errors = []
    marketplace_path = os.path.join(REPO_ROOT, ".claude-plugin", "marketplace.json")

    if not os.path.isfile(marketplace_path):
        print(f"FAIL: {marketplace_path} does not exist")
        sys.exit(1)

    with open(marketplace_path) as f:
        marketplace = json.load(f)

    plugins = marketplace.get("plugins", [])
    if not plugins:
        errors.append("marketplace.json has no plugins listed")

    seen_names = set()
    listed_dirs = set()
    for entry in plugins:
        name = entry.get("name")
        source = entry.get("source")
        if not name or not source:
            errors.append(f"plugin entry missing name/source: {entry}")
            continue
        if name in seen_names:
            errors.append(f"duplicate plugin name in marketplace.json: {name}")
        seen_names.add(name)

        rel = source[2:] if source.startswith("./") else source
        plugin_dir = os.path.normpath(os.path.join(REPO_ROOT, rel))
        listed_dirs.add(plugin_dir)
        check_plugin(name, entry, plugin_dir, errors)

    for plugin_dir in sorted(glob.glob(os.path.join(REPO_ROOT, "skills", "*", ""))):
        plugin_dir = os.path.normpath(plugin_dir)
        if plugin_dir not in listed_dirs:
            errors.append(f"{plugin_dir} is not listed in marketplace.json")

    if errors:
        print(f"FAIL: {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print(f"PASS: {len(plugins)} plugins validated")
    sys.exit(0)


if __name__ == "__main__":
    main()
