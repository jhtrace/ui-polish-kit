"""Offline browser checks. Run from the repository root."""
import argparse
import functools
import json
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "skills" / "ui-polish-kit"
SCRIPT = (ROOT / "scripts/measure.js").read_text(encoding="utf-8")


class SilentFiles(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def exercise(page, url, reduce):
    page.goto(url)
    assert page.get_by_role("listitem").count() == 12
    group = page.get_by_role("group", name="Filter notes")
    all_notes = group.get_by_role("button", name="All notes")
    saved = group.get_by_role("button", name="Saved")
    if reduce:
        assert group.evaluate("el => getComputedStyle(el,'::before').transitionDuration") == "0s"
    saved.tap()
    all_notes.tap()
    saved.tap()
    assert page.get_by_role("listitem").count() == 4
    assert saved.get_attribute("aria-pressed") == "true"
    assert all_notes.get_attribute("aria-pressed") == "false"
    page.get_by_role("button", name="Solid bar").tap()
    assert group.evaluate("el => getComputedStyle(el).backdropFilter || 'none'") == "none"
    for _ in range(4):
        page.get_by_role("listitem").first.get_by_role("button").tap()
    assert page.get_by_role("listitem").count() == 0
    assert saved.evaluate("el => el === document.activeElement")
    assert "No saved notes" in page.get_by_role("status").inner_text()
    all_notes.focus()
    page.keyboard.press("Enter")
    assert page.get_by_role("listitem").count() == 12
    assert all_notes.get_attribute("aria-pressed") == "true"
    result = page.evaluate(SCRIPT, {})
    assert result["controls"] == 15 and not result["issues"], result


def catch_regressions(page):
    page.set_content("""<style>body{background:white;margin:0}
      button{width:28px;height:22px;padding:0;border:none}
      p{font:10px/12px sans-serif;color:#aaa}
      </style><p>private-text</p><button></button><button>go</button>
      <input type="text" value="private-field" style="display:block;width:1250px;font-size:12px">
      <a href="/private-url" hidden>hidden</a>""")
    result = page.evaluate(SCRIPT, {})
    rules = {x["rule"] for x in result["issues"]}
    assert result["controls"] == 3
    assert {"small-target", "low-contrast", "small-type", "close-neighbors",
            "check-name", "page-overflow", "mobile-input-zoom"} <= rules, result
    assert "private-" not in json.dumps(result)
    tight = page.evaluate(SCRIPT, {"scope":"p", "minFont":10})
    assert not any(i["rule"] == "small-type" for i in tight["issues"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", default="chromium", choices=["webkit","chromium","firefox"])
    parser.add_argument("--executable")
    args = parser.parse_args()
    handler = functools.partial(SilentFiles, directory=str(ROOT / "assets"))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        url = f"http://127.0.0.1:{server.server_port}/navigation.html"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw:
                browser = getattr(pw, args.engine).launch(executable_path=args.executable)
                for width, height, theme, reduce in [
                    (320,568,"light",False), (390,844,"dark",True),
                    (844,390,"dark",False), (1280,800,"light",True)]:
                    page = browser.new_page(viewport={"width":width,"height":height},
                            has_touch=True,color_scheme=theme,
                            reduced_motion="reduce" if reduce else "no-preference")
                    exercise(page, url, reduce)
                    print(args.engine, width, theme, "OK")
                    page.context.close()
                catch_regressions(browser.new_page(viewport={"width":320,"height":568}))
                browser.close()
            command = [sys.executable, str(ROOT / "scripts/check_web.py"), url,
                       "--strict", "--engine", args.engine, "--ready", "li"]
            if args.executable:
                command += ["--executable", args.executable]
            report = json.loads(subprocess.check_output(command))
            assert len(report) == 4 and all(r["controls"] == 15 for r in report)
            print("Defect fixture, privacy and CLI checks OK")
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    main()
