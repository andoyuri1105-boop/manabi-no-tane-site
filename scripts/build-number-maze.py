#!/usr/bin/env python3
"""Build the 10-page numbered maze worksheet, previews, and SVG thumbnail."""
from collections import deque
from pathlib import Path
import random
import subprocess

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "assets/pdfs/number-maze.pdf"
PREVIEWS = ROOT / "assets/previews"
THUMB = ROOT / "assets/thumbs/number-maze.svg"
COLS, ROWS = 15, 13
PAGE_NUMBERS = [5, 7, 10, 10, 10, 12, 14, 16, 18, 20]
LEGAL = "大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。"


def make_maze(seed):
    rng = random.Random(seed)
    walls = {(x, y): {"N": True, "E": True, "S": True, "W": True}
             for y in range(ROWS) for x in range(COLS)}
    seen = {(0, 0)}
    stack = [(0, 0)]
    directions = [(0, -1, "N", "S"), (1, 0, "E", "W"),
                  (0, 1, "S", "N"), (-1, 0, "W", "E")]
    while stack:
        x, y = stack[-1]
        choices = [(x + dx, y + dy, a, b) for dx, dy, a, b in directions
                    if 0 <= x + dx < COLS and 0 <= y + dy < ROWS
                    and (x + dx, y + dy) not in seen]
        if not choices:
            stack.pop()
            continue
        nx, ny, side, opposite = rng.choice(choices)
        walls[(x, y)][side] = False
        walls[(nx, ny)][opposite] = False
        seen.add((nx, ny))
        stack.append((nx, ny))

    # Select perimeter openings whose unique tree path is long enough for all 20 digits.
    top = [(x, 0) for x in range(COLS)]
    bottom = [(x, ROWS - 1) for x in range(COLS)]

    def route(start, end):
        previous = {start: None}
        queue = deque([start])
        while queue:
            cell = queue.popleft()
            if cell == end:
                break
            x, y = cell
            for dx, dy, side, _ in directions:
                other = (x + dx, y + dy)
                if (0 <= other[0] < COLS and 0 <= other[1] < ROWS
                        and not walls[cell][side] and other not in previous):
                    previous[other] = cell
                    queue.append(other)
        out = []
        cell = end
        while cell is not None:
            out.append(cell)
            cell = previous[cell]
        return list(reversed(out))

    choices = [(route(a, b), a, b) for a in top for b in bottom]
    path, start, goal = max(choices, key=lambda item: len(item[0]))
    assert len(path) >= 42, len(path)
    # Add the two outside openings. Interior passages already form a spanning tree,
    # so the start-to-goal route has exactly one solution.
    walls[start]["N"] = False
    walls[goal]["S"] = False
    return walls, path, start, goal


