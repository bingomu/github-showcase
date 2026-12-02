#!/usr/bin/env python3
"""Draw a source-derived editorial comparison, not a GitHub screenshot.

Development only: Pillow and a locally licensed CJK font are required.
The two source manifests stay authoritative; this shows opening excerpts only.
"""
import argparse
import json
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/github-showcase/scripts'))
from compose_readme import compose


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', type=Path)
    parser.add_argument('--language', choices=['en', 'zh-CN'], default='zh-CN')
    args = parser.parse_args()
    english = args.language == 'en'
    candidates = [args.font] if args.font else [
        Path('/System/Library/Fonts/STHeiti Light.ttc'),
        Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),
        Path('C:/Windows/Fonts/msyh.ttc'),
    ]
    font_path = next((p for p in candidates if p and p.exists()), None)
    if font_path is None:
        parser.error('Pass --font with a locally licensed CJK font')
    fonts = {size: ImageFont.truetype(str(font_path), size) for size in [18, 21, 23, 24, 26, 30, 38, 48]}
    im = Image.new('RGB', (1960, 1680), '#f3f3ef')
    draw = ImageDraw.Draw(im)
    ink, muted, line, blue, green = '#202622', '#626c67', '#d8ddd9', '#0969da', '#21765a'

    def write(x, y, text, size=24, color=ink):
        draw.text((x, y), text, font=fonts[size], fill=color)

    def wrap(text, width, size):
        rows, current, units = [], '', []
        for token in re.findall(r'[A-Za-z0-9_./$+-]+|.', text):
            if token in '，。！？；：、）》】」』,.!?;:)]%' and units:
                units[-1] += token
            else:
                units.append(token)
        for unit in units:
            if current and draw.textlength(current + unit, font=fonts[size]) > width:
                rows.append(current)
                current = unit.lstrip()
            else:
                current += unit
        return rows + ([current] if current else [])

    def plain(text):
        return re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text).replace('**', '').replace('`', '')

    write(64, 48, 'Same facts. Two ways to read.' if english else '相同事实，两种阅读方式', 48)
    write(64, 118, 'GitHub Showcase · Combine sections. Keep the information people need.' if english else 'GitHub Showcase · 模块可以合并，重要信息始终保留', 26, muted)
    layouts = [
        ('guided', 'See the result. Start step by step.', '9 sections · For first-time readers', 4),
        ('compact', 'Check the essentials. Get started.', '5 sections · For experienced readers', 3),
    ] if english else [
        ('guided', '先看成果，再一步步开始', '9 个区块 · 适合首次使用', 4),
        ('compact', '看清条件，直接开始', '5 个区块 · 适合熟悉助手的人', 3),
    ]
    for i, (name, title, caption, count) in enumerate(layouts):
        x = 64 + i * 938
        write(x, 200, title, 30, green)
        write(x, 247, caption, 23, muted)
        draw.rounded_rectangle((x, 305, x + 894, 1575), radius=12, fill='white', outline=line, width=2)
        write(x + 34, 334, name + ('.md · Opening excerpt' if english else '.md · 首屏节选'), 21, muted)
        draw.line((x + 34, 382, x + 860, 382), fill=line, width=1)
        source_folder = ROOT / 'examples/modular' / ('english' if english else '')
        manifest = json.loads((source_folder / (name + '.plan.json')).read_text(encoding='utf-8'))
        # Validate the complete source before choosing the visible excerpt.
        compose(manifest)
        from render_template import render
        from compose_readme import load_library
        library = load_library()['modules']
        excerpts = []
        for section in manifest['sections'][:count]:
            source = ROOT / 'skills/github-showcase' / library[section['module']]['variants'][section['variant']]
            excerpts.append(render(source.read_text(encoding='utf-8'), section['facts']).strip())
        y, code = 415, False
        for raw in '\n\n'.join(excerpts).splitlines():
            if raw.startswith('```'):
                code = not code
                y += 12
                continue
            if not raw:
                y += 17
                continue
            if raw.startswith('# '):
                size, value, color, gap = 38, raw[2:], ink, 57
            elif raw.startswith('## '):
                y += 17
                size, value, color, gap = 30, raw[3:], ink, 46
            else:
                size, value, gap = (23 if code else 24), plain(raw), 38
                color = blue if raw.startswith('[') or raw.startswith('- [') else ink
            rows = wrap(value, 802, size)
            if code:
                draw.rectangle((x + 22, y - 4, x + 872, y + len(rows) * gap + 5), fill='#f4f6f8')
            for row in rows:
                write(x + 44, y, row, size, color)
                y += gap
        if y > 1510:
            raise RuntimeError(f'{name} excerpt overflows: {y}; shorten excerpt or expand canvas')
        write(x + 34, 1523, 'Read the complete Markdown example for all sections.' if english else '完整内容见对应 Markdown 文件', 21, muted)
    write(64, 1614, 'Original layout illustration, not a GitHub screenshot. Excerpts from the complete English examples.' if english else '原创排版示意，非 GitHub 实际截图。文字取自同一项目的完整成品，未包含全部后续模块。', 23, muted)
    path = ROOT / 'docs/assets' / ('modular-comparison.en.png' if english else 'modular-comparison.png')
    im.save(path, optimize=True)
    print('Created', path.relative_to(ROOT))


if __name__ == '__main__':
    main()
