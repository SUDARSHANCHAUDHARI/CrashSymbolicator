#!/usr/bin/env python3
"""
crash_symbolicator.py — CrashSymbolicator (SudarshanTechLabs)   [UNVERIFIED — test on your Mac]

De-obfuscates an R8/ProGuard stack trace using a mapping.txt (or one archived by MappingVault),
via Android's `retrace` tool. Stdlib only.

Usage:
  python3 crash_symbolicator.py mapping.txt crash.txt
  pbpaste | python3 crash_symbolicator.py mapping.txt          # stack trace on stdin
  python3 crash_symbolicator.py --about
"""
import re
import sys
import shutil
import argparse
import subprocess
from pathlib import Path

ABOUT = ("\n  CrashSymbolicator v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")

# Crash text comes from devices/users: drop terminal control sequences (ESC, OSC, BEL...) before printing.
_CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")


def clean(text):
    return _CTRL.sub("", text)


def find_retrace():
    r = shutil.which("retrace")
    if r:
        return [r]
    # common Android SDK locations (cmdline-tools is the modern home for retrace)
    import os
    bases = [Path.home() / "Library/Android/sdk"]
    if os.environ.get("ANDROID_HOME"):
        bases.append(Path(os.environ["ANDROID_HOME"]))
    for base in bases:
        for pat in ("cmdline-tools/*/bin/retrace", "cmdline-tools/latest/bin/retrace", "tools/**/retrace*"):
            for p in base.glob(pat):
                if p.is_file():
                    return [str(p)]
    return None


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="CrashSymbolicator — retrace R8/ProGuard traces")
    ap.add_argument("mapping")
    ap.add_argument("stacktrace", nargs="?", help="file; omit to read stdin")
    a = ap.parse_args()
    mapping = Path(a.mapping).resolve()  # absolute, so retrace never reads it as an option
    if not mapping.is_file():
        print(f"mapping not found: {clean(str(mapping))}", file=sys.stderr); sys.exit(1)

    if a.stacktrace:
        st = Path(a.stacktrace)
        if not st.is_file():
            print(f"stack trace not found: {clean(str(st))}", file=sys.stderr); sys.exit(1)
        trace = st.read_text(errors="replace")
    else:
        trace = sys.stdin.read()
    rt = find_retrace()
    if not rt:
        print("retrace not found (Android SDK cmdline-tools). Install it, or use R8:")
        print("  java -jar r8.jar retrace --mapping mapping.txt crash.txt")
        sys.exit(1)
    r = subprocess.run(rt + [str(mapping)], input=trace, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"retrace failed: {clean(r.stderr.strip())}", file=sys.stderr); sys.exit(1)
    print(clean(r.stdout))


if __name__ == "__main__":
    main()
