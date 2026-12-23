"""A2, Chapter 9, fig:exh-nine-sheet. The measured sheet of 2-phenylethanol in heavy water with the steps of its areas."""

from _a2_09 import AXIS, FULL, GREY, STRUT, WIDE, Sheet, areas, draw, figure, page, stairs, trace


@figure("a2-09-nine-of-ten", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="A proton spectrum from 8 to 2 ppm with three signals: near 7.3 with the area 3.2, at 3.83 with the area 2.0 and at 2.85 with the area 2.0. "
            "Near 4.8 lies a small bent piece with the word water. Above it stands the skeleton of 2-phenylethanol.")
def nine(c):
    page(c, FULL, 3.0)
    s = Sheet(c, (0.3, WIDE - 0.3, 1.25, 7.0), 8, 2, "proton", range(2, 9), AXIS, mark=False)
    trace(c, s, 659, cut=1.0, top=0.5)
    stairs(c, s, areas(659), 0.56, 0.86)
    s.name(4.8, 0.08, "water", colour=GREY)
    draw(c, "2-phenylethanol", s.x(5.35), s.y(0.3), bond=0.62)
    for at, up, w in ((7.34, 0.31, "ring"), (3.83, 0.54, r"CH$_2$ at O"), (2.85, 0.45, r"CH$_2$ at the ring")):
        c.text((s.x(at), s.y(up)), STRUT + w, color=GREY)
