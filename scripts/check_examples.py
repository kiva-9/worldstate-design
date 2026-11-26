#!/usr/bin/env python3
"""Smoke-test the self-contained Web and Motion examples with Playwright.
Run: python scripts/check_examples.py [--chromium /path/to/chromium]
Does not certify accessibility, every browser or every Agent client.
"""
import argparse
import hashlib
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium', default=None)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    web = (root/'examples/web/atlas.html').read_text(encoding='utf-8')
    motion = (root/'examples/motion/motion-lab.html').read_text(encoding='utf-8')
    with sync_playwright() as p:
        launch = {'headless': True, 'args': ['--disable-dev-shm-usage', '--disable-gpu']}
        if args.chromium:
            launch['executable_path'] = args.chromium
        if hasattr(os, 'geteuid') and os.geteuid() == 0:
            launch['args'].append('--no-sandbox')
        browser = p.chromium.launch(**launch)
        for width, height in [(1440, 1000), (768, 1024), (390, 844), (320, 740)]:
            page = browser.new_page(viewport={'width':width, 'height':height},device_scale_factor=1, reduced_motion='no-preference')
            errors=[]
            page.on('pageerror',lambda error: errors.append(str(error)))
            page.set_content(web, wait_until='load')
            assert page.evaluate('document.documentElement.scrollWidth===document.documentElement.clientWidth'), ('Web overflow', width)
            assert page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].every(a=>!!document.querySelector(a.hash))"), ('Web anchors',width)
            page.set_content(motion, wait_until='load')
            page.wait_for_function('window.worldstate && document.fonts.status === "loaded"')
            assert page.evaluate('document.documentElement.scrollWidth===document.documentElement.clientWidth'), ('Motion overflow',width)
            page.locator('[data-time="7.5"]').click()
            assert page.locator('#time').inner_text()=='7.50 / 12s'
            assert page.locator('[data-time="7.5"]').get_attribute('aria-pressed')=='true'
            assert not errors, errors
            page.close()
            print(f'PASS: Web + Motion layout at {width}px; anchors and scene navigation')
        page=browser.new_page(viewport={'width':1280,'height':720}, device_scale_factor=1, reduced_motion='no-preference')
        page.set_content(motion,wait_until='load')
        page.wait_for_function('document.fonts.status === "loaded"')
        page.evaluate("document.body.classList.add('export')")
        def snapshot(t):
            page.evaluate('(t)=>window.worldstate.seek(t)',t)
            return hashlib.sha256(page.screenshot()).hexdigest()
        first=snapshot(7.5)
        snapshot(10.5)
        assert snapshot(7.5)==first, 'Repeated seek changed same keyframe'
        page.close()
        page=browser.new_page(viewport={'width':1000,'height':800},reduced_motion='no-preference')
        page.set_content(motion,wait_until='load')
        page.locator('#play').click()
        page.wait_for_timeout(350)
        page.locator('#play').click()
        t=page.locator('#time').inner_text()
        page.wait_for_timeout(150)
        assert t==page.locator('#time').inner_text() and t!='0.00 / 12s'
        page.locator('#play').click()
        page.locator('[data-time="10.5"]').click()
        assert page.locator('#play').inner_text()=='播放' and page.locator('#time').inner_text()=='10.50 / 12s'
        page.emulate_media(reduced_motion='reduce')
        page.wait_for_function('document.querySelector("#play").disabled')
        page.locator('[data-time="4.5"]').click()
        assert page.locator('#time').inner_text()=='4.50 / 12s' and page.locator('#scrub').input_value()=='4.5'
        page.close()
        browser.close()
        print('PASS: deterministic keyframe, play/pause, interruption and reduced motion')

if __name__ == '__main__':
    main()
