"""M3, Chapter 12, section 3. Three stacks, each pulled in three directions."""

# names
from _m3 import RIGHT, WRONG, arrow, page, says, words
from _m3_12 import WOOD

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.0


@figure("m3-12-where-plywood-is-weak", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three blocks with an arrow for each of the three directions of space. One sheet of threads: strong along, weak across, weak through the thickness. Plywood with crossed sheets: good along, good across, weak through the thickness. Sheets turned by 45 degrees: good in all directions of the plane, weak through the thickness.")
def weak(c):
    page(c, FULL, H)
    names = (("all threads one way", 1), ("plywood", 5), ("sheets at four angles", 4))
    for k, (name, n) in enumerate(names):
        x0, y0, w, h, dx, dy = 0.75 + 4.45 * k, 2.6, 2.5, 1.1, 0.95, 0.75
        words(c, x0 + 1.6, 7.0, rf"\textbf{{{name}}}")
        t = h / n
        for j in range(n):
            a = y0 + t * j
            pale = 0.72 if j % 2 == 0 else 0.45
            c.path([(x0, a), (x0 + w, a), (x0 + w, a + t), (x0, a + t)], closed=True, color=WOOD, width=0.9, fill=tint(WOOD, pale), layer=FILL)
            c.path([(x0 + w, a), (x0 + w + dx, a + dy), (x0 + w + dx, a + dy + t), (x0 + w, a + t)], closed=True, color=WOOD, width=0.9, fill=tint(WOOD, pale - 0.12), layer=FILL)
            along = n == 1 or j % 2 == 0
            for q in range(5 if n == 1 else 1):
                v = a + t * (q + 0.5) / (5 if n == 1 else 1)
                if along and n != 4 or n == 4 and j == 0:
                    c.segment((x0 + 0.1, v), (x0 + w - 0.1, v), color=WOOD, width=0.6)
                elif n == 5:
                    for i in range(12):
                        c.circle((x0 + 0.12 + 0.205 * i, v), 0.03, fill=WOOD, color=WOOD, width=0.2)
                else:
                    for i in range(10):
                        u = x0 + 0.15 + 0.24 * i
                        s = {1: 0.09, 2: 0.0, 3: -0.09}[j]
                        c.segment((u - s, v - 0.07), (u + s, v + 0.07), color=WOOD, width=0.7)
        c.path([(x0, y0 + h), (x0 + w, y0 + h), (x0 + w + dx, y0 + h + dy), (x0 + dx, y0 + h + dy)], closed=True, color=WOOD, width=0.9, fill=tint(WOOD, 0.8), layer=FILL)
        for i in range(1, 6):
            v = i / 6
            c.segment((x0 + 0.12 + dx * v, y0 + h + dy * v), (x0 + w - 0.12 + dx * v, y0 + h + dy * v), color=WOOD, width=0.6)
        good, bad = RIGHT, WRONG
        ym = y0 + h / 2
        arrow(c, x0 + w + 0.5, ym - 0.05, x0 + w + 1.25, ym - 0.05, colour=good, width=3.0)
        arrow(c, x0 + 0.62, y0 + h + dy + 0.0, x0 + 1.12, y0 + h + dy + 0.4, colour=good if k else bad, width=3.0 if k else 1.6)
        arrow(c, x0 + w / 2 + 0.65, y0 + h + 0.4, x0 + w / 2 + 0.65, y0 + h + 1.6, colour=bad, width=1.6)
        arrow(c, x0 + w / 2 + 0.65, y0, x0 + w / 2 + 0.65, y0 - 0.7, colour=bad, width=1.6)
    arrow(c, 0.6, 1.0, 1.5, 1.0, colour=RIGHT, width=3.0)
    words(c, 1.65, 1.0, "threads lie this way", pos="right", colour=RIGHT)
    arrow(c, 6.2, 1.0, 7.1, 1.0, colour=WRONG, width=1.6)
    words(c, 7.25, 1.0, "nothing but the joint holds", pos="right", colour=WRONG)
    says(c, 13.35, 0.25, "drawn")
