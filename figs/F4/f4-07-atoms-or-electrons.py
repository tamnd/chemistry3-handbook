"""F4, Chapter 7, fig:arr-atoms-or-electrons. One step drawn twice: the way of the proton, and the arrows of the pairs."""

from _f4_arrows import put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 2.2


@figure("f4-07-atoms-or-electrons", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The same acetic acid and hydroxide ion twice. Above: a long gray arrow to the right shows the way of the proton. "
            "Below: a curved arrow from a lone pair of the hydroxide ion to the left, toward the proton, and a second one from the "
            "bond of oxygen and hydrogen to the oxygen atom.")
def atoms_or_electrons(c):
    page(c, FULL, H)
    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    x = 5.3
    c.segment((0.3, 2.8), (13.1, 2.8), color="light", width=0.8)
    for y, words, note, arrows in ((4.2, "the proton moves", "to the right", False), (1.2, "two pairs move", "to the left", True)):
        c.text((0.3, y + 0.25), words, pos="right", gap=0)
        c.text((0.3, y - 0.25), note, pos="right", gap=0, color="muted")
        d, at = put(c, step, 1, x, y, bond=1.2, arrows=arrows, letters=(1,))
        if not arrows:
            h, o = at(5), at(6)
            assert o[0] > h[0]
            c.path([(h[0] + 0.05, h[1] + 0.62), (o[0] - 0.75, o[1] + 0.62)], color="muted", width=3.2, arrow="->")
