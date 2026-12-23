"""A2, Chapter 7, fig:shi-opening. Two measured proton spectra of vanillin, in DMSO and in heavy water."""

from _a2_07 import AXIS, FULL, GREY, STRUT, WIDE, Sheet, figure, page, shifts, trace

PLACES = {597: ("9.77", "7.42", "7.39", "6.96", "3.84"), 343: ("9.46", "7.41", "7.30", "6.81", "3.83")}
ASIDE = {"7.42": -0.42, "7.39": 0.32, "6.96": 0.32, "7.41": -0.3, "7.30": 0.18, "6.81": 0.28}


@figure("a2-07-opening-two-houses", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="Two proton spectra of vanillin above each other, from 10.5 to 3 ppm. Above, in DMSO, signals stand at 9.77, 7.42 with 7.39, "
            "6.96 and 3.84, and a pale label OH stands at 10.26. Below, in heavy water, they stand at 9.46, 7.41, 7.30, 6.81 and 3.83.")
def opening(c):
    page(c, FULL, 3.3)
    for record, y0, y1, solvent, ticks, axis in ((597, 5.05, 8.0, "in deuterated DMSO", (), ""),
                                                 (343, 1.1, 4.05, "in heavy water, with a buffer", range(3, 11), AXIS)):
        s = Sheet(c, (0.3, WIDE - 0.3, y0, y1), 10.5, 3.0, "proton", ticks, axis, mark=False)
        assert all(abs(float(w) - r[0]) <= 0.0051 for w, r in zip(PLACES[record], shifts(record), strict=True))
        trace(c, s, record, cut=0.36, hide=((3.72, 3.0), (5.6, 4.0)))
        for w in PLACES[record]:
            s.name(float(w), 0.9, w, dx=ASIDE.get(w, 0))
        c.text((9.6, y1 - 0.95), STRUT + solvent, color=GREY)
        if record == 597:
            s.name(10.26, 0.36, "OH", colour=GREY)
