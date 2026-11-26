#!/usr/bin/env python3
"""Smoke-test the self-contained Web, Motion, Editorial, and Slides examples with Playwright.

Run: python3 scripts/check_examples.py [--chromium /path/to/chromium]
Does not certify full accessibility, Safari/Firefox, or every Agent client.
"""
import argparse
import hashlib
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_web import launch_browser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium', default=None)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    web = (root / 'examples/web/atlas.html').read_text(encoding='utf-8')
    motion = (root / 'examples/motion/motion-lab.html').read_text(encoding='utf-8')
    editorial = (root / 'examples/editorial/field-manual.html').read_text(encoding='utf-8')
    slides = (root / 'examples/slides/deck-preview.html').read_text(encoding='utf-8')

    with sync_playwright() as p:
        browser = launch_browser(p, args.chromium)

        for width, height in [(1440, 1000), (768, 1024), (390, 844), (320, 740)]:
            page = browser.new_page(
                viewport={'width': width, 'height': height},
                device_scale_factor=1,
                reduced_motion='no-preference',
            )
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))

            # Web Atlas
            page.set_content(web, wait_until='load')
            assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth'), ('Web overflow', width)
            assert page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].every(a => !!document.querySelector(a.hash))"), ('Web anchors', width)

            # Motion Lab
            page.set_content(motion, wait_until='load')
            page.wait_for_function('window.worldstate && document.fonts.status === "loaded"')
            assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth'), ('Motion overflow', width)
            page.locator('[data-time="7.5"]').click()
            assert page.locator('#time').inner_text() == '7.50 / 12s'
            assert page.locator('[data-time="7.5"]').get_attribute('aria-pressed') == 'true'

            # Editorial Field Manual
            page.set_content(editorial, wait_until='load')
            page.wait_for_function('document.fonts.status === "loaded"')
            assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth'), ('Editorial overflow', width)
            assert page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].every(a => !!document.querySelector(a.hash))"), ('Editorial anchors', width)
            assert page.locator('#printBtn').count() == 1
            assert '@page' in editorial and '@media print' in editorial

            # Slides Deck Preview
            page.set_content(slides, wait_until='load')
            page.wait_for_function('window.worldstateDeck && document.fonts.status === "loaded"')
            assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth'), ('Slides overflow', width)

            assert not errors, errors
            page.close()
            print(f'PASS: all 4 examples layout, anchors, and controls at {width}px')

        # Motion Lab deterministic export frame check
        page = browser.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1, reduced_motion='no-preference')
        page.set_content(motion, wait_until='load')
        page.wait_for_function('document.fonts.status === "loaded"')
        page.evaluate("document.body.classList.add('export')")

        def snapshot(t):
            page.evaluate('(t) => window.worldstate.seek(t)', t)
            return hashlib.sha256(page.screenshot()).hexdigest()

        first = snapshot(7.5)
        snapshot(10.5)
        assert snapshot(7.5) == first, 'Repeated seek changed same keyframe'
        page.close()

        # Motion Lab play/pause, interruption & reduced-motion check
        page = browser.new_page(viewport={'width': 1000, 'height': 800}, reduced_motion='no-preference')
        page.set_content(motion, wait_until='load')
        page.locator('#play').click()
        page.wait_for_timeout(350)
        page.locator('#play').click()
        t = page.locator('#time').inner_text()
        page.wait_for_timeout(150)
        assert t == page.locator('#time').inner_text() and t != '0.00 / 12s'
        page.locator('#play').click()
        page.locator('[data-time="10.5"]').click()
        assert page.locator('#play').inner_text() == 'Play' and page.locator('#time').inner_text() == '10.50 / 12s'
        page.emulate_media(reduced_motion='reduce')
        page.wait_for_function('document.querySelector("#play").disabled')
        page.locator('[data-time="4.5"]').click()
        assert page.locator('#time').inner_text() == '4.50 / 12s' and page.locator('#scrub').input_value() == '4.5'
        page.close()

        # Slides Deck navigation, keyboard shortcuts, speaker notes & reduced-motion check
        page = browser.new_page(viewport={'width': 1280, 'height': 860}, reduced_motion='no-preference')
        page.set_content(slides, wait_until='load')
        page.wait_for_function('window.worldstateDeck && document.fonts.status === "loaded"')
        assert page.locator('#slideCounter').inner_text() == '1 / 4'
        page.locator('#next').click()
        assert page.locator('#slideCounter').inner_text() == '2 / 4'
        page.locator('#prev').click()
        assert page.locator('#slideCounter').inner_text() == '1 / 4'
        page.locator('[data-slide="2"]').click()
        assert page.locator('#slideCounter').inner_text() == '3 / 4'
        assert page.locator('[data-slide="2"]').get_attribute('aria-current') == 'step'
        page.keyboard.press('ArrowRight')
        assert page.locator('#slideCounter').inner_text() == '4 / 4'
        page.locator('#toggleNotes').click()
        assert page.locator('#speakerNotes').is_visible()
        page.emulate_media(reduced_motion='reduce')
        page.locator('[data-slide="0"]').click()
        assert page.locator('#slideCounter').inner_text() == '1 / 4'
        page.close()

        browser.close()
        print('PASS: deterministic motion, interruption, slides controls, and reduced motion')


if __name__ == '__main__':
    main()
