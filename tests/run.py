#!/usr/bin/env python3
"""Runs the CW Trainer tests against the files in the folder above.

    python3 tests/run.py                 everything (about 20 minutes)
    python3 tests/run.py --quick         the logic tests only (seconds)
    python3 tests/run.py pileup words    only tests whose name contains one of these

Needs Node. The browser tests also need Google Chrome, and:  pip install playwright opencv-python-headless numpy
Everything is copied to a temporary folder first, so the tests never touch your own progress, sync code or data folder.
"""
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ["index.html", "server.py", "sw.js", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "band-noise.m4a", "band-20m.m4a", "qr-reader.js", "voice-emma.bin", "voice-lewis.bin", "voice-heart.bin", "voice-michael.bin"]
LIMIT = 400                                 # seconds for one test
# Gives each new page a made-up station, and the speeds and tone the checks were written for, because a fresh copy of the app has none. Once per tab: Chrome sometimes shows a file an empty storage after a reload, which the app itself sorts out.
STATION = '''from playwright.sync_api import Browser
_c = Browser.new_context
def _nc(self, **k):
    c = _c(self, **k); c.add_init_script("if(!localStorage['cwtrainer.v1']&&window.name!=='seeded'){window.name='seeded';localStorage['cwtrainer.v1']=JSON.stringify({set:{call:'W9XYZ',name:'SAM',state:'OR',qth:'SALEM',section:'OR',cw:20,tone:600,sendWpm:15}})}"); return c
Browser.new_context = _nc
Browser.new_page = lambda self, **k: self.new_context(**k).new_page()
'''
NO_STATION = {"filestore_test", "review3_test", "help_test", "recnoise_test", "gh_test", "padlog_test", "pair_test"}      # these start from an empty app


def run(cmd, cwd):
    """Run one test in its own process group, so a server it started is stopped with it."""
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
    try:
        out, _ = p.communicate(timeout=LIMIT)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        out = (p.communicate()[0] or "") + f"\nstopped after {LIMIT} seconds"
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass
    bad = re.search(r"errors \[[^\]]|^Traceback|stopped after \d+ seconds|^BAD ", out, re.M)
    return p.returncode == 0 and not bad, out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    show = "-v" in sys.argv
    want = lambda name: not args or any(a in name for a in args)
    logic = [t for t in sorted(HERE.glob("*.test.js")) if want(t.name)]
    browser = [] if "--quick" in sys.argv else [t for t in sorted((HERE / "browser").glob("*_test.py")) if want(t.stem)]
    failed = []
    with tempfile.TemporaryDirectory(prefix="cw-tests-") as tmp:
        app = Path(tmp) / "app"
        app.mkdir()
        for f in FILES:
            shutil.copy(HERE.parent / f, app / f)
        for t in logic + browser:
            start = time.time()
            if t.suffix == ".js":
                ok, out = run(["node", str(t)], tmp)
            else:
                src = t.read_text(encoding="utf-8").replace("@APP@", str(app)).replace("@TMP@", tmp)
                work = Path(tmp) / t.name
                work.write_text(("" if t.stem in NO_STATION else STATION) + src, encoding="utf-8")
                ok, out = run([sys.executable, str(work)], tmp)
            print(f"{'ok  ' if ok else 'FAIL'} {t.stem.replace('.test', '')} ({time.time() - start:.0f} s)", flush=True)
            if show or not ok:
                print("     " + "\n     ".join(out.strip().splitlines()[-25:]), flush=True)
            if not ok:
                failed.append(t.stem)
    print(f"\n{len(logic) + len(browser) - len(failed)} passed, {len(failed)} failed" + (": " + ", ".join(failed) if failed else ""))
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
