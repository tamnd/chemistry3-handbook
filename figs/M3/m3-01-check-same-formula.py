"""M3, Chapter 1, Section 4, check. Six things, three formulas."""

# names
import random

from _m3 import GREY, LINE, page, rect, says, words
from _m3_01 import SCREEN, turned

from chb.figlib import FULL, figure
# end

H = 1.75


@figure("m3-01-check-same-formula", size=(FULL, H), kind="drawing",
        alt="Six small drawings in a row. A, the core of a pencil. B, the fork of a watch. C, the clear cover of a camera. D, the white body of a spark plug. E, the tip of a glass cutter. F, the small bag from a box of shoes.")
def draw(c):
    page(c, FULL, H)
    s, y = 13.4 / 6, 2.75
    for k, (name, lines) in enumerate((("A", ["core of", "a pencil"]), ("B", ["fork of", "a watch"]), ("C", ["cover of a", "camera"]), ("D", ["white body of", "a spark plug"]), ("E", ["tip of a", "glass cutter"]), ("F", ["bag in a box", "of shoes"]))):
        x = 0.1 + s * (k + 0.5)
        words(c, x - 0.75, 3.95, rf"\textbf{{{name}}}")
        words(c, x, 1.05, lines)
        if k == 0:
            p = turned(x, y, 40)
            c.path([p(-0.9, -0.2), p(0.35, -0.2), p(0.35, 0.2), p(-0.9, 0.2)], closed=True, color=LINE, width=0.9, fill="#FBBF24")
            c.path([p(0.35, -0.2), p(0.9, 0), p(0.35, 0.2)], closed=True, color=LINE, width=0.9, fill="#FDE9C8")
            c.path([p(0.68, -0.08), p(0.95, 0), p(0.68, 0.08)], closed=True, color=LINE, width=0.5, fill="#111827")
        elif k == 1:
            c.path([(x - 0.3, y + 0.95), (x - 0.3, y - 0.2), (x - 0.2, y - 0.4), (x - 0.2, y - 0.95), (x + 0.2, y - 0.95), (x + 0.2, y - 0.4), (x + 0.3, y - 0.2), (x + 0.3, y + 0.95),
                    (x + 0.08, y + 0.95), (x + 0.08, y - 0.1), (x - 0.08, y - 0.1), (x - 0.08, y + 0.95)], closed=True, color=LINE, width=1.0, fill=SCREEN)
        elif k == 2:
            c.circle((x, y), 0.85, fill="#374151", color=LINE, width=1.0)
            c.circle((x, y), 0.6, fill="#93C5FD", color="#ffffff", width=1.2)
            c.circle((x, y), 0.25, fill="#111827", color=None, width=0)
            c.arc((x, y), 0.45, 100, 170, color="#ffffff", width=2.2)
        elif k == 3:
            rect(c, x - 0.12, y + 0.7, x + 0.12, y + 1.0, colour=LINE, width=0.8, fill="#9CA3AF")
            c.path([(x - 0.2, y + 0.7), (x + 0.2, y + 0.7), (x + 0.3, y - 0.15), (x - 0.3, y - 0.15)], closed=True, color=LINE, width=1.0, fill="#ffffff")
            rect(c, x - 0.42, y - 0.42, x + 0.42, y - 0.15, colour=LINE, width=0.9, fill="#9CA3AF")
            rect(c, x - 0.24, y - 0.85, x + 0.24, y - 0.42, colour=LINE, width=0.9, fill="#D1D5DB")
            c.path([(x + 0.18, y - 0.85), (x + 0.18, y - 1.05), (x - 0.05, y - 1.05)], color=LINE, width=1.6)
        elif k == 4:
            p = turned(x, y, 60)
            c.path([p(-0.6, -0.15), p(0.95, -0.1), p(0.95, 0.1), p(-0.6, 0.15)], closed=True, color=LINE, width=0.9, fill="#B45309")
            c.path([p(-0.6, -0.12), p(-0.85, -0.06), p(-0.85, 0.06), p(-0.6, 0.12)], closed=True, color=LINE, width=0.9, fill="#9CA3AF")
            c.path([p(-0.85, -0.06), p(-1.02, 0), p(-0.85, 0.06)], closed=True, color="#1D4ED8", width=0.9, fill="#DBEAFE")
            c.segment((x - 0.9, y - 0.92), (x + 0.75, y - 0.92), color=LINE, width=1.0)
        else:
            c.path([(x - 0.6, y - 0.8), (x + 0.6, y - 0.8), (x + 0.6, y + 0.8), (x - 0.6, y + 0.8)], closed=True, color=LINE, width=1.0, fill="#F8FAFC")
            for v in (0.68, -0.68):
                c.segment((x - 0.6, y + v), (x + 0.6, y + v), color=GREY, width=0.7, dash="dashed")
            r = random.Random(3)
            for _ in range(22):
                c.circle((x + r.uniform(-0.45, 0.45), y + r.uniform(-0.5, 0.1)), 0.075, n=20, fill="#DBEAFE", color=GREY, width=0.5)
    says(c, 13.35, 0.25, "drawn, for the question")
