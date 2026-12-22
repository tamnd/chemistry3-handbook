"""F4, Chapter 6, fig:dep-recall. Butane with all letters, in short, and as a skeleton: a reminder of Chapter 5."""

from _f4_06 import page

from chb.figlib import FULL, figure, molecules

BUTANE = molecules.structure("structures/butane.yaml")


@figure("f4-06-butane-to-skeleton", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Butane in three drawings. First with a letter for each of its 4 carbon and 10 hydrogen atoms. Then a zigzag of "
            "three lines with the letters CH3, CH2, CH2 and CH3. Then the zigzag without letters: two ends and two corners.")
def butane_to_skeleton(c):
    page(c, FULL, 1.75)
    xs = [0.95 + 0.78 * k for k in range(4)]
    for x in xs:
        c.text((x, 2.5), "C")
        for y in (3.3, 1.7):
            c.text((x, y), "H")
            c.segment((x, 2.5 + (0.24 if y > 2.5 else -0.24)), (x, y + (-0.24 if y > 2.5 else 0.24)))
    for a, b in zip([0.2, *xs], [*xs, 4.07], strict=True):
        c.segment((a + 0.18, 2.5), (b - 0.18, 2.5))
    c.text((0.2, 2.5), "H")
    c.text((4.07, 2.5), "H")
    molecules.skeletal(c, BUTANE, at=(5.7, 2.25), bond=1.0, letters="all")
    d = molecules.skeletal(c, BUTANE, at=(10.0, 2.25), bond=1.0)
    c.text(d.at[0] + (0, -0.35), "end")
    c.text(d.at[1] + (0, 0.35), "corner")
    c.text(d.at[2] + (0, -0.35), "corner")
    c.text(d.at[3] + (0, 0.35), "end")
    for x, words in ((2.12, "every atom"), (6.9, "groups"), (11.3, "the skeleton")):
        c.text((x, 0.55), words, color="mutedtext")
