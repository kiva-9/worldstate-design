#!/usr/bin/env python3
"""Render the bundled Motion Lab deterministically to MP4; no network assets.
Dependencies: Python 3, playwright, Chromium, ffmpeg (with libx264).
Example: python scripts/render_motion.py --output motion.mp4 --chromium /usr/bin/chromium
Omit --chromium to use a locally installed Playwright Chromium.
"""
import argparse
import os
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('worldstate-motion.mp4'))
    parser.add_argument('--width', type=int, default=1280)
    parser.add_argument('--fps', type=int, default=24)
    parser.add_argument('--chromium', default=None)
    args = parser.parse_args()
    if args.width < 320 or args.width % 32 or args.fps < 1 or args.fps > 120:
        parser.error('Use width >= 320 divisible by 32, and fps 1–120.')
    height = args.width * 9 // 16
    source = Path(__file__).resolve().parents[1] / 'examples/motion/motion-lab.html'
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_name(output.stem + '.rendering.mp4')
    from playwright.sync_api import sync_playwright
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-vcodec', 'png', '-framerate', str(args.fps), '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'fast', '-movflags', '+faststart', str(temp)]
    proc = None
    try:
        with sync_playwright() as p:
            launch = {'headless': True, 'args': ['--disable-dev-shm-usage', '--disable-gpu']}
            if args.chromium:
                launch['executable_path'] = args.chromium
            # Root-only sandbox bypass for constrained containers; normal users use the default.
            if hasattr(os, 'geteuid') and os.geteuid() == 0:
                launch['args'].append('--no-sandbox')
            browser = p.chromium.launch(**launch)
            page = browser.new_page(viewport={'width':args.width,'height':height},device_scale_factor=1,reduced_motion='no-preference')
            # The example is self-contained, so this also works where file:// is blocked.
            page.set_content(source.read_text(encoding='utf-8'),wait_until='load')
            page.evaluate("document.body.classList.add('export')")
            page.wait_for_function('window.worldstate && document.fonts.status === "loaded"')
            duration = page.evaluate('window.worldstate.duration')
            frames = round(duration*args.fps)
            proc = subprocess.Popen(cmd,stdin=subprocess.PIPE)
            for i in range(frames):
                page.evaluate('(t) => window.worldstate.seek(t)',i/args.fps)
                proc.stdin.write(page.screenshot(type='png',animations='disabled',timeout=15000))
                if i % args.fps == 0:
                    print(f'{i//args.fps:02d}/{duration:.0f} seconds rendered',flush=True)
            proc.stdin.close()
            if proc.wait() != 0:
                raise RuntimeError('ffmpeg failed')
            browser.close()
        temp.replace(output)
        print(f'Wrote {output}',flush=True)
    finally:
        if proc is not None and proc.poll() is None:
            proc.kill(); proc.wait()
        if temp.exists():
            temp.unlink()

if __name__ == '__main__':
    main()
