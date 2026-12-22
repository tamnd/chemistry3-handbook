"""P1, Chapter 11, fig:sha-problem-seven. Two ways to place seven groups, for a problem."""

from _p1_11f import CUBE, FIVE_RING

from chb.figlib import WIDE, domains, figure, models


@figure("p1-11-problem-seven", size=(WIDE, 2.2), panels=2, share=False, kind="molecule-3d",
        alt="Left an atom A with one X above, one below and five on a flat ring round it. Right an atom A with seven X at "
            "seven of the eight corners of a cube; one corner in front is empty.")
def problem_seven(a, b):
    domains.groups(a, 7, places=FIVE_RING, turn=8, tilt=22, scale=0.9)
    a.caption = "one above, one below, five round"
    view = {"turn": 24, "tilt": 18, "scale": 0.9}
    corners = [1.5 * p for p in CUBE]
    for i, p in enumerate(corners):
        for q in corners[i + 1:]:
            if sum(abs(p - q) > 1e-9) == 1:
                b.segment(*(models._place(x, at=(0, 0), **view)[0] for x in (p, q)), color="muted", width=0.6, layer=0)
    domains.groups(b, 7, places=CUBE[1:], **view)
    b.caption = "a cube with one empty corner"
