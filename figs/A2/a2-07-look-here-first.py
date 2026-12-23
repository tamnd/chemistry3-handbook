"""A2, Chapter 7, fig:shi-look-here-first. A proton in a thick cloud, and one whose cloud a neighbour pulls away."""

from _a2_07 import CLOUD, FIELD, FULL, GREY, PROTON, STRUT, figure, page, proton_in_cloud, tint


@figure("a2-07-look-here-first", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="On the left a proton sits in the middle of a dark thick cloud. On the right a proton sits in a thin pale cloud, and beside it "
            "stands a large atom, with arrows that lead from the cloud to the atom.")
def look(c):
    page(c, FULL, 2.35)
    c.rounded_rect(0.05, 0.05, 6.4, 5.9, 0.15, color=GREY, width=0.8, fill="white")
    c.rounded_rect(7.05, 0.05, 13.4, 5.9, 0.15, color=GREY, width=0.8, fill="white")
    proton_in_cloud(c, 3.2, 3.25, 1.75, 1.0)
    proton_in_cloud(c, 9.0, 3.25, 1.45, 0.3)
    c.circle((11.9, 3.25), 1.05, color=FIELD, fill=tint(FIELD, 0.7), width=1.0)
    c.text((11.9, 3.25), STRUT + "neighbour")
    for d in (-0.75, 0, 0.75):
        c.arrow((9.75 if d == 0 else 9.55, 3.25 + d), (10.75, 3.25 + 0.6 * d), color=CLOUD, width=1.4)
    c.text((3.2, 0.95), STRUT + "thick cloud")
    c.text((3.2, 0.5), STRUT + "the proton is well covered", color="mutedtext")
    c.text((10.2, 0.95), STRUT + "thin cloud")
    c.text((10.2, 0.5), STRUT + "the proton stands in the open", color="mutedtext")
    c.arrow((5.6, 5.3), (3.32, 3.4), color=PROTON, width=1.0)
    c.text((5.55, 5.45), STRUT + "proton", color=PROTON, pos="left", gap=0)
