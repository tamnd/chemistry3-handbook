"""I2, Chapter 10, fig:stb-lay-the-chips. Six metals with six fields each in the middle of a game, and two dice with 4 and 2. The other chips
come from a fixed list; the field 2 of metal 4 was empty and gets one now."""
import math

from _i2 import STRUT, page

from chb.figlib import FULL, figure

H = 2.75
CHIP, NEW = "#1D4ED8", "#B45309"
HELD = {1: (1, 4), 2: (2, 3, 5, 6), 3: (3,), 4: (1, 5, 6), 5: (2, 4, 6), 6: (1, 2, 5)}
PIPS = {4: [(-1, -1), (-1, 1), (1, -1), (1, 1)], 2: [(-1, 1), (1, -1)]}


def die(c, x, y, n, hue):
    c.rounded_rect(x - 0.6, y - 0.6, x + 0.6, y + 0.6, 0.14, color=hue, width=1.4, fill="white")
    for u, v in PIPS[n]:
        c.circle((x + 0.3 * u, y + 0.3 * v), 0.11, fill=hue, color=hue, width=0.6)


@figure("i2-10-lay-the-chips", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six discs with the numbers 1 to 6, each with six numbered fields round it. Some fields hold a chip. On the right two dice show 4 and 2, "
            "and an orange chip lies on field 2 of metal 4.")
def chips(c):
    page(c, FULL, H)
    assert 2 not in HELD[4]
    for m in range(1, 7):
        x, y = 1.75 + 3.2 * ((m - 1) % 3), 5.2 - 3.35 * ((m - 1) // 3)
        c.circle((x, y), 0.45, fill="#CBD5E1", color="#475569", width=1.2)
        c.label((x, y), rf"\mathbf{{{m}}}", pos="center", gap=0)
        for k in range(1, 7):
            a = math.radians(60 * (k - 1))
            p = (x + 1.08 * math.sin(a), y + 1.08 * math.cos(a))
            on, new = k in HELD[m], (m, k) == (4, 2)
            c.circle(p, 0.32, fill=NEW if new else CHIP if on else "white", color=NEW if new else CHIP if on else "#94A3B8", width=1.0)
            c.label(p, str(k), pos="center", gap=0, color="white" if on or new else "mutedtext", size="footnotesize", tick=True)
    die(c, 10.9, 5.2, 4, "#475569")
    die(c, 12.4, 5.2, 2, NEW)
    c.text((10.9, 4.25), STRUT + "metal", gap=0, color="mutedtext")
    c.text((12.4, 4.25), STRUT + "field", gap=0, color="mutedtext")
    c.text((11.65, 2.9), STRUT + "Field 2 of metal 4", gap=0)
    c.text((11.65, 2.4), STRUT + "was empty.", gap=0)
    c.text((11.65, 1.9), STRUT + "It gets a chip.", gap=0, color=NEW)
