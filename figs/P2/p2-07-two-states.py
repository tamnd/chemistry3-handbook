"""P2, Chapter 7, fig:cat-two-states. The pocket is free or busy. One way in and two ways out keep the balance."""

from _p2_07 import MARK, PEROXIDE, RED, YEAST, blob

from chb.figlib import FULL, figure, tint

SUGAR = "#2F6DB5"
IN, BACK_OUT, DONE = 5, 2, 3                           # sugar molecules in the same time, an example
assert IN == BACK_OUT + DONE


def enzyme(c, x, y, full):
    c.path(blob(x, y, 3.0, 2.5, seed=3), closed=True, color=YEAST, width=1.1, fill=tint(YEAST, 0.65))
    c.circle((x, y + 0.75), 0.52, color=YEAST, width=1.0, fill=SUGAR if full else "white")


@figure("p2-07-two-states", size=(FULL, 2.05), kind="drawing",
        alt="Left an enzyme with an empty pocket, E. Right the same enzyme with a sugar molecule in it, ES. An arrow with k1 times S leads from E to ES, 5 in a second. "
            "Two arrows lead back: k minus 1, where the sugar comes out unchanged, 2 in a second, and k cat, where products come out, 3 in a second.")
def two_states(c):
    enzyme(c, 1.6, 0, False)
    enzyme(c, 13.6, 0, True)
    c.text((1.6, -1.45), "E, free", pos="below", gap=3)
    c.text((13.6, -1.45), "ES, busy", pos="below", gap=3)
    for y, colour, there, sign, words in ((1.25, SUGAR, True, r"k_1[\mathrm{S}]", f"{IN} go in"),
                                          (0.0, RED, False, r"k_{-1}", f"{BACK_OUT} come out unchanged"),
                                          (-1.25, MARK, False, r"k_\mathrm{cat}", f"{DONE} come out as products")):
        a, b = (3.6, y), (11.6, y)
        c.arrow(*((a, b) if there else (b, a)), color=colour, width=1.5)
        c.label((5.2, y), sign, pos="above", color=colour, gap=3)
        c.text((8.7, y), words, pos="above", color=colour, gap=3)
    assert PEROXIDE
