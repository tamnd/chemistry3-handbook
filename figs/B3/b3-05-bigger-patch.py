"""B3, Chapter 5, fig:dmg-bigger-patch. Each short line is one letter; 28 to 32 of them go out."""

from _b3 import DNA, RIGHT, page, tint
from _b3_05 import HOT, words
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-05-bigger-patch", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Three rows. In the first a block of two T makes a bump in a long double strand, and two arrows cut the upper strand on both sides of it. In the second a piece of about thirty letters with the block in it is lifted out, and a gap is left. In the third a new green piece fills the gap.")
def bigger_patch(c):
    page(c, FULL, 3.4)
    x0, x1, a, b = 1.2, 12.6, 3.6, 9.9
    n, step = 57, (x1 - x0) / 57
    lost = [k for k in range(n) if a <= x0 + (k + 0.5) * step <= b]
    if not 28 <= len(lost) <= 32:
        raise ValueError(len(lost))
    a, b = x0 + lost[0] * step, x0 + (lost[-1] + 1) * step
    block = (lost[len(lost) // 2] - 2, lost[len(lost) // 2] - 1)
    for j, (y, said) in enumerate(((7.0, "cut twice"), (3.85, "about 30 letters go out"), (0.75, "fill the gap and close it"))):
        words(c, *((a + b) / 2, y + 0.62) if j == 1 else (x0, y + 1.15), said, "center" if j == 1 else "right")
        c.segment((x0, y), (x1, y), color=DNA, width=2.4)
        for k in range(n):
            u = x0 + (k + 0.5) * step
            c.segment((u, y), (u, y + 0.22), color=tint(DNA, 0.3), width=1.2)
        for u, v, ink in ((x0, a, DNA), (a, b, RIGHT if j == 2 else DNA), (b, x1, DNA)):
            lift = 0.75 if j == 1 and u == a else 0
            c.segment((u + (0.05 if u == a else 0), y + 0.55 + lift), (v - (0.05 if v == b else 0), y + 0.55 + lift), color=ink, width=2.4 if ink == DNA else 3.4)
            for k in range(n):
                w = x0 + (k + 0.5) * step
                if u < w < v:
                    red = j < 2 and k in block
                    c.segment((w, y + 0.55 + lift), (w, y + 0.33 + lift), color=HOT if red else tint(ink, 0.3), width=3.0 if red else 1.2)
        if j < 2:
            u = x0 + (block[1]) * step
            v = y + 0.55 + (0.75 if j == 1 else 0)
            c.path([(u - 0.3, v), (u, v + 0.32), (u + 0.3, v)], color=HOT, width=2.4, smooth=True)
            words(c, u, v + 0.6, "T T", colour=HOT)
        if j == 0:
            for u in (a, b):
                c.arrow((u, y + 1.2), (u, y + 0.65), color=HOT, width=1.8)
        end(c, x0 - 0.05, y + 0.55, "5", "left")
        end(c, x1 + 0.05, y + 0.55, "3", "right")
        end(c, x0 - 0.05, y, "3", "left")
        end(c, x1 + 0.05, y, "5", "right")
