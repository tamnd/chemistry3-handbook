"""S14, Chapter 9, fig:gec-lean-together. Even clouds, a lean that the neighbour follows, and the same at twice the distance. The moving
figure is interactive/clouds-lean, and the rule is the same: the lean of the neighbour falls with the cube of the distance."""

from _s14 import PULL, page
from _s14_09 import cloud

from chb.figlib import FULL, figure

APART, R = 1.7, 0.75


def follow(lean, times):
    """The lean of the neighbour and the energy of the pull, both as a part of those at the start."""
    right = lean / times ** 3
    return right, lean * right / times ** 3


assert follow(1, 1) == (1, 1) and round(100 * follow(1, 2)[1], 1) == 1.6 and round(100 * follow(1, 2)[0], 1) == 12.5


@figure("s14-09-lean-together", size=(FULL, 1.75), kind="orbital",
        alt="Three pairs of atoms. Left: both clouds are even, and there is no pull. Middle: both clouds lean to the left, a minus end looks at a plus end, and long "
            "arrows show the pull. Right: at twice the distance the second cloud leans hardly at all, and only 1.6 of 100 parts of the energy are left.")
def lean(c):
    page(c, FULL, 1.75)
    for mid, times, left, words in ((2.0, 1, 0.0, "even: no pull"), (6.05, 1, 1.0, "near: 100 parts"), (10.95, 2, 1.0, "twice as far: 1.6 parts")):
        right, energy = follow(left, times)
        for s, part in ((-1, left), (1, right)):
            x = mid + s * times * APART / 2
            cloud(c, (x, 2.05), r=R, lean=0.8 * part, turn=180, signs=part > 0.5)
            if energy > 0.5:
                c.arrow((x, 3.25), (x - 0.75 * s * energy, 3.25), color=PULL, width=1.8)
        c.text((mid, 0.55), words, size="small")
        if energy:
            c.text((mid, 3.85 if energy > 0.5 else 3.25), "the pull" if energy > 0.5 else "next to nothing", size="small", color=PULL)
    for x in (4.05, 8.05):
        c.segment((x, 0.4), (x, 4.0), color="light", width=0.8)
