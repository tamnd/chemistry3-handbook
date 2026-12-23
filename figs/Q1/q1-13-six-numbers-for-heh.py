"""Q1, Chapter 13, fig:scf-six-numbers. The sixteen pushes of HeH+ in a square with six colours."""
from _q1_13 import BACK, FULL, HEH, SIX, TOTAL, card, num, page, tint

from chb.figlib import figure

PAIRS = ("11", "12", "21", "22")


def key(a, b):
    a, b = ("12" if q == "21" else q for q in (a, b))
    return f"{a}|{b}" if f"{a}|{b}" in SIX else f"{b}|{a}"


@figure("q1-13-six-numbers-for-heh", size=(FULL, 3.2), kind="drawing",
        alt="A square of four rows and four columns with the clouds 11, 12, 21 and 22. The four middle cells hold 0.1773. The upper left cell holds 1.3072, the lower right one 0.7746, the other two corners 0.6057. "
            "Four cells beside the first corner hold 0.4373 and four beside the last corner 0.3118. A list at the right names the six numbers and how often each one stands in the square: 1, 1, 2, 4, 4 and 4 times.")
def sixteen(c):
    page(c, FULL, 3.2)
    x0, y0, w, h = 1.6, 6.55, 1.5, 1.4
    count = dict.fromkeys(SIX, 0)
    for i, a in enumerate(PAIRS):
        c.text((x0 - 0.35, y0 - (i + 0.5) * h), a)
        c.text((x0 + (i + 0.5) * w, y0 + 0.3), a)
        for j, b in enumerate(PAIRS):
            k = key(a, b)
            count[k] += 1
            p, q = x0 + j * w, y0 - (i + 1) * h
            c.polygon([(p, q), (p + w, q), (p + w, q + h), (p, q + h)], color="white", fill=tint(SIX[k], 0.72), width=1.4, layer=BACK)
            c.text((p + w / 2, q + h / 2), num(HEH[k]))
    c.polygon([(x0, y0), (x0 + 4 * w, y0), (x0 + 4 * w, y0 - 4 * h), (x0, y0 - 4 * h)], color=TOTAL, width=1.0)
    c.text((x0 + 2 * w, 7.6), "cloud of electron 2", color="muted")
    c.text((0.15, 7.6), "electron 1", pos="right", gap=0, color="muted")
    assert list(count.values()) == [1, 1, 2, 4, 4, 4] and sum(count.values()) == 16
    card(c, 8.5, 0.95, 13.2, 6.55, color="light")
    for i, (k, n) in enumerate(count.items()):
        y = 6.0 - 0.9 * i
        c.polygon([(8.75, y - 0.2), (9.15, y - 0.2), (9.15, y + 0.2), (8.75, y + 0.2)], color=None, fill=tint(SIX[k], 0.45))
        c.label((10.15, y), f"({k})", pos="center")
        c.text((11.2, y), f"{n} time" + "s" * (n > 1), pos="right")
