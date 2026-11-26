#!/usr/bin/env python3
"""Audit a WORLDSTATE web, slide, or editorial HTML deliverable with Playwright.

Usage:
  python3 scripts/audit_web.py --target path/to/index.html --out-dir dist/audit --print-pdf
  python3 scripts/audit_web.py --target http://localhost:3000 --widths 1440,390

Checks horizontal overflow, fragment anchors, broken images, page errors,
reduced-motion rendering, optional screenshots, and optional print PDF export.
Does not certify full WCAG conformance, touch hardware, or every browser.
"""
import argparse
import os
import shutil
import sys
from pathlib import Path
from playwright.sync_api import Error as PlaywrightError, sync_playwright

VIEWPORT_HEIGHTS = {
    1440: 900,
    1280: 720,
    1024: 768,
    768: 1024,
    390: 844,
    320: 740,
}


def find_chromium(explicit: str | None, playwright) -> str | None:
    """Return an explicit, Playwright-cached, or system Chromium executable path."""
    if explicit:
        return explicit
    try:
        bundled = Path(playwright.chromium.executable_path)
        if bundled.is_file():
            return str(bundled)
        cache_roots = [bundled.parents[2]]
    except Exception:
        cache_roots = []

    cache_roots.extend([
        Path.home() / "Library/Caches/ms-playwright",
        Path.home() / ".cache/ms-playwright",
    ])
    seen: set[Path] = set()
    for root in cache_roots:
        if not root.is_dir() or root in seen:
            continue
        seen.add(root)
        for prefix, rels in [
            (
                "chromium_headless_shell-",
                [
                    "chrome-headless-shell-mac-arm64/chrome-headless-shell",
                    "chrome-headless-shell-mac-x64/chrome-headless-shell",
                    "chrome-headless-shell-linux/chrome-headless-shell",
                ],
            ),
            (
                "chromium-",
                [
                    "chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
                    "chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
                    "chrome-linux/chrome",
                ],
            ),
        ]:
            candidates = sorted(root.glob(f"{prefix}*"), reverse=True)
            for folder in candidates:
                for rel in rels:
                    exe = folder / rel
                    if exe.is_file():
                        return str(exe)

    for sys_path in [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]:
        if Path(sys_path).is_file():
            return sys_path

    for binary in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        resolved = shutil.which(binary)
        if resolved:
            return resolved
    return None


def launch_browser(playwright, explicit_chromium: str | None):
    """Launch headless Chromium with explicit, cached, or system fallback."""
    launch: dict = {
        "headless": True,
        "args": ["--disable-dev-shm-usage", "--disable-gpu"],
    }
    exe = find_chromium(explicit_chromium, playwright)
    if exe:
        launch["executable_path"] = exe
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        launch["args"].append("--no-sandbox")
    return playwright.chromium.launch(**launch)


def load_target(page, target: str) -> None:
    """Load an HTTP(S) URL or local HTML file (falling back to set_content if file:// is blocked)."""
    if target.startswith(("http://", "https://")):
        page.goto(target, wait_until="load")
    else:
        path = Path(target).resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Target file not found: {path}")
        try:
            page.goto(path.as_uri(), wait_until="load")
        except PlaywrightError:
            page.set_content(path.read_text(encoding="utf-8"), wait_until="load")
    page.wait_for_function('document.fonts.status === "loaded"')


