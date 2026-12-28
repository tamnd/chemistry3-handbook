"""M3, Chapter 9, fig:lum-gap. The two ways of heat through the gap of a window, without and with a film of silver."""

from _m3_09 import BACK, BLUE, FILL, GLASS, WARM, page, rect, tint, words

from chb.figlib import FULL, figure

H = 2.9
COLOURS = "real"
AIR = 0.025 / 0.016


def shine(e1, e2):
    return 4 * 5.670374e-8 * 283**3 / (1 / e1 + 1 / e2 - 1)


assert (round(shine(0.83, 0.83), 2), round(shine(0.83, 0.03), 3), round(AIR, 2)) == (3.65, 0.153, 1.56)


def flow(c, x0, x1, y, h, ink):
    """An arrow whose width stands for h, 0.4 cm for each W/(m2 K)."""
    b = 0.2 * h
    tip = max(0.3, 0.55 * b + 0.2)
    wing = b + 0.12
    c.polygon([(x0, y - b), (x1 - tip, y - b), (x1 - tip, y - wing), (x1, y), (x1 - tip, y + wing), (x1 - tip, y + b), (x0, y + b)], color=ink, width=0.7, fill=tint(ink, 0.45), layer=FILL)


@figure("m3-09-gap-between-panes", size=(FULL, H), kind="drawing",
        alt="Two windows with two panes each. In the gap of the left one, with bare glass, a wide arrow for radiation, 3.65, stands over a narrower one for the air, 1.56. In the right one a film of silver lies on the inner face "
            "of the outer pane: the arrow for radiation has shrunk to a thin line, 0.15, and the arrow for the air is the same.")
def gap(c):
    page(c, FULL, H)
    for i, (word, e) in enumerate((("bare glass", 0.83), ("a film of silver", 0.03))):
        x = 0.3 + 6.7 * i
        a, b = x + 1.0, x + 4.9
        for u in (a, b):
            rect(c, u, 1.0, u + 0.42, 6.0, colour="#5B8FA3", width=1.1, fill=GLASS, layer=BACK)
        if i:
            rect(c, b - 0.12, 1.0, b, 6.0, colour="#4B5563", width=0.6, fill="#9CA3AF", layer=FILL)
        words(c, x + 0.45, 3.5, "warm", colour=WARM)
        words(c, x + 5.85, 3.5, "cold", colour=BLUE)
        h = shine(0.83, e)
        flow(c, a + 0.55, b - 0.25, 4.55, h, "#D97706")
        flow(c, a + 0.55, b - 0.25, 2.1, AIR, "#2563EB")
        words(c, (a + b + 0.42) / 2, 5.65, f"radiation: {h:.2f}")
        words(c, (a + b + 0.42) / 2, 2.85, f"air: {AIR:.2f}")
        words(c, (a + b + 0.42) / 2, 6.6, word)
        c.path([(a + 0.44, 1.2), (b - 0.02 - 0.12 * i, 1.2)], color="ink", width=0.8, arrow="<->")
        words(c, (a + b + 0.42) / 2, 1.42, "16 mm", gap=0)
    words(c, 6.73, 0.4, r"$\text{the numbers are in W/(m}^2\ \text{K)}$", colour="mutedtext")
