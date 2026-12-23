"""S13, Chapter 11, fig:fam-sodium-water-balls. Two atoms of sodium and two particles of water, before and after."""

from _s13_11 import ball

from chb.figlib import FULL, figure

BEFORE = {"Na": 2, "H": 4, "O": 2}
AFTER = {"Na": 2, "H": 2 * 1 + 2, "O": 2 * 1}
assert BEFORE == AFTER


@figure("s13-11-sodium-water-balls", size=(FULL, 2.5), panels=2, kind="particles",
        alt="Two boxes. Before: two sodium atoms and two water particles, each with one oxygen and two hydrogen atoms. After: two sodium ions with the charge plus, two hydroxide ions with the "
            "charge minus, and one pair of hydrogen atoms. Under both boxes the count is the same: two sodium, four hydrogen, two oxygen, and the total charge zero.")
def balls(a, b):
    for c, n in ((a, "before"), (b, "after")):
        c.view(0, 6.5, 0, 6.0)
        c.rounded_rect(0.2, 1.5, 6.3, 5.6, 0.1, color="ink", width=1.0)
        c.text((0.4, 5.25), n, pos="right", gap=0, size="footnotesize", color="mutedtext")
        c.text((3.25, 1.05), "Na 2,  H 4,  O 2", pos="center", size="footnotesize")
        c.text((3.25, 0.6), "charge 0", pos="center", size="footnotesize")
    for y in (4.3, 2.5):
        ball(a, 1.4, y, "Na", 0.44)
        for d in (-0.42, 0.42):
            ball(a, 4.5 + d, y - 0.36, "H", 0.26)
        ball(a, 4.5, y, "O", 0.4)
        ball(b, 1.2, y, "Na", 0.44, charge="+")
        ball(b, 3.2 + 0.52, y, "H", 0.26)
        ball(b, 3.2, y, "O", 0.4)
        b.text((4.02, y + 0.26), "−", pos="center")
    for d in (-0.22, 0.22):
        ball(b, 5.4 + d, 3.4, "H", 0.26)
