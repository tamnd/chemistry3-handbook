"""T1, Chapter 4, Section 3. fig:rxb-high-conversion-low-yield. Two plants, the same feed of 100 mol."""

from _t1 import GREY, page, words
from _t1_04 import BAD, GREEN, block

from chb.figlib import FULL, figure

H = 2.6
PLANTS = {name: (100 * x * s, 100 * x * (1 - s), 100 * (1 - x)) for name, x, s in (("plant 1", 0.90, 0.50), ("plant 2", 0.30, 0.95))}
assert [[round(v, 1) for v in p] for p in PLANTS.values()] == [[45, 45, 10], [28.5, 1.5, 70]]


@figure("t1-04-high-conversion-low-yield", size=(FULL, H), kind="graph",
        alt="Two bars of 100 moles each. The first plant: 45 product, 45 lost, 10 unchanged. The second plant: 28.5 product, a thin strip of 1.5 lost, 70 unchanged.")
def way(c):
    page(c, FULL, H)
    x0, k, h = 2.0, 0.11, 1.1
    for y, (name, parts) in zip((4.1, 1.5), PLANTS.items()):
        words(c, x0 - 0.2, y + h / 2, name, pos="left")
        x = x0
        for v, colour, share, text in zip(parts, (GREEN, BAD, GREY), (0.55, 0.6, 0.9), ("product", "lost", "unchanged")):
            block(c, x, y, x + k * v, y + h, colour, share)
            if v >= 5:
                words(c, x + k * v / 2, y + h / 2, f"{v:g}")
            if v > 20 or text != "unchanged" and v >= 5:
                words(c, x + k * v / 2, y + h + 0.3, text, colour="mutedtext")
            elif text == "unchanged":
                words(c, x + k * v / 2, y + h + 0.3, text, colour="mutedtext")
            else:
                words(c, x + k * v / 2, y - 0.75, f"lost: {v:g}", colour=BAD)
                c.segment((x + k * v / 2, y - 0.05), (x + k * v / 2, y - 0.45), color=BAD, width=0.8)
            x += k * v
    words(c, x0 + 100 * k, 0.75, "100 mol of A went in, both times", pos="left", colour="mutedtext")
