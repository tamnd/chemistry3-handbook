"""S13, Chapter 6, fig:tea-why-the-next-costs-more. Each electron leaves a larger charge behind."""

from _s13 import ELECTRON, electron, page
from _s13_06 import PRICES, core, crowd, eV

from chb.figlib import FULL, figure

STEPS = ((10, "+1"), (9, "+2"), (8, "+3"))


@figure("s13-06-why-the-next-costs-more", size=(FULL, 2.6), kind="particles",
        alt="Three pictures side by side. In each one the nucleus has 11 plus and one electron leaves. In the first, ten electrons "
            "stay and the charge that is left is plus 1. In the second, nine stay and plus 2 is left. In the third, eight stay and "
            "plus 3 is left. The prices are 5.14, 47.3 and 71.6 electronvolts.")
def next_one(c):
    page(c, FULL, 2.6)
    for k, (n, q) in enumerate(STEPS):
        x = 0.2 + 4.5 * k
        crowd(c, x + 1.35, 4.2, n, 1.15, hole=0.5, r=0.12)
        core(c, x + 1.35, 4.2, 11, r=0.36)
        electron(c, x + 3.85, 4.2, 0.15)
        c.arrow((x + 2.65, 4.2), (x + 3.6, 4.2), color=ELECTRON, width=1.4)
        c.text((x + 1.35, 5.9), f"{n} stay behind")
        c.text((x + 2.0, 2.3), f"left behind: {q}")
        c.label((x + 2.0, 1.5), rf"E_{k + 1} = {eV(PRICES['Na'][k])}\ \mathrm{{eV}}", pos="center")
    c.text((6.73, 0.5), "The nucleus is the same in all three.")
