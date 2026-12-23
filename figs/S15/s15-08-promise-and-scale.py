"""S15, Chapter 8, fig:yld-promise-and-scale. The sum on paper comes before, and the scale comes later."""

from _s15 import MARK, page, pocket_scale
from _s15_08 import M, heap, paper

from chb.figlib import FULL, figure, tint

assert f"{100 * M['CaO'] / M['CaCO3']:.1f}" == "56.0"


@figure("s15-08-promise-and-scale", size=(FULL, 1.95), kind="drawing",
        alt="Left, before: a sheet of paper with a pencil and the sum, 100 kg of CaCO3 give 56.0 kg of CaO. An arrow of time goes to the right. Right, later: a scale with a white heap shows 50.4 kg.")
def f(c):
    page(c, FULL, 1.95)
    c.text((3.0, 4.6), "before: the promise", size="large")
    paper(c, 3.0, 2.75, 4.9, 2.6, (r"$\mathrm{CaCO_3 \to CaO + CO_2}$", "100 kg of limestone give", "56.0 kg of lime"))
    a, b = (4.55, 1.05), (5.9, 2.3)                # the pencil
    n = (0.09, -0.1)
    c.path([(a[0] + 0.2 - n[0], a[1] + 0.19 - n[1]), (b[0] - n[0], b[1] - n[1]), (b[0] + n[0], b[1] + n[1]), (a[0] + 0.2 + n[0], a[1] + 0.19 + n[1])], closed=True, width=0.8, fill=tint("#D4A017", 0.4))
    c.path([(a[0] + 0.2 - n[0], a[1] + 0.19 - n[1]), a, (a[0] + 0.2 + n[0], a[1] + 0.19 + n[1])], closed=True, width=0.8, fill="white")
    c.text((10.7, 4.6), "later: what is made", size="large")
    y = pocket_scale(c, 10.7, 1.45, "50.4 kg", 3.8)
    heap(c, 10.7, y, 2.9, 1.25)
    c.arrow((0.6, 0.6), (12.9, 0.6), color=MARK, width=1.4)
    c.text((6.75, 0.28), "time", color=MARK)
