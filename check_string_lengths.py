#!/usr/bin/env python3
"""Recursively check every string value in a JSON file and report any
string longer than a maximum length (default 255 characters)."""
import json
import sys

MAX_LEN = 255


def walk(node, path, findings):
    if isinstance(node, dict):
        for key, value in node.items():
            walk(value, f"{path}.{key}", findings)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            walk(value, f"{path}[{index}]", findings)
    elif isinstance(node, str):
        if len(node) > MAX_LEN:
            findings.append((path, len(node), node[:100]))


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "training.json"
    with open(filename, encoding="utf-8") as handle:
        data = json.load(handle)

    findings = []
    walk(data, "$", findings)

    if not findings:
        print(f"OK: no strings exceed {MAX_LEN} characters in {filename}.")
        return 0

    print(f"Found {len(findings)} string(s) exceeding {MAX_LEN} characters in {filename}:\n")
    for path, length, preview in findings:
        print(f"  PATH:   {path}")
        print(f"  LENGTH: {length}")
        print(f"  FIRST 100 CHARS: {preview!r}")
        print()
    return 1


if __name__ == "__main__":
    sys.exit(main())