def draw_page(pdf, page_index, number_count):
    walls, route, start, goal = make_maze(12850 + page_index * 97)
    page_width, page_height = A4
    cell = 27.0
    maze_width, maze_height = COLS * cell, ROWS * cell
    left = (page_width - maze_width) / 2
    bottom = 252
    top = bottom + maze_height
    right = left + maze_width

    pdf.setFillColorRGB(0.16, 0.28, 0.23)
    pdf.setFont("HeiseiKakuGo-W5", 9)
    pdf.drawString(42, 800, "まなびのたね　｜　おうちプリント")
    pdf.setStrokeColorRGB(0.72, 0.78, 0.73)
    pdf.setLineWidth(0.7)
    pdf.line(42, 789, page_width - 42, 789)

    pdf.setFillColorRGB(0.08, 0.14, 0.11)
    pdf.setFont("HeiseiKakuGo-W5", 22)
    pdf.drawString(42, 758, "数字のめいろ")
    pdf.setFont("HeiseiKakuGo-W5", 10)
    pdf.drawString(42, 738, "数字を順番にたどりながら、スタートからゴールへ進む10ページの迷路です。")

    pdf.setFillColorRGB(0.95, 0.96, 0.94)
    pdf.setStrokeColorRGB(0.68, 0.73, 0.69)
    pdf.roundRect(42, 686, page_width - 84, 39, 8, fill=1, stroke=1)
    pdf.setFillColorRGB(0.12, 0.17, 0.14)
    pdf.setFont("HeiseiKakuGo-W5", 8.4)
    pdf.drawString(53, 709, "対象年齢：年長〜小1　　用紙：A4縦・白黒印刷対応")
    pdf.drawString(53, 695, "カテゴリ：数字　　難易度：やさしい〜ふつう　　所要時間：約15分（全10ページ）　　道具：えんぴつ")
    pdf.setFont("HeiseiKakuGo-W5", 9)
    pdf.drawRightString(page_width - 48, 670, "なまえ：________________________")

    pdf.setFillColorRGB(0.05, 0.09, 0.07)
    pdf.setFont("HeiseiKakuGo-W5", 13)
    pdf.drawCentredString(page_width / 2, 647, "すうじをじゅんばんにつないで、ゴールをめざそう")
    pdf.setFont("HeiseiKakuGo-W5", 9)
    pdf.drawCentredString(page_width / 2, 631, f"{number_count}までのすうじを 1からじゅんばんにたどろう。")

    # Draw all cell walls. Number circles are centered in cells, well clear of walls.
    pdf.setStrokeColorRGB(0.05, 0.07, 0.06)
    pdf.setLineWidth(1.65)
    for (x, y), sides in walls.items():
        x0, x1 = left + x * cell, left + (x + 1) * cell
        y1, y0 = top - y * cell, top - (y + 1) * cell
        if sides["N"]: pdf.line(x0, y1, x1, y1)
        if sides["E"]: pdf.line(x1, y0, x1, y1)
        if sides["S"]: pdf.line(x0, y0, x1, y0)
        if sides["W"]: pdf.line(x0, y0, x0, y1)

    sx, sy = left + (start[0] + 0.5) * cell, top - (start[1] + 0.5) * cell
    gx, gy = left + (goal[0] + 0.5) * cell, top - (goal[1] + 0.5) * cell
    pdf.setFont("HeiseiKakuGo-W5", 9)
    pdf.drawCentredString(sx, top + 5, "スタート")
    pdf.drawCentredString(gx, bottom - 17, "ゴール")

    # Exactly one copy of each number is placed on the unique start-goal route.
    marked = []
    for value in range(1, number_count + 1):
        index = round(value * (len(route) - 1) / (number_count + 1))
        cell_pos = route[index]
        marked.append(cell_pos)
        x, y = cell_pos
        cx, cy = left + (x + 0.5) * cell, top - (y + 0.5) * cell
        pdf.setFillColorRGB(1, 1, 1)
        pdf.setStrokeColorRGB(0.05, 0.07, 0.06)
        pdf.setLineWidth(1.2)
        pdf.circle(cx, cy, 9.2, fill=1, stroke=1)
        pdf.setFillColorRGB(0.02, 0.04, 0.03)
        pdf.setFont("Helvetica-Bold", 10 if value < 10 else 8.3)
        pdf.drawCentredString(cx, cy - 3.5, str(value))

    assert len(marked) == len(set(marked))
    assert [route.index(point) for point in marked] == sorted(route.index(point) for point in marked)
    assert len(route) == len(set(route))

    pdf.setFillColorRGB(0.05, 0.07, 0.06)
    pdf.setFont("HeiseiKakuGo-W5", 9.3)
    pdf.drawString(42, 203, "大人の方へ")
    pdf.setFont("HeiseiKakuGo-W5", 8.6)
    pdf.drawString(42, 185, "数字を声に出してたどり、必要なら指で道を確認してから鉛筆で進みましょう。")
    pdf.setFont("HeiseiKakuGo-W5", 8.3)
    pdf.drawString(42, 166, LEGAL)

    pdf.setStrokeColorRGB(0.75, 0.78, 0.75)
    pdf.setLineWidth(0.6)
    pdf.line(42, 71, page_width - 42, 71)
    pdf.setFont("HeiseiKakuGo-W5", 8)
    pdf.setFillColorRGB(0.24, 0.29, 0.26)
    pdf.drawCentredString(page_width / 2, 54, f"数字のめいろ　　{page_index + 1} / 10")
    pdf.showPage()
    return walls, route, start, goal, marked


