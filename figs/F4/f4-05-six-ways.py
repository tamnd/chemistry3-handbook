"""F4, Chapter 5, fig:ske-six-ways. Caffeine in six kinds of drawing. The moving twin fades the letters in and out."""

from _f4_skel import page, skeleton, spheres, sticks, whole

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
CAFFEINE = molecules.structure("structures/caffeine.yaml")
assert CAFFEINE.formula == "C8H10N4O2"
X, HIGH, LOW = (2.24, 6.73, 11.22), 6.95, 2.45


@figure("f4-05-six-ways", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Caffeine in six ways. The molecular formula C8H10N4O2. All 24 atoms with letters and bonds. Letters for the atoms that are "
            "not hydrogen, with the hydrogens written beside them, as CH3. The skeleton: two rings of lines, four N and two O. A model with "
            "balls and sticks. A model with full balls that touch.")
def six_ways(c):
    page(c, FULL, 3.6)
    c.label((X[0], HIGH), r"\mathrm{C_8H_{10}N_4O_2}", pos="center")
    whole(c, CAFFEINE, (X[1], HIGH), bond=0.6)
    skeleton(c, CAFFEINE, (X[2], HIGH), bond=0.8, letters="all")
    skeleton(c, CAFFEINE, (X[0], LOW))
    sticks(c, CAFFEINE, (X[1], LOW), scale=0.5)
    spheres(c, CAFFEINE, (X[2], LOW), scale=0.33)
    for x, high, low in zip(X, ("the counts", "every atom", "groups in letters"),
                            ("the skeleton", "balls and sticks", "full balls"), strict=True):
        c.text((x, 4.95), r"\strut " + high, color="mutedtext")
        c.text((x, 0.32), r"\strut " + low, color="mutedtext")
