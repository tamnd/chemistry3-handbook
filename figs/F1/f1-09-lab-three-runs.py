"""F1, Chapter 9, fig:eig-lab-runs. The three starts of the home lab, seen from above."""

from _f1_09 import FIRST, SECOND

from chb.figlib import FULL, figure


@figure("f1-09-lab-three-runs", size=(FULL, 1.75), panels=3, kind="drawing",
        alt="Three pictures from above, each with a string from left to right and two bags below it. In the first both bags have an arrow to "
            "you, in the second the left one has an arrow to you and the right one an arrow away from you, and in the third only the left "
            "one has an arrow and a hand holds the right one still.")
def lab_three_runs(*cs):
    for c, go, words in zip(cs, ((-1, -1), (-1, 1), (-1, 0)), ("together", "against each other", "one of them"), strict=True):
        c.path([(-2.0, 0), (2.0, 0)], color="muted", width=1.4)
        for x in (-2.0, 2.0):
            c.path([(x, -0.35), (x, 0.35)], color="ink", width=2.0)
        for x, s, k in zip((-0.6, 0.6), go, (FIRST, SECOND), strict=True):
            c.circle((x, 0), 0.17, color="muted", width=0.7, fill="white" if s else k, dash="dotted" if s else "solid")
            if s:
                c.arrow((x, 0.28 * s), (x, 0.85 * s), color=k, width=1.4)
                c.circle((x, 1.05 * s), 0.17, color=k, fill=k)
            else:
                c.text((x + 0.25, -0.35), "at rest", pos="right", gap=0, color=k)
        c.view(-2.2, 2.2, -1.5, 1.35)
        c.caption = words
