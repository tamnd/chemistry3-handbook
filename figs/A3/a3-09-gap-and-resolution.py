"""A3, Chapter 9, fig:clm-gap. Two equal hills with a resolution of 0.75, 1.0 and 1.5."""

from _a3_09 import FIRST, GREY, SECOND, hills, np, page, peak, pl, spot, words
from chb.figlib import FULL, figure

H = 2.7


@figure("a3-09-gap-and-resolution", size=(FULL, H), kind="graph",
        alt="Three panels with two equal hills each. With a resolution of 0.75 the valley is shallow and 6.7 percent of each hill lie beyond the "
            "middle. With 1.0 the valley is deep and it is 2.3 percent. With 1.5 the line comes down to the base and it is 0.13 percent.")
def draw(c):
    page(c, FULL, H)
    for k, (r, share) in enumerate(((0.75, "6.7"), (1.0, "2.3"), (1.5, "0.13"))):
        x = 0.35 + 4.4 * k
        f = pl.Frame(c, (-6, 6), (0, 1.15), box=(x, 1.6, x + 4.0, 5.2))
        hills(c, f, (-6, 6), [(-2 * r, 1, 1, 0, FIRST), (2 * r, 1, 1, 0, SECOND)])
        t = np.linspace(-6, 6, 200)
        for m, ink, dash in ((-2 * r, FIRST, "solid"), (2 * r, SECOND, "dashed")):
            c.path(f.pts(t, peak(t, m, 1)), color=ink, width=0.8, dash=dash)
        c.segment(spot(f, 0, 0), spot(f, 0, 1.12), color=GREY, width=0.8, dash="dashed")
        words(c, x + 2.0, 5.95, rf"$R_\mathrm{{s}} = {r if r != 1 else '1.0'}$")
        words(c, x + 2.0, 1.1, rf"{share}\,\% of each hill")
        words(c, x + 2.0, 0.65, "beyond the middle", "mutedtext")
