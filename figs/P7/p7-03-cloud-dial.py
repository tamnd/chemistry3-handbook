"""P7, Chapter 3, fig:com-cloud-dial. Minus and plus ions near a plus ion, compared with far away, in three solutions."""

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_03 import bend, thick

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("p7-03-cloud-dial", size=(FULL, 2.55), kind="graph",
        alt="Three graphs for 0.001, 0.01 and 0.1 mol/kg against the distance from 0 to 10 nm. In each the curve of the minus ions comes down to 1 "
            "from above and the curve of the plus ions comes up to 1 from below. The shaded gap between them reaches far at 0.001 and only about "
            "2 nm at 0.1 mol/kg.")
def dial(c):
    page(c, FULL, 2.55)
    for k, (m, words) in enumerate(((0.001, "0.001 mol/kg"), (0.01, "0.01 mol/kg"), (0.1, "0.1 mol/kg"))):
        x0, lam = 1.0 + 4.3 * k, thick(m)
        f = ph.Frame(c, (0, 10), (0, 2), box=(x0, 1.3, x0 + 3.5, 5.1))
        f.axes("", "", "", "", xticks=(0, 5, 10), yticks=(0, 1, 2), over=0.12)
        r0 = next(r / 1000 for r in range(100, 2000) if bend(r / 1000, lam) <= 0.95)
        up = f.fn(lambda r, lam=lam: 1 + bend(r, lam), r0, 10)
        low = f.fn(lambda r, lam=lam: 1 - bend(r, lam), r0, 10)
        c.path([*up, *low[::-1]], closed=True, color=None, fill=tint(ANION, 0.88), layer=BACK)
        c.path(up, color=ANION, width=1.3)
        c.path(low, color=CATION, width=1.3, dash="dashed")
        c.segment(f(lam, 0), f(lam, 2), color="muted", width=0.8, dash="dotted")
        c.text((x0 + 1.75, 5.65), STRUT + words)
        c.label(f(lam, 1.8), r"\lambda_\mathrm{D}", pos="left" if m == 0.001 else "right", gap=2)
        if k == 1:
            c.text(f(3.7, 1.45), STRUT + "minus ions", pos="right", color=ANION, gap=0)
            c.text(f(3.7, 0.55), STRUT + "plus ions", pos="right", color=CATION, gap=0)
    c.text((7.05, 0.45), STRUT + "distance from the plus ion, nm")
    c.text((0.35, 6.2), STRUT + "ions, compared with far away", pos="right", gap=0)
