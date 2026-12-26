"""O3, Chapter 4, fig:sup-overlap. Five invented dyes that hand the acidity function on. The curves are the definition of H0; the five numbers are invented."""

from _o3_04 import IN, OUT, RICH, model, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = 2.9
DYES = ((1.0, IN, "solid"), (-0.8, OUT, "dashed"), (-2.6, "#0F6868", "dash dot"), (-4.3, RICH, "solid"), (-6.1, "#6B4E8A", "dashed"))


@figure("o3-04-indicators-overlap", size=(FULL, H), kind="graph",
        alt="A model: five S-shaped curves for five dyes, share with the proton in percent against the acidity function from 4 down to -9. Each curve rises from 0 to 100 percent "
            "over about two units, and each next one starts before the last one is full.")
def chain(c):
    page(c, FULL, H)
    f = pl.Frame(c, (-4, 9), (0, 100), box=(1.4, 1.15, 13.0, 6.5))
    f.axes("", "", xticks=(), yticks=range(0, 101, 25), grid=False)
    for h in range(4, -10, -1):
        x, y = f.pts([-h], [0])[0]
        c.segment((x, y), (x, y - 0.1), color="ink", width=0.8)
        if h % 2 == 0:
            words(c, x, y - 0.35, f"${h}$", "mutedtext")
    words(c, 7.2, 0.3, r"$H_0$ (to the right: stronger acid)")
    words(c, 0.2, 6.95, "share with the proton, in percent", pos="right")
    for k, (pk, ink, dash) in enumerate(DYES):
        f.curve(lambda x, pk=pk: 100 / (1 + 10 ** (-x - pk)), -4, 9, color=ink, width=1.4, dash=dash)
        words(c, *f.pts([-pk + 0.12], [50])[0], f"{k + 1}", ink, "right")
    model(c, 13.1, 6.95)
