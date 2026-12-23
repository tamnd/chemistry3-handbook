"""I2, Chapter 1, fig:wer-three. One salt, three drawings: two chains and the bracket."""

from _i2_01 import DOWN2, UP2, bracket_ions, chain, loose, page, panel, value
from _i2_complex import brackets, octahedron

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-three-ammonia-two-theories", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Three drawings of a cobalt with three ammonia and three nitrite. Left, a chain: two nitrite on the cobalt, blue, and one at the "
            "end of three ammonia, brown; it foretells 2 ions, about 100. Middle, a chain with arms of two, one and no ammonia: two nitrite are "
            "loose; it foretells 3 ions, about 235. Right, the bracket: all six at the cobalt; it foretells no ions, near 0.")
def three_ammonia_two_theories(c):
    page(c, FULL, 2.55)
    two = (value("Karbonatotetraminkobaltbromid", 500) + value("Erdmannsches Salz", 500)) / 2
    three = (value("Bromopurpureokobaltbromid", 500) + value("Xanthokobaltbromid", 500)) / 2
    assert round(two) == 100 and round(three) == 235 and bracket_ions(3, 3, 3) == 0
    boxes = ((0.1, 4.75, "the chain, after Werner", (0, 0, 3), "about 100"), (4.9, 9.1, "the chain, by Jørgensen", (0, 1, 2), "about 235"),
             (9.25, 13.36, "the bracket", None, "near 0"))
    for x0, x1, title, arms, mu in boxes:
        panel(c, x0, 0.1, x1, 6.35)
        mid, y = (x0 + x1) / 2, 3.6
        c.text((mid, 6.0), rf"\strut {title}", gap=0, color="muted")
        if arms:
            chain(c, x0 + (0.95 if arms[2] == 3 else 1.1), y, "Co", ("NO2",) * 3, arms, ways=(UP2, DOWN2, (1, 0)) if arms[1] == 0 else
                  ((0, 1), (0, -1), (1, 0)), step=0.84, r=0.37, rm=0.35)
            ions = 1 + loose(arms)
        else:
            octahedron(c, mid, y, "Co", ["NO2", "NH3", "NO2", "NH3", "NH3", "NO2"], s=1.12, r=0.37, m=0.33)
            brackets(c, mid, y, "", w=1.65, h=1.6)
            ions = 0
        c.text((mid, 1.15), rf"\strut foretells \textbf{{{ions if ions else 'no'} ions}}", gap=0)
        c.text((mid, 0.55), rf"\strut $\mu$ {mu}", gap=0)
