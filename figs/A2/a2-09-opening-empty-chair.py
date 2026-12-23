"""A2, Chapter 9, fig:exh-opening. Vanillin in DMSO and in heavy water, now with the left end of the sheet."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, WRONG, Sheet, figure, page, shifts, trace

NAMES = {597: ("9.77", "7.42", "7.39", "6.96", "3.84"), 343: ("9.46", "7.41", "7.30", "6.81", "3.83")}
ASIDE = {"7.42": -0.42, "7.39": 0.34, "6.96": 0.34, "7.41": -0.36, "7.30": 0.2, "6.81": 0.32, "9.77": 0.2}


@figure("a2-09-opening-empty-chair", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Two proton spectra of vanillin above each other, from 11 to 3 ppm. Above, in DMSO, signals stand at 10.26, 9.77, 7.42 with 7.39, "
            "6.96 and 3.84. The one at 10.26 has the name OH. Below, in heavy water, signals stand at 9.46, 7.41, 7.30, 6.81 and 3.83, "
            "and at 10.26 there is a dashed empty frame.")
def opening(c):
    page(c, FULL, 3.4)
    for record, y0, y1, solvent, ticks, axis in ((597, 5.15, 8.25, "in deuterated DMSO", (), ""),
                                                 (343, 1.15, 4.25, "in heavy water", range(3, 12), AXIS)):
        s = Sheet(c, (0.3, WIDE - 0.3, y0, y1), 11, 3, "proton", ticks, axis, mark=False)
        assert all(abs(float(w) - r[0]) <= 0.0051 for w, r in zip(NAMES[record], shifts(record), strict=True))
        trace(c, s, record, cut=0.36, top=0.8, hide=((3.72, 3.0), (5.6, 4.0)))
        for w in NAMES[record]:
            s.name(float(w), 0.82, w, dx=ASIDE.get(w, 0))
        c.text((s.x(5.4), y1 - 1.1), STRUT + solvent, color=GREY)
        if record == 597:
            s.name(10.26, 0.82, "10.26", colour=PROTON, dx=-0.15)
            c.text((s.x(10.26) - 0.62, s.y(0.45)), STRUT + "OH", color=PROTON)
        else:
            c.rounded_rect(s.x(10.26) - 0.45, y0 + 0.12, s.x(10.26) + 0.45, y0 + 2.2, 0.1, color=WRONG, width=1.1, dash="dashed")
            s.name(10.26, 0.82, "nobody", colour=WRONG)
