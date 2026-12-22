"""P2, Chapter 8, fig:pro-cabbage-spectrum. The colours of three dyes on one scale of pH."""

from _p2_08 import CABBAGE, JUICE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

COLOURS = "real"   # dark mode of the site keeps them

# name, and pieces (from, to, colour, colour at the end). pubchem2026: 8.2 to 9.8, and 5.8 to 7.6.
DYES = (("phenolphthalein", ((2, 8.2, "#FFFFFF", None), (8.2, 9.8, "#FFFFFF", "#C4387F"), (9.8, 12, "#C4387F", None)),
         ((5, "no colour", "ink"), (10.9, "pink", "white"))),
        ("bromothymol blue", ((2, 5.8, "#E3C64A", None), (5.8, 7.6, "#E3C64A", "#2F6FAE"), (7.6, 12, "#2F6FAE", None)),
         ((3.9, "yellow", "ink"), (6.7, "green", "ink"), (9.8, "blue", "white"))),
        ("red cabbage", tuple((a, b, CABBAGE[name], None) for a, b, name in JUICE),
         tuple(((a + b) / 2, name, "ink" if name in ("yellow", "pink") else "white") for a, b, name in JUICE)))


def mix(p, q, t):
    a, b = ([int(s[i:i + 2], 16) for i in (1, 3, 5)] for s in (p, q))
    return "#" + "".join(f"{round(x + t * (y - x)):02X}" for x, y in zip(a, b, strict=True))


@figure("p2-08-cabbage-spectrum", size=(FULL, 1.9), kind="graph", aspect="auto",
        alt="Three strips above one scale of pH from 2 to 12. Red cabbage is red up to 3, pink up to 5, purple to 7.5, "
            "blue around 8, green around 9 to 10, and yellow above. Bromothymol blue goes from yellow over green to "
            "blue between 5.8 and 7.6. Phenolphthalein has no colour up to 8.2 and is pink from 9.8 on.")
def cabbage_spectrum(c):
    pl.plot_frame(c, 2, 12, 0, 3, x="\\mathrm{pH}", xticks=range(2, 13), yticks=(), y="")
    for k, (name, pieces, words) in enumerate(DYES):
        y0, y1 = k + 0.14, k + 0.86
        for a, b, one, two in pieces:
            n = 1 if two is None else 24
            for i in range(n):
                xa, xb = a + (b - a) * i / n, min(b, a + (b - a) * (i + 1.3) / n)
                fill = one if two is None else mix(one, two, (i + 0.5) / n)
                c.path([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], closed=True, color=None, fill=fill)
        c.path([(2, y0), (12, y0), (12, y1), (2, y1)], closed=True, width=0.7)
        c.text((2, (y0 + y1) / 2), name, pos="left", gap=6)
        for x, word, shade in words:
            c.text((x, (y0 + y1) / 2), word, pos="center", tick=True, color=shade)
