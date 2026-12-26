"""O3, Chapter 5, fig:hid-marked-chloride. A cation goes home with a marked chloride."""

from _o3 import GREY, HEAVY, IN, STRUT, tint
from _o3_05 import cation, closed, leaver, page

from chb.figlib import FULL, figure


@figure("o3-05-marked-chloride-returns", size=(FULL, 2.2), kind="particles",
        alt="Three pictures from left to right. The compound R-Cl opens. The cation stands between an ordinary chloride and two marked chloride ions with the mass number 37. The compound is closed again and carries the marked chloride.")
def views(c):
    page(c, FULL, 2.2)
    heavy = r"$^{37}\mathrm{Cl}^{-}$"
    for k, title in enumerate(("the bond opens", "a cation, and many partners", "closed again")):
        x0 = 0.2 + 4.45 * k
        c.rounded_rect(x0, 0.95, x0 + 4.15, 4.6, 0.12, color=GREY, width=0.8, fill=tint(IN, 0.95))
        c.text((x0 + 2.07, 4.95), STRUT + title)
        for x, y in (((0.75, 3.95), (3.4, 1.6)), ((0.75, 3.95), (3.4, 1.6)), ((0.75, 3.95),))[k]:
            leaver(c, x0 + x, y, heavy, HEAVY, 0.42)
        if k == 0:
            closed(c, x0 + 1.95, 2.85, r=0.42)
        if k == 1:
            cation(c, x0 + 1.75, 2.75, 0.42)
            leaver(c, x0 + 3.35, 3.75, r=0.42)
            c.arrow((x0 + 2.95, 1.9), (x0 + 2.2, 2.45), color=HEAVY, width=1.3)
        if k == 2:
            closed(c, x0 + 2.05, 2.6, r"$^{37}\mathrm{Cl}$", HEAVY, 0.42)
            leaver(c, x0 + 3.4, 3.85, r=0.42)
        if k < 2:
            c.arrow((x0 + 4.17, 2.75), (x0 + 4.43, 2.75), color="ink", width=1.4)
    c.text((6.73, 0.5), STRUT + "the old substance, with a new mark, and no product", color=HEAVY)
