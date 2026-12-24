"""O3, Chapter 1: marked oxygen."""

from _o3_01 import ESTER, FLAT, IN, OUT, general, heavy, page, two

from chb.figlib import FULL, figure


@figure("o3-01-marked-oxygen", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Two frames with an ester and a hydroxide ion. In the first experiment the oxygen atom of the hydroxide has the small "
            "number 18. In the second experiment the oxygen atom between the C=O and the ethyl group has it.")
def marked_oxygen(c):
    page(c, FULL, 1.95)
    for x0, y0, w, h in two(c, 0.12, 0.2, 13.35, 3.95, ("first experiment", "second experiment"), 0.35):
        first = x0 < 5
        d, at = general(c, ESTER, FLAT, x0 + 0.35, y0 + 2.15, bond=0.95, colours={6: OUT})
        e, on = general(c, "[OH-:2]", {2: (0, 0)}, x0 + 5.15, y0 + 2.2, colours={2: IN})
        heavy(c, on(2) if first else at(6), side=(-0.08, 0.45) if first else (0.02, -0.46))
