"""S13, Chapter 7, fig:roo-lab-hits-per-ring. The 60 simulated drops of the home lab, for each ring and for the same area."""

from _s13 import page
from _s13_07_lab import CLOSE, hits

from chb.figlib import FULL, figure, tint

PANELS = ((0.9, r"\strut hits in the ring", hits()[:5], 20, (0, 5, 10, 15, 20), "#1D4ED8"),
          (7.7, r"\strut hits for 100 $\mathrm{cm^2}$", CLOSE, 42.44, (0, 10, 20, 30, 40), "#B45309"))


@figure("s13-07-lab-hits-per-ring", size=(FULL, 2.3), kind="graph",
        alt="Two bar graphs for rings 1 to 5. Left, hits in the ring: 12, 20, 17, 8 and 3, so ring 2 is the highest. Right, hits for 100 square centimetres: "
            "42, 24, 12, 4 and 1, so ring 1 is the highest and the bars only fall.")
def bars(c):
    page(c, FULL, 2.3)
    y0, h, step, w = 1.05, 3.75, 1.0, 0.68
    for x0, title, values, top, ticks, colour in PANELS:
        c.segment((x0, y0), (x0 + 5.2, y0), color="ink", width=0.8)
        c.segment((x0, y0), (x0, y0 + h + 0.2), color="ink", width=0.8)
        for v in ticks:
            y = y0 + h * v / top
            c.segment((x0 - 0.1, y), (x0, y), color="ink", width=0.7)
            c.label((x0 - 0.1, y), str(v), pos="left", size="footnotesize", tick=True)
        best = max(range(5), key=lambda k: values[k])
        for k, v in enumerate(values):
            x = x0 + 0.65 + step * k
            c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h * v / top), (x - w / 2, y0 + h * v / top)], closed=True, color=colour,
                   width=1.6 if k == best else 0.8, fill=tint(colour, 0.45 if k == best else 0.8), layer=1)
            c.label((x, y0 + h * v / top), str(round(v)), pos="above", gap=2, size="footnotesize")
            c.label((x, y0), str(k + 1), pos="below", gap=3, size="footnotesize", tick=True)
        c.text((x0 + 2.65, 0.3), "ring", pos="center")
        c.text((x0 + 2.65, y0 + h + 0.72), title, pos="center")
