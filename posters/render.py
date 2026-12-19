#!/usr/bin/env python3
"""Render the posters to PNG: render.py [subject...] (all subjects by default)."""
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
CHROMIUM = '/usr/bin/chromium'
FORMATS = {'portrait': (1080, 1350), 'landscape': (1200, 630)}


# Run in the page: what does not fit is reported in the dumped document
CHECK = """<script>addEventListener('load', async () => {
await document.fonts.ready;
const bad = [], body = document.body.getBoundingClientRect();
for (const f of document.fonts) if (f.status === 'error') bad.push('font ' + f.family);
for (const i of document.images) if (!i.naturalWidth) bad.push('image ' + i.src);
const text = e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); };
const all = [...document.querySelectorAll('.brand,h1,.tagline,.facts>div,td,th,.titlebar,.button,.count,.card .txt,.act')]
  .filter(e => e.offsetWidth);
const hit = (a, b) => a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1;
for (const e of all) {
  const r = text(e);
  if (r.left < 0 || r.top < 0 || r.right > body.right || r.bottom > body.bottom) bad.push('outside: ' + e.textContent);
  if (e.scrollWidth > e.clientWidth + 1) bad.push('overflow: ' + e.textContent);
}
const blocks = [...document.querySelectorAll('.brand,h1,.tagline,.facts')].map(e => [e.className || e.tagName, text(e)]);
for (const e of document.querySelectorAll('.laptop,.phone,.biscuit')) {
  const r = e.getBoundingClientRect(), clip = e.closest('.phones')?.getBoundingClientRect();
  const bottom = clip && clip.height ? Math.min(r.bottom, clip.bottom) : r.bottom;
  blocks.forEach(([n, b]) => { if (hit({left: r.left, right: r.right, top: r.top, bottom}, b)) bad.push(n + ' under ' + e.className); });
}
for (let i = 0; i < blocks.length; i++) for (let j = i + 1; j < blocks.length; j++)
  if (hit(blocks[i][1], blocks[j][1])) bad.push(blocks[i][0] + ' over ' + blocks[j][0]);
document.documentElement.dataset.check = bad.length ? bad.join(' | ') : 'ok';
})</script>"""


def chromium(page, size, *options):
    """Run a headless Chromium on a page, with a profile of its own."""
    # Headless windows can be shorter than asked: ask for more, the picture is cropped
    with tempfile.TemporaryDirectory() as profile:
        return subprocess.run(
            [CHROMIUM, '--headless', '--disable-gpu', '--hide-scrollbars',
             '--force-device-scale-factor=1', f'--user-data-dir={profile}',
             f'--window-size={size[0] + 200},{size[1] + 200}',
             '--virtual-time-budget=3000', *options, f'file://{page.name}'],
            check=True, capture_output=True, text=True, timeout=90).stdout


def render(subject, fmt, lang, soon, texts):
    """Fill the composition with its texts, check it, and capture it at the exact size."""
    values = {'lang': lang, 'format': fmt, **texts}
    values['soon'] = f'<span class="soon">{texts["soon"]}</span>' if soon else ''
    html = (HERE / f'{subject}.html').read_text()
    html = re.sub(r'\{\{(\w+)\}\}', lambda m: values[m.group(1)], html)
    name = f'{subject}-{fmt}-{lang}{"-soon" if soon else ""}.png'
    target = HERE / 'output' / name
    # The page must sit next to poster.css for its relative links to work
    with tempfile.NamedTemporaryFile('w', suffix='.html', dir=HERE) as page:
        page.write(html.replace('</body>', CHECK + '</body>'))
        page.flush()
        dump = chromium(page, FORMATS[fmt], '--dump-dom')
        chromium(page, FORMATS[fmt], f'--screenshot={target}')
    with Image.open(target) as image:
        image.convert('RGB').crop((0, 0, *FORMATS[fmt])).save(target, optimize=True)
    check = re.search(r'data-check="([^"]*)"', dump)
    return name, check.group(1) if check else 'not checked'


def main():
    """Render the requested subjects in every format and language."""
    texts = json.loads((HERE / 'texts.json').read_text())
    (HERE / 'output').mkdir(exist_ok=True)
    jobs = [(subject, fmt, lang, soon, values)
            for subject in sys.argv[1:] or texts
            for fmt in FORMATS
            for lang, values in texts[subject].items()
            for soon in ([False, True] if 'soon' in values else [False])]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda job: render(*job), jobs))
    for name, check in results:
        print(f'{name}: {check}')
    sys.exit(any(check != 'ok' for _, check in results))


if __name__ == '__main__':
    main()
