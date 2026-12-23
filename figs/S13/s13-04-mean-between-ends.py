"""S13, Chapter 4, fig:iso-mean-between-ends. Six elements: the isotopes with their shares, and the mean between them."""

from _s13 import page
from _s13_04 import INK, ISO, MEAN, PAIR, mean

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

ROWS = (("B", "boron"), ("Ne", "neon"), ("Mg", "magnesium"), ("Cl", "chlorine"), ("Ga", "gallium"), ("Br", "bromine"))
for _s, _ in ROWS:
    assert ISO[_s][0][1] < mean(_s) < ISO[_s][-1][1]


@figure("s13-04-mean-between-ends", size=(FULL, 3.2), kind="graph",
        alt="Six rows, for boron, neon, magnesium, chlorine, gallium and bromine. In each row the isotopes are discs on a line of masses that starts at the "
            "lightest one, and a larger disc means a larger share. A small flag marks the mean. It always stands between the first and the last "
            "disc and nearer to the large one.")
def six(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 2.2), (0, 6), box=(3.6, 1.35, 11.6, 7.5))
    for k in range(5):
        x = f(0.5 * k, 0)[0]
        c.segment((x, 1.35), (x, 7.6), color="light", width=0.5)
        c.label((x, 1.35), f"{0.5 * k:.1f}", pos="below", size="footnotesize", gap=2, tick=True)
    c.text((7.4, 0.45), "u above the lightest isotope", pos="center")
    for k, (s, name) in enumerate(ROWS):
        y = 7.05 - 1.03 * k
        rows = ISO[s]
        c.text((3.2, y), name, pos="left", gap=0)
        c.segment(f(0, 0) * (1, 0) + (0, y), f(rows[-1][1] - rows[0][1], 0) * (1, 0) + (0, y), color="muted", width=0.8)
        for (a, m, share), ink in zip(rows, INK.get(s, PAIR), strict=True):
            c.circle((f(m - rows[0][1], 0)[0], y), 0.036 * share ** 0.5 + 0.03, color=ink, width=0.8, fill=tint(ink, 0.6))
        x = f(mean(s) - rows[0][1], 0)[0]
        c.segment((x, y - 0.25), (x, y + 0.42), color=MEAN, width=1.4)
        c.polygon([(x, y + 0.42), (x + 0.26, y + 0.32), (x, y + 0.22)], color=MEAN, fill=MEAN, width=0.4)
        c.label((11.8, y), f"{mean(s):.2f}", pos="right", gap=0, color=MEAN, tick=True)
    c.text((12.35, 7.85), "mean (u)", pos="center", color=MEAN, size="footnotesize")
