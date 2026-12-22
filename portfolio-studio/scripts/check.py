#!/usr/bin/env python3
"""Check a one-page portfolio against the CV it came from. Python 3.8+, no packages.

python check.py index.html --cv cv.txt --shots shots
Exit code 1 if there are errors. Warnings need a human decision.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser
from pathlib import Path

DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
PRIVATE = {
    "birth date": r"date de naissance|né[e]? le|born on|date of birth|تاريخ الازدياد|تاريخ الميلاد|مزداد",
    "ID number": r"\bCIN\b|\bCNIE\b|carte nationale|البطاقة الوطنية|رقم البطاقة",
    "marital status": r"célibataire|marié[e]?\b|situation familiale|marital status|الحالة العائلية|عازب|متزوج",
}
PLACEHOLDER = r"(?i:lorem ipsum|your name|votre nom|example\.com)|\bTODO\b|\[[A-Z][A-Za-z ]{2,}\]|href=[\"']#[\"']"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.skip, self.urls, self.attrs, self.metas = [], 0, [], {}, set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("style", "script"):
            self.skip += 1
        if tag == "html":
            self.attrs = a
        if tag == "meta":
            self.metas.add((a.get("name") or a.get("property") or "").lower())
        if tag in ("script", "img", "iframe", "video", "source") and a.get("src"):
            self.urls.append(a["src"])
        if tag == "link" and "stylesheet" in (a.get("rel") or ""):
            self.urls.append(a.get("href") or "")

    def handle_endtag(self, tag):
        if tag in ("style", "script") and self.skip:
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip:
            self.text.append(d)


def browser():
    for n in ("chrome", "google-chrome", "chromium", "chromium-browser", "msedge", "microsoft-edge"):
        if shutil.which(n):
            return shutil.which(n)
    roots = [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    c = [os.path.join(r, p) for r in roots if r for p in
         (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")]
    c += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
          "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    return next((p for p in c if os.path.exists(p)), None)


def overflow(page):
    """Pixels the page sticks out sideways on a 360 px phone, or None if it cannot be measured."""
    exe = browser()
    if not exe:
        return None
    t = tempfile.mkdtemp()
    f = Path(t) / "probe.html"
    f.write_text('<body><iframe id="f" src="%s" style="border:0;width:360px;height:800px"></iframe><script>'
                 'onload=()=>setTimeout(()=>{let r="NA";try{r=document.getElementById("f").contentDocument.documentElement.scrollWidth-360}'
                 'catch(e){}document.body.append("OVERFLOW="+r+";")},1500)</script>' % page.as_uri(), encoding="utf-8")
    try:
        r = subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-first-run", "--allow-file-access-from-files",
                            "--user-data-dir=" + os.path.join(t, "p"), "--virtual-time-budget=6000", "--dump-dom", f.as_uri()],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=90)
        m = re.search(r"OVERFLOW=(-?\d+);", r.stdout.decode("utf-8", "ignore"))
        return int(m.group(1)) if m else None
    finally:
        shutil.rmtree(t, ignore_errors=True)


def shots(page, out):
    exe = browser()
    if not exe:
        print("NOTE   no Chrome or Edge found, screenshots skipped")
        return
    out.mkdir(parents=True, exist_ok=True)
    # Headless windows cannot be narrower than about 500 px, so the phone view is an iframe.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) else tempfile.TemporaryDirectory() as t:
        frame = Path(t) / "phone.html"
        frame.write_text('<body style="margin:0;background:#888"><iframe src="%s" style="border:0;width:360px;height:3200px;display:block;margin:auto"></iframe>'
                         % page.as_uri(), encoding="utf-8")
        for name, url, size in (("desktop", page.as_uri(), "1280,800"), ("desktop-full", page.as_uri(), "1280,3600"),
                                ("phone", frame.as_uri(), "520,3200")):
            f = out / (name + ".png")
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                            "--allow-file-access-from-files", "--force-prefers-reduced-motion",
                            "--user-data-dir=" + os.path.join(t, name), "--window-size=" + size,
                            "--virtual-time-budget=5000", "--screenshot=" + str(f), url],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
            print("SHOT   %s" % f if f.exists() else "NOTE   %s screenshot failed" % name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--cv", help="the CV as plain text")
    ap.add_argument("--shots", help="folder for screenshots")
    a = ap.parse_args()
    path = Path(a.page).resolve()
    html = path.read_text(encoding="utf-8")
    p = Page()
    p.feed(html)
    text = " ".join(p.text).translate(DIGITS)
    errors, warns = [], []

    for u in p.urls:
        if not u.startswith("data:") and "fonts.googleapis.com" not in u:
            errors.append("outside file, the page breaks without it: " + u[:80])
    for m in sorted(set(re.findall(PLACEHOLDER, html))):
        errors.append("placeholder left in: " + m)
    for label, rx in PRIVATE.items():
        if re.search(rx, text, re.I):
            errors.append("private detail on a public page: " + label)
    if not p.attrs.get("lang"):
        errors.append("<html> has no lang")
    arabic, latin = len(re.findall(r"[\u0600-\u06ff]", text)), len(re.findall(r"[A-Za-z]", text))
    if arabic > latin and p.attrs.get("dir") != "rtl":
        errors.append('Arabic page without dir="rtl"')
    for need in ("viewport", "description", "og:title"):
        if need not in p.metas:
            errors.append("missing meta " + need)
    if not re.search(r"mailto:|tel:|wa\.me/", html):
        errors.append("no way to contact the person")
    if "prefers-reduced-motion" not in html and re.search(r"animation|transition", html):
        warns.append("motion without a prefers-reduced-motion rule")

    if a.cv:
        cv = Path(a.cv).read_text(encoding="utf-8").translate(DIGITS)
        cv_numbers = set(re.findall(r"\d+", cv))
        cv_digits = re.sub(r"\D", "", cv)
        for n in sorted(set(re.findall(r"\d+", text)), key=int):
            if n not in cv_numbers and n.lstrip("0") not in {c.lstrip("0") for c in cv_numbers} and not (len(n) > 3 and n in cv_digits):
                warns.append("number not in the CV: " + n)
        for e in sorted(set(re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}", html))):
            if e.lower() not in cv.lower():
                errors.append("email not in the CV: " + e)
        for t in sorted(set(re.findall(r"(?:tel:|wa\.me/)\+?(\d+)", html))):
            if t[-9:] not in cv_digits:
                errors.append("phone not in the CV: " + t)
    else:
        warns.append("no --cv given, facts were not compared")

    wide = overflow(path)
    if wide is None:
        warns.append("phone width could not be measured, check it by eye")
    elif wide > 0:
        errors.append("page is %d px too wide on a phone" % wide)

    for e in errors:
        print("ERROR  " + e)
    for w in warns:
        print("WARN   " + w)
    if a.shots:
        shots(path, Path(a.shots).resolve())
    print("%d errors, %d warnings" % (len(errors), len(warns)))
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
