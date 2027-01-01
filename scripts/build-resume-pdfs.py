#!/usr/bin/env python3
"""Print every tailored resume in _site to assets/resumes/ and enforce its page limit.

Run from the repository root after `jekyll build`. Uses the standard library and Chrome only.
Set CHROME to the browser path if it is not found.
"""
import concurrent.futures, functools, http.server, os, pathlib, re, shutil, subprocess, sys, tempfile, threading

SITE, OUT = pathlib.Path("_site"), pathlib.Path("assets/resumes")


def find_chrome():
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    for c in (os.environ.get("CHROME"), "google-chrome", "chromium", "chromium-browser", mac):
        if c and (shutil.which(c) or os.path.exists(c)):
            return c
    sys.exit("Chrome not found. Set CHROME to its path.")


def page_limits():
    """Read id and max_pages from the `resumes` list (avoids a YAML dependency)."""
    block = pathlib.Path("_data/resume.yml").read_text("utf-8").split("\nresumes:\n")[1]
    block = re.split(r"\n(?=\w+:)", block)[0]
    return {i: int(n) for i, n in re.findall(r"^- id: (\S+)\n(?:  .*\n)*?  max_pages: (\d+)", block, re.M)}


def without_dates(data):
    return re.sub(rb"/(CreationDate|ModDate) \(.*?\)", b"", data)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    chrome, limits = find_chrome(), page_limits()
    pages = {p.parent.name for p in (SITE / "resume").glob("*/index.html")}
    if not limits or pages != set(limits):
        sys.exit(f"Pages and data do not match: {sorted(pages ^ set(limits))}")
    OUT.mkdir(parents=True, exist_ok=True)
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    too_long = []
    with tempfile.TemporaryDirectory() as tmp:
        def render(rid):
            new = pathlib.Path(tmp, f"{rid}.pdf")
            subprocess.run(
                [chrome, "--headless", "--disable-gpu", "--no-sandbox", f"--user-data-dir={tmp}/{rid}",
                 "--no-pdf-header-footer", f"--print-to-pdf={new}",
                 f"http://127.0.0.1:{server.server_port}/resume/{rid}/"],
                check=True, timeout=120, stderr=subprocess.DEVNULL)
            return new.read_bytes()

        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results = dict(zip(limits, pool.map(render, limits)))
    for rid, data in results.items():
        count = len(re.findall(rb"/Type\s*/Page\b", data))
        print(f"{rid:<12}{count} of {limits[rid]} page(s)")
        if not 0 < count <= limits[rid]:
            too_long.append(rid)
        final = OUT / f"mark-eschbach-{rid}.pdf"
        if not final.exists() or without_dates(final.read_bytes()) != without_dates(data):
            final.write_bytes(data)
    if too_long:
        sys.exit("Over the page limit: " + ", ".join(too_long))


if __name__ == "__main__":
    main()
