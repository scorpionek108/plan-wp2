#!/usr/bin/env python3
"""Zamienia ostatnio wgrany ręcznie PDF (folder wgraj-pdf/) na data/plan.json."""
import hashlib
import pathlib
import shutil
import subprocess
import sys

import parse_plan

DIR = pathlib.Path("wgraj-pdf")
DATA = pathlib.Path("data")


def commit_time(p):
    out = subprocess.run(["git", "log", "-1", "--format=%ct", "--", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return (int(out) if out else 0, p.name)


pdfs = sorted(DIR.glob("*.pdf"), key=commit_time)
if not pdfs:
    sys.exit("Brak plików PDF w folderze wgraj-pdf/")
newest = pdfs[-1]
print("Używam ostatnio wgranego pliku:", newest.name)
DATA.mkdir(exist_ok=True)
shutil.copy(newest, DATA / "plan.pdf")
parse_plan.main(DATA / "plan.pdf", DATA / "plan.json")
(DATA / "plan.sha256").write_text(hashlib.sha256(newest.read_bytes()).hexdigest())
