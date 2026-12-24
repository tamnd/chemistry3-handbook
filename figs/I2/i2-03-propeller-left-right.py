"""I2, Chapter 3, fig:cis-propeller. The ion with three en, measured, and its mirror image."""

from _i2_03 import ELEMENT, LEFT, RIGHTHAND, f, ion, page, panel, space

from chb.figlib import FULL, figure

SIZE = {"Co": 0.34, "N": 0.23, "C": 0.16}


@figure("i2-03-propeller-left-right", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="Two drawings of a cobalt ion with three en, seen along the axis of the propeller. In the left one, with the letter lambda, each blade "
            "goes against the clock from its near nitrogen to its far one. The right one, with the letter delta, is its mirror image.")
def propeller_left_right(c):
    page(c, FULL, 2.95)
    for k, (word, hue) in enumerate((("Λ", LEFT), ("Δ", RIGHTHAND))):
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.1, x + 3.27, 7.4)
        atoms, sticks, turn = ion("2200710", mirror=bool(k))
        assert (turn > 0) == (k == 0)
        space(c, (x, 4.05), [(p, e if e == "Co" else "", ELEMENT[e], SIZE[e]) for e, _, p in atoms],
              [(i, j, hue) for i, j in sticks], 0, 0, 0.0098)
        c.text((x, 0.85), rf"\strut\textbf{{{word}}}", gap=0, color=hue)
        c.text((x, 0.4), r"\strut " + ("measured" if k == 0 else "the mirror image"), gap=0, color="mutedtext")
