"""M3, Chapter 11, Section 11.6. The same gap between two layers under a pull along the layers and under a pull across them."""

# names
from _crack import force_line
from _m3 import CRACK, LINE, PULL, arrow, page, rect, says, words
from _m3_11 import oval

from chb.figlib import BACK, FULL, MARK, figure
# end

H = 2.85


@figure("m3-11-weak-between-layers", size=(FULL, H), kind="drawing",
        alt="Two plates made of level layers with the same flat gap in the middle. Left the pull goes to both sides: the lines of force run level past the gap and are hardly moved. Right the pull goes up and down: the lines of force go round the gap and crowd at its two ends.")
def draw(c):
    page(c, FULL, H)
    gap, thin = 0.95, 0.05                                      # half the length and half the height of the gap
    w, h = 4.9, 3.7
    for k, (mid, name) in enumerate(((3.55, "pull along the layers"), (9.65, "pull across the layers"))):
        y0 = 3.55
        lo, hi = y0 - h / 2, y0 + h / 2
        rect(c, mid - w / 2, lo, mid + w / 2, hi, width=1.2)
        for j in range(8):
            a = lo + h * j / 8
            rect(c, mid - w / 2, a, mid + w / 2, a + h / 8, colour=None, width=0, fill=("#F1E4D2", "#FAF3E8")[j % 2], layer=BACK)
        n = 12
        side = h if k == 0 else w
        along = w if k == 0 else h
        a, b = (thin, gap) if k == 0 else (gap, thin)
        for i in range(n // 2):
            part = (i + 0.5) * side / n
            half = []
            for q in range(81):
                s = -1 + q / 40
                v = along / 2 * abs(s) ** 1.6 * (1 if s > 0 else -1)
                half.append((force_line(part, v, a, b), v))
            for sign in (-1, 1):
                c.path([(mid + v, y0 + sign * u) if k == 0 else (mid + sign * u, y0 + v) for u, v in half], color=PULL, width=1.1)
        oval(c, mid, y0, gap, thin, fill="#FFFFFF", color=LINE, width=1.4, layer=MARK)
        if k == 0:
            for s in (-1, 1):
                arrow(c, mid + s * (w / 2 + 0.05), y0, mid + s * (w / 2 + 0.75), y0)
        else:
            for s in (-1, 1):
                arrow(c, mid, y0 + s * (h / 2 + 0.05), mid, y0 + s * (h / 2 + 0.6))
                c.circle((mid + s * gap, y0), 0.2, fill=None, color=CRACK, width=1.6, layer=MARK)
        words(c, mid, 0.9 if k == 0 else 0.85, name)
    words(c, 9.65 + 2.5, 3.55, "crowded", pos="right", colour=CRACK, size="footnotesize")
    says(c, 13.35, 0.3, "model of a wide plate, blue: lines of force")
