#!/usr/bin/env python3
"""Publish the newest ZapfyTizen.wgt on the site. Emil 2026-12-29: site always carries latest.
Usage: update-wgt.py [wgt-path] [--push]
Default source: newest signed build in ~/zapfy-tizen-prio-build/Debug or /tmp/ZapfyTizen.wgt.
Reads version from the package config.xml, copies to downloads/<version>/ZapfyTizen.wgt,
updates every version string in tools/build.py + tools/i18n.json, rebuilds all 15 languages.
With --push: commit + push (used by the hourly nuc watcher). No-op if already latest."""
import os, re, shutil, subprocess, sys, zipfile
SITE = os.path.expanduser("~/zapfy-site")
def ver_of(path):
    with zipfile.ZipFile(path) as z:
        m = re.search(r'<widget[^>]*version="([0-9.]+)"', z.read("config.xml").decode())
    return m.group(1) if m else None
def key(v): return tuple(int(x) for x in v.split("."))
def main():
    push = "--push" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cands = args or [os.path.expanduser("~/zapfy-tizen-prio-build/Debug/zapfy-tizen-prio-build.wgt"), "/tmp/ZapfyTizen.wgt"]
    src = next((c for c in cands if os.path.exists(c)), None)
    if not src: print("no wgt found"); return 1
    ver = ver_of(src)
    if not ver: print("no version in", src); return 1
    dl = os.path.join(SITE, "downloads")
    have = sorted((d for d in os.listdir(dl) if re.fullmatch(r"[0-9.]+", d)), key=key) if os.path.isdir(dl) else []
    cur = have[-1] if have else None
    dest = os.path.join(dl, ver, "ZapfyTizen.wgt")
    if cur and key(ver) < key(cur):
        print(f"site has {cur}, package {ver} older, skip"); return 0
    if cur == ver and os.path.exists(dest) and os.path.getsize(dest) == os.path.getsize(src):
        print(f"already latest {ver}"); return 0
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest)
    for f in ("tools/build.py", "tools/i18n.json"):
        p = os.path.join(SITE, f); s = open(p).read()
        s = re.sub(r"(downloads/)[0-9.]+(/ZapfyTizen\.wgt)", rf"\g<1>{ver}\g<2>", s)
        s = re.sub(r"(ZapfyTizen\.wgt[^\"\n]*\()[0-9.]+", rf"\g<1>{ver}", s)
        open(p, "w").write(s)
    subprocess.run([sys.executable, "tools/build.py"], cwd=SITE, check=True)
    print(f"published {ver} ({os.path.getsize(dest)} bytes) from {src}")
    if push:
        subprocess.run(["git", "add", "-A"], cwd=SITE, check=True)
        r = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=SITE)
        if r.returncode:
            subprocess.run(["git", "commit", "-m", f"Site: ZapfyTizen.wgt {ver} download all 15 languages"], cwd=SITE, check=True)
            subprocess.run(["git", "push"], cwd=SITE, check=True)
            print("pushed")
    return 0
if __name__ == "__main__":
    if "--help" in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(main())
