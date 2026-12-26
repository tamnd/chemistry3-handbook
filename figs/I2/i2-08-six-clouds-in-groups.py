"""I2, Chapter 8, fig:mlo-six-sums. The six sums of six round clouds, in groups of one, three and two."""

from _i2_08 import page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-six-clouds-in-groups", size=(FULL, 3.55), aspect="auto", kind="orbital",
        alt="Six drawings of six round clouds round a metal. Group of one: all six plus. Group of three: a plus and a minus across from each other, on x, on y and on "
            "z, the other four empty. Group of two: plus on x and minus on y; and strong plus above and below with weak minus on the four sides.")
def six_clouds_in_groups(c):
    page(c, FULL, 3.55)
    s = sums()
    spots = {"s": (2.6, 7.05), "x2-y2": (7.3, 7.1), "z2": (11.2, 7.1), "px": (2.1, 2.55), "py": (6.7, 2.55), "pz": (11.2, 2.55)}
    say = {"s": "all alike", "x2-y2": r"like $x^2-y^2$", "z2": r"like $z^2$", "px": "like $x$", "py": "like $y$", "pz": "like $z$"}
    for a, b, y0, y1, words in ((0.15, 4.45, 4.75, 8.95, "group of 1"), (4.6, 13.3, 4.75, 8.95, "group of 2"), (0.15, 13.3, 0.1, 4.55, "group of 3")):
        c.rounded_rect(a, y0, b, y1, 0.14, color="light", width=1.0)
        c.text((a + 0.2, y1 - 0.3), r"\strut \textbf{" + words + "}", pos="right", gap=0, color="muted")
    for name, o in spots.items():
        scene(c, o, 0.98, None, s[name], turn=25, tilt=18, reach=1.45, r=0.33, axes=1.5, empty=True, metal=0.1)
        c.text((o[0] + 0.45, o[1] - 1.85), r"\strut " + say[name], pos="right", gap=0, color="muted")
