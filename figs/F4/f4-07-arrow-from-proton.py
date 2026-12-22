"""F4, Chapter 7, fig:arr-arrow-from-proton. The arrow that starts at the proton, and what stands at each tail."""

from _f4_arrows import WRONG, bent, put
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules

H = 1.6


@figure("f4-07-arrow-from-proton", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left, wrong: a curved arrow from the hydrogen atom of acetic acid to the oxygen atom of the hydroxide ion, struck "
            "through; at its tail there are 0 electrons to take along. Right: two arrows, each with 2 electrons at its tail.")
def arrow_from_proton(c):
    page(c, FULL, H)
    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    y = 2.35
    c.segment((6.75, 0.3), (6.75, 3.8), color="light", width=0.8)
    for x, good in ((0.25, False), (7.0, True)):
        d, at = put(c, step, 1, x, y, bond=1.02, arrows=good, letters=(1,))
        if not good:
            h, o = at(5), at(6)
            pts = bent(c, (h[0] + 0.03, h[1] + 0.2), (o[0] - 0.12, o[1] + 0.42), 0.42, WRONG, width=1.1)
            cross(c, *pts[14], r=0.13)
        (hook if good else cross)(c, x + 0.3, 0.45)
        c.text((x + 0.65, 0.45), "2 electrons at each tail" if good else "0 electrons at the tail", pos="right", gap=0,
               color="accent" if good else WRONG)
