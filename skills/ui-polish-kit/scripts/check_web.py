"""Measure one existing test page with Playwright. No clicks or file writes."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit


def dimension(value):
    try:
        w, h = map(int, value.lower().split("x"))
        if min(w, h) > 0:
            return {"width": w, "height": h}
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("Use positive WIDTHxHEIGHT, e.g. 390x844")


def audit(args):
    from playwright.sync_api import sync_playwright
    script = Path(__file__).with_name("measure.js").read_text(encoding="utf-8")
    options = dict(scope=args.scope, target=args.target, gap=args.gap, minFont=args.min_font)
    themes = ("light", "dark") if args.theme == "both" else (args.theme,)
    sizes = args.size or [dimension("320x568"), dimension("390x844")]
    with sync_playwright() as pw:
        engine = getattr(pw, args.engine)
        browser = engine.launch(executable_path=args.executable)
        try:
            for size in sizes:
                for theme in themes:
                    page = browser.new_page(
                        viewport=size, color_scheme=theme,
                        reduced_motion="reduce" if args.reduce else "no-preference",
                        has_touch=True)
                    try:
                        result = page.goto(args.url, wait_until="domcontentloaded")
                        if result and not result.ok:
                            raise RuntimeError("HTTP error")
                        page.locator(args.ready or args.scope).first.wait_for(state="visible")
                        page.evaluate("() => document.fonts.ready.then(() => true)")
                        page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(true))))")
                        yield dict(**size, theme=theme, reducedMotion=args.reduce,
                                   engine=args.engine, **page.evaluate(script, options))
                    finally:
                        page.context.close()
        finally:
            browser.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url", help="Local file or authorized HTTP(S) test URL")
    p.add_argument("--engine", choices=["chromium", "webkit", "firefox"], default="chromium")
    p.add_argument("--executable", help="Optional browser binary for this engine")
    p.add_argument("--size", type=dimension, action="append")
    p.add_argument("--theme", choices=["light", "dark", "both"], default="both")
    p.add_argument("--scope", default="body", help="CSS selector of subtree to measure")
    p.add_argument("--ready", help="CSS selector of a visible, loaded UI element")
    p.add_argument("--reduce", action="store_true")
    p.add_argument("--target", type=int, default=48)
    p.add_argument("--min-font", type=int, default=12)
    p.add_argument("--gap", type=int, default=8)
    p.add_argument("--strict", action="store_true", help="Exit 1 if any candidate is reported")
    args = p.parse_args()
    if min(args.target, args.min_font) < 1 or args.gap < 0:
        p.error("Sizes must be positive and the gap must be non-negative")
    if urlsplit(args.url).scheme not in ("http", "https", "file"):
        path = Path(args.url)
        if not path.is_file():
            p.error("Expected an existing file or an HTTP(S) test URL")
        args.url = path.resolve().as_uri()
    try:
        rows = list(audit(args))
    except ImportError:
        p.error("Install Playwright for Python and its browser to use this optional tool")
    except Exception as error:
        # Browser errors can contain page data, paths or URLs.
        p.error(f"{type(error).__name__}: check browser installation, test URL, scope and ready selector")
    print(json.dumps(rows, indent=2))
    return int(args.strict and any(row["issues"] for row in rows))


if __name__ == "__main__":
    sys.exit(main())
