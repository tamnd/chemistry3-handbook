"""O3, Chapter 11, fig:ipr-cluster-by-cluster. The computed energies of the loose complex and of the pass for hydroxide with 1, 2, 3 water molecules and in smooth water."""

from _o3_11 import GREY, INKS, STRUT, hills, page, pl, words
from chb.figlib import FULL, figure


@figure("o3-11-cluster-by-cluster", size=(FULL, 2.75), kind="energy-profile",
        alt="Four small energy curves that start at zero. With one water molecule the loose complex is at minus 60 and the pass at minus 47 kilojoules per mole, with two at minus 49 and minus 21, with three at minus 36 and plus 14, and in smooth water at 0 and plus 28.")
def views(c):
    page(c, FULL, 2.75)
    f = pl.Frame(c, (0, 12), (-78, 40), box=(1.6, 0.95, 13.1, 5.6))
    f.axes("", "", "", "", xticks=(), yticks=(-60, -40, -20, 0, 20, 40), over=0.2, grid=False)
    words(c, 0.3, 6.25, "energy, kJ/mol")
    c.path([tuple(f(0, 0)), tuple(f(12, 0))], color=GREY, width=0.8, dash="dotted")
    for k, (loose, top) in enumerate(((-60, -47), (-49, -21), (-36, 14), (-0.4, 28))):
        x = 0.2 + 3 * k
        ink = INKS[(0, 0, 0, 1)[k]]
        hills(c, f, ((x, 0), (x + 0.4, 0), (x + 1.25, loose), (x + 2.1, top), (x + 2.7, top - 22)), ink, 1.6)
        c.text((f(x + 1.25, 0)[0], f(0, loose)[1] - 0.28), "0" if k == 3 else f"$-${-loose}", color="mutedtext")
        c.text((f(x + 2.1, 0)[0], f(0, top)[1] + 0.28), f"$-${-top}" if top < 0 else f"$+${top}", color=ink)
        c.text((f(x + 1.4, 0)[0], 0.5), STRUT + ("1 water", "2 waters", "3 waters", "smooth water")[k])
