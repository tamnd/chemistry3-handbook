"""A2, Chapter 9, fig:exh-after-drop. Computed sheets of ethanol before and after a drop of heavy water."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, WRONG, Signal, figure, page, proton

STAY = (Signal(3.72, 2, ((7.0, 3),)), Signal(1.25, 3, ((7.0, 2),)))


@figure("a2-09-after-the-drop", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="Two proton spectra of ethanol from 5.4 to 0.6 ppm. Before the drop: four teeth at 3.72, one line at 2.6 with the name OH, three teeth at 1.25. After "
            "the drop: the line at 2.6 is gone, a new line stands at 4.8 with the name HOD, and the other two signals are where they were.")
def drop(c):
    page(c, FULL, 3.1)
    for k, (head, one) in enumerate((("before the drop", Signal(2.6, 1)), ("after the drop", Signal(4.8, 1.2)))):
        y0 = (4.65, 1.15)[k]
        s = proton(c, (0.3, WIDE - 0.3, y0, y0 + 3.1), [*STAY, one], 200, 5.4, 0.6, range(1, 6) if k else (), axis=AXIS if k else "", top=0.72, mark=False)
        s.name(3.72, 0.75, r"CH$_2$")
        s.name(1.25, 0.75, r"CH$_3$")
        if k:
            s.name(4.8, 0.75, "HOD", colour=GREY)
            c.rounded_rect(s.x(2.6) - 0.35, y0 + 0.1, s.x(2.6) + 0.35, y0 + 1.7, 0.1, color=WRONG, width=1.1, dash="dashed")
            s.name(2.6, 0.6, "gone", colour=WRONG)
        else:
            s.name(2.6, 0.75, "OH", colour=PROTON)
        c.text((s.x(2.0), y0 + 2.75), STRUT + head, color="mutedtext")
