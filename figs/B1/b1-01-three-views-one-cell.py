"""B1, Chapter 1, fig:cel-three-views. One bacterium under a microscope, inside, and in numbers."""

from _b1 import STRUT, page
from _b1_01 import ACROSS, COUNT, WATER_WIDTH, ball, bar, rod, scatter, wet

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

assert abs(COUNT["water"] / 2.3e10 - 1) < 0.03 and abs(COUNT["protein"] / 3.0e6 - 1) < 0.01


@figure("b1-01-three-views-one-cell", size=(FULL, 2.05), kind="three-views",
        alt="Three panels. Left, what a microscope shows: grey rods in a round field, with a bar of 2 µm. Middle, inside: round proteins close together with dots of water between them, with a bar of 10 nm. Right, in numbers: 1 pg, 1 fL, 23 billion molecules of water, 3.0 million proteins, 6.7 nm from middle to middle.")
def f(c):
    page(c, FULL, 2.05)
    low, high = 0.55, 4.55
    s = 0.95                                              # cm for 1 µm
    c.circle((2.05, 2.55), 2.0, fill="#E3E6EA", color="ink", width=1.0, layer=BACK)
    for x, y, turn in ((2.35, 3.5, 18), (1.05, 2.3, 75), (2.85, 1.95, -40)):
        rod(c, x, y, 2 * s, s, "#AEB6C0", "#4B5563", width=1.2, turn=turn)
        rod(c, x, y, 2 * s - 0.35, s - 0.35, "#C3CAD2", None, turn=turn)
    bar(c, 0.75, 0.26, 2 * s, "2 µm")
    x0, wide, n = 4.65, 4.0, 0.2                          # 0.2 cm for 1 nm: 20 nm
    first = scatter(6, wide / n, wide / n, ACROSS, 11, inside=True)
    c.polygon([(x0, low), (x0 + wide, low), (x0 + wide, high), (x0, high)], fill="#EEF5FB", color=None, layer=BACK)
    for x, y in first:
        ball(c, x0 + n * x, low + n * y, ACROSS / 2 * n)
    wet(c, x0, low, x0 + wide, high, WATER_WIDTH * n, [(x0 + n * x, low + n * y, ACROSS / 2 * n) for x, y in first])
    c.polygon([(x0, low), (x0 + wide, low), (x0 + wide, high), (x0, high)], color="ink", width=1.0)
    bar(c, x0 + 0.6, 0.26, 10 * n, "10 nm")
    x1 = 9.25
    c.rounded_rect(x1, low, 13.4, high, 0.15, color="ink", width=1.0, fill="#FFFFFF")
    rows = (("mass", "1 pg"), ("volume", "1 fL"), ("water", "23 billion"), ("proteins", "3.0 million"), ("middle to middle", "6.7 nm"))
    for k, (a, b) in enumerate(rows):
        y = high - 0.5 - 0.75 * k
        c.text((x1 + 0.2, y), STRUT + a, pos="right", color="mutedtext", gap=0)
        c.text((13.2, y), STRUT + b, pos="left", gap=0)
        if k:
            c.segment((x1 + 0.2, y + 0.38), (13.2, y + 0.38), color="light", width=0.5)
    for x, words in ((2.05, "what you see"), (x0 + wide / 2, "what is inside"), ((x1 + 13.4) / 2, "what the numbers say")):
        c.text((x, 4.88), STRUT + words)
