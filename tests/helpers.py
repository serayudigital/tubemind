"""Shared helpers for the TubeMind test suite. Standard library only."""
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_tool(tool, *args, stdin=None):
    """Run a tool from tools/ and return the completed process."""
    cmd = [sys.executable, os.path.join(REPO, "tools", tool)] + list(args)
    return subprocess.run(cmd, input=stdin, capture_output=True,
                          text=True, cwd=REPO)


def run_json(tool, *args, stdin=None):
    proc = run_tool(tool, *(list(args) + ["--json"]), stdin=stdin)
    return proc, json.loads(proc.stdout)


def write_temp(content, suffix=".txt"):
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def skill_dirs():
    base = os.path.join(REPO, "skills")
    return sorted(d for d in os.listdir(base)
                  if os.path.isdir(os.path.join(base, d)))


def read(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        return f.read()
