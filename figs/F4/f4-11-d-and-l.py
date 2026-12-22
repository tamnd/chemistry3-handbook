"""F4, Chapter 11, fig:han-d-l. D and L by comparison with glyceraldehyde, for a sugar and for an amino acid."""

from _f4_06 import cross, ladder
from _f4_11 import GOOD, letter, molecules, note, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-d-and-l", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Four crosses. D-glyceraldehyde with OH at the right. D-glucose, whose lowest rung has OH at the right too. L-glyceraldehyde with OH at "
            "the left. L-alanine with COOH above and NH2 at the left. A band marks the rung that is compared.")
def d_and_l(c):
    page(c, FULL, 2.75)
    d, el = molecules.structure("structures/glyceraldehyde-d.yaml"), molecules.structure("structures/glyceraldehyde-l.yaml")
    chain = (2, 3, 5)
    assert ladder("structures/glyceraldehyde-d.yaml", chain) == ["right"] and letter(d, 3) == "R"
    assert ladder("structures/glyceraldehyde-l.yaml", chain) == ["left"] and letter(el, 3) == "S"
    sugar = ladder("structures/glucose-open.yaml", (2, 3, 5, 7, 9, 11))
    assert sugar == ["right", "left", "right", "right"]
    assert ladder("structures/alanine-l.yaml", (4, 2, 1)) == ["left"]
    y = 2.2
    cross(c, (1.6, y), [("H", "OH")], "CHO", "CH2OH", arm=0.75, step=0.85, stress=(0,))
    cross(c, (4.9, y + 3 * 0.85), [("H", "OH") if w == "right" else ("OH", "H") for w in sugar], "CHO", "CH2OH", arm=0.75, step=0.85, stress=(3,))
    cross(c, (8.5, y), [("OH", "H")], "CHO", "CH2OH", arm=0.75, step=0.85, stress=(0,))
    cross(c, (11.8, y), [("NH2", "H")], "COOH", "CH3", arm=0.75, step=0.85, stress=(0,))
    for x, name in ((1.6, "D-glyceraldehyde"), (4.9, "D-glucose"), (8.5, "L-glyceraldehyde"), (11.8, "L-alanine")):
        note(c, (x, 0.5), name, "ink")
    c.segment((6.75, 0.3), (6.75, 6.6), color="light", width=0.8)
    c.text((1.6, 4.4), "group at the right", color=GOOD, size="small")
    c.text((10.15, 4.4), "group at the left", color=GOOD, size="small")