def inspect_page(page) -> dict:
    """Inspect layout overflow, anchors, images, headings, and accessible names."""
    return page.evaluate(
        """() => {
            const clientWidth = document.documentElement.clientWidth;
            const scrollWidth = document.documentElement.scrollWidth;
            const overflowing = [];
            if (scrollWidth > clientWidth) {
                for (const el of document.querySelectorAll('body *')) {
                    const rect = el.getBoundingClientRect();
                    if (rect.width === 0 && rect.height === 0) continue;
                    if (rect.right > clientWidth + 0.5 || rect.left < -0.5) {
                        const tag = el.tagName.toLowerCase();
                        const id = el.id ? '#' + el.id : '';
                        const cls = typeof el.className === 'string' && el.className.trim()
                            ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.')
                            : '';
                        overflowing.push(`${tag}${id}${cls} (left=${rect.left.toFixed(1)}, right=${rect.right.toFixed(1)}, vw=${clientWidth})`);
                        if (overflowing.length >= 5) break;
                    }
                }
            }

            const brokenAnchors = [];
            for (const a of document.querySelectorAll('a[href^="#"]')) {
                const href = a.getAttribute('href');
                if (!href || href === '#') continue;
                const targetId = decodeURIComponent(href.slice(1));
                if (!document.getElementById(targetId) && !document.querySelector(`[name="${CSS.escape(targetId)}"]`)) {
                    brokenAnchors.push(href);
                }
            }

            const brokenImages = [];
            const missingAlt = [];
            for (const img of document.querySelectorAll('img')) {
                if (!img.complete || img.naturalWidth === 0) {
                    brokenImages.push(img.getAttribute('src') || '(no src)');
                }
                if (!img.hasAttribute('alt')) {
                    missingAlt.push(img.getAttribute('src') || '(no src)');
                }
            }

            const unnamedControls = [];
            for (const el of document.querySelectorAll('button, a[href]')) {
                const style = getComputedStyle(el);
                if (style.display === 'none' || style.visibility === 'hidden') continue;
                const text = (el.innerText || el.textContent || '').trim();
                const ariaLabel = (el.getAttribute('aria-label') || '').trim();
                const labelledBy = (el.getAttribute('aria-labelledby') || '').trim();
                const title = (el.getAttribute('title') || '').trim();
                const imgAlt = [...el.querySelectorAll('img[alt]')].some((i) => (i.getAttribute('alt') || '').trim().length > 0);
                if (!text && !ariaLabel && !labelledBy && !title && !imgAlt) {
                    unnamedControls.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''));
                }
            }

            return {
                scrollWidth,
                clientWidth,
                overflowing,
                brokenAnchors,
                brokenImages,
                missingAlt,
                unnamedControls,
                hasTitle: Boolean(document.title && document.title.trim()),
                hasH1: Boolean(document.querySelector('h1')),
            };
        }"""
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="Local HTML file path or http(s) URL")
    parser.add_argument("--widths", default="1440,768,390,320", help="Comma-separated CSS widths")
    parser.add_argument("--out-dir", type=Path, default=None, help="Directory for screenshots/PDF")
    parser.add_argument("--print-pdf", action="store_true", help="Export print PDF via Chromium")
    parser.add_argument("--chromium", default=None, help="Explicit Chromium/Chrome executable path")
    args = parser.parse_args()

    widths = [int(w.strip()) for w in args.widths.split(",") if w.strip()]
    if not widths:
        parser.error("Provide at least one positive integer width.")

    if args.out_dir:
        args.out_dir.mkdir(parents=True, exist_ok=True)

    failures: list[str] = []
    warnings: set[str] = set()

    with sync_playwright() as p:
        browser = launch_browser(p, args.chromium)

        for width in widths:
            height = VIEWPORT_HEIGHTS.get(width, 900)
            page = browser.new_page(
                viewport={"width": width, "height": height},
                device_scale_factor=1,
                reduced_motion="no-preference",
            )
            errors: list[str] = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            load_target(page, args.target)
            res = inspect_page(page)

            if args.out_dir:
                page.screenshot(path=str(args.out_dir / f"audit_{width}px.png"), full_page=True)
            page.close()

            vp_fails: list[str] = []
            if errors:
                vp_fails.append(f"page errors: {errors}")
            if res["scrollWidth"] > res["clientWidth"]:
                vp_fails.append(
                    f"horizontal overflow {res['scrollWidth']} > {res['clientWidth']}: {res['overflowing']}"
                )
            if res["brokenAnchors"]:
                vp_fails.append(f"broken anchors: {res['brokenAnchors']}")
            if res["brokenImages"]:
                vp_fails.append(f"broken images: {res['brokenImages']}")

            if not res["hasTitle"]:
                warnings.add("missing non-empty <title>")
            if not res["hasH1"]:
                warnings.add("missing <h1> heading")
            if res["missingAlt"]:
                warnings.add(f"images missing alt attribute: {res['missingAlt']}")
            if res["unnamedControls"]:
                warnings.add(f"interactive controls missing accessible name: {res['unnamedControls'][:5]}")

            if vp_fails:
                failures.append(f"[{width}px] " + "; ".join(vp_fails))
                print(f"FAIL [{width}px]: " + "; ".join(vp_fails))
            else:
                print(f"PASS [{width}px]: no overflow ({res['scrollWidth']}px), anchors/images/errors OK")

        # Reduced-motion pass at desktop width
        desktop_w = widths[0]
        rm_page = browser.new_page(
            viewport={"width": desktop_w, "height": VIEWPORT_HEIGHTS.get(desktop_w, 900)},
            device_scale_factor=1,
            reduced_motion="reduce",
        )
        rm_errors: list[str] = []
        rm_page.on("pageerror", lambda err: rm_errors.append(str(err)))
        load_target(rm_page, args.target)
        rm_res = inspect_page(rm_page)
        if args.out_dir:
            rm_page.screenshot(path=str(args.out_dir / "audit_reduced_motion.png"), full_page=True)
        rm_page.close()

        if rm_errors or rm_res["scrollWidth"] > rm_res["clientWidth"]:
            msg = f"reduced-motion [{desktop_w}px] errors={rm_errors} overflow={rm_res['scrollWidth']}>{rm_res['clientWidth']}"
            failures.append(msg)
            print(f"FAIL: {msg}")
        else:
            print(f"PASS [reduced-motion {desktop_w}px]: no overflow, 0 page errors")

        # Optional print PDF pass
        if args.print_pdf:
            pdf_dir = args.out_dir if args.out_dir else Path(".")
            pdf_path = pdf_dir / "audit_print.pdf"
            pdf_page = browser.new_page(
                viewport={"width": 1280, "height": 900},
                device_scale_factor=1,
                reduced_motion="reduce",
            )
            load_target(pdf_page, args.target)
            pdf_page.pdf(path=str(pdf_path), print_background=True, prefer_css_page_size=True)
            pdf_page.close()
            print(f"PASS [print-pdf]: wrote {pdf_path} ({pdf_path.stat().st_size} bytes)")

        browser.close()

    for w in sorted(warnings):
        print(f"WARN: {w}")

    if failures:
        print(f"AUDIT FAILED ({len(failures)} issue(s))", file=sys.stderr)
        return 1
    print("AUDIT PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
