#!/usr/bin/env python3
"""Does a set of changed files change the image built by the Dockerfile?

  image-inputs-changed.py < changed-files.txt     prints "true" or "false"

A file changes the image if it is part of the build context (not excluded by
.dockerignore) or shapes the build itself (Dockerfile, .dockerignore, the
image workflow). .dockerignore rules as Docker applies them: patterns are
relative to the context root, the last matching pattern wins, "!" re-includes,
"*" and "?" stay within one path segment, "**" crosses segments, and a
pattern that matches a directory excludes everything under it.
"""
import re
import sys

ALWAYS = {"Dockerfile", ".dockerignore", ".github/workflows/image.yml"}


def to_regex(pattern):
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**", i):
            out += ".*"
            i += 2
            if pattern.startswith("/", i):
                i += 1
                out += "(?:/)?"
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif pattern[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    # A matching directory excludes everything below it
    return re.compile("^" + out + "(?:/.*)?$")


def rules(path=".dockerignore"):
    out = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        negate = line.startswith("!")
        pattern = line[1:] if negate else line
        pattern = pattern.strip("/")
        if pattern:
            out.append((negate, to_regex(pattern)))
    return out


def in_context(path, rs):
    excluded = False
    for negate, rx in rs:
        if rx.match(path):
            excluded = not negate
    return not excluded


def main():
    rs = rules()
    changed = [line.strip() for line in sys.stdin if line.strip()]
    relevant = [p for p in changed if p in ALWAYS or in_context(p, rs)]
    for p in relevant:
        print(f"image input changed: {p}", file=sys.stderr)
    print("true" if relevant else "false")


if __name__ == "__main__":
    main()