def create_svg_thumb():
    walls, path, start, goal = make_maze(12850)
    scale = 16.0
    x0 = 120.0
    y0 = 40.0
    width, height = COLS * scale, ROWS * scale
    lines = []
    for (x, y), sides in walls.items():
        x1, x2 = x0 + x * scale, x0 + (x + 1) * scale
        y1, y2 = y0 + y * scale, y0 + (y + 1) * scale
        if sides["N"]: lines.append(f'<path d="M{x1},{y1}h{scale}"/>')
        if sides["E"]: lines.append(f'<path d="M{x2},{y1}v{scale}"/>')
        if sides["S"]: lines.append(f'<path d="M{x1},{y2}h{scale}"/>')
        if sides["W"]: lines.append(f'<path d="M{x1},{y1}v{scale}"/>')
    markers = []
    count = 10
    for value in range(1, count + 1):
        x, y = path[round(value * (len(path) - 1) / (count + 1))]
        cx, cy = x0 + (x + .5) * scale, y0 + (y + .5) * scale
        markers.append(f'<circle cx="{cx}" cy="{cy}" r="5.1" fill="white" stroke="#17231d" stroke-width="1"/><text x="{cx}" y="{cy+2.4}" text-anchor="middle" font-size="6.3">{value}</text>')
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="310" viewBox="0 0 480 310" role="img" aria-labelledby="title desc">
<title id="title">数字のめいろ</title><desc id="desc">数字を順番にたどる10ページの迷路教材</desc>
<rect x="1" y="1" width="478" height="308" rx="22" fill="#fff" stroke="#e7e4da"/>
<text x="24" y="31" font-family="sans-serif" font-weight="700" font-size="18" fill="#244d43">数字のめいろ</text>
<text x="24" y="49" font-family="sans-serif" font-size="10" fill="#53625b">1から順番にたどって、ゴールをめざそう</text>
<g fill="none" stroke="#17231d" stroke-width="1.35" stroke-linecap="round">{''.join(lines)}</g>
<g font-family="sans-serif" font-weight="700" fill="#111">{''.join(markers)}</g>
<text x="{x0+(start[0]+.5)*scale}" y="{y0-8}" text-anchor="middle" font-family="sans-serif" font-size="7" fill="#111">スタート</text>
<text x="{x0+(goal[0]+.5)*scale}" y="{y0+height+12}" text-anchor="middle" font-family="sans-serif" font-size="7" fill="#111">ゴール</text>
<text x="24" y="285" font-family="sans-serif" font-size="10" fill="#53625b">年長〜小1　・　A4縦　・　全10ページ</text></svg>'''
    # Every drawing coordinate is inside the fixed viewBox, with safe whitespace.
    assert x0 + width < 480 and y0 + height + 15 < 310
    THUMB.write_text(source, encoding="utf-8")


def main():
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
    pdf = canvas.Canvas(str(PDF), pagesize=A4, pageCompression=1)
    pdf.setTitle("数字のめいろ - まなびのたね")
    pdf.setAuthor("まなびのたね")
    for index, count in enumerate(PAGE_NUMBERS):
        draw_page(pdf, index, count)
    pdf.save()
    create_svg_thumb()
    subprocess.run(["pdftoppm", "-png", "-r", "112", str(PDF),
                    str(PREVIEWS / "number-maze-page")], check=True)
    for index in range(10):
        generated = PREVIEWS / f"number-maze-page-{index + 1:02d}.png"
        expected = PREVIEWS / f"number-maze-page-{index + 1}.png"
        generated.replace(expected)
        assert expected.exists() and expected.stat().st_size > 30000
    print(f"created {PDF}, 10 previews, {THUMB}")


if __name__ == "__main__":
    main()
