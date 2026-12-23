"""A2, Chapter 7, fig:shi-solvent-lines. The measured sheet of 1,4-dimethylbenzene in CDCl3, record 834, with the guests marked."""

from _a2_07 import ALIEN, AXIS, FULL, PROTON, STRUT, WIDE, Sheet, figure, page, trace

GUESTS = ((7.24, "CHCl$_{3}$", 1.0), (1.55, "water", 0.0), (0.0, "reference", 0.0))


@figure("a2-07-solvent-lines", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="The measured proton spectrum of 1,4-dimethylbenzene from 8 to minus 0.2 ppm. Its own signals stand at 7.07 and 2.31. Three more "
            "are marked in red: trichloromethane at 7.24, water at 1.55 and the reference at zero.")
def guests(c):
    page(c, FULL, 2.7)
    s = Sheet(c, (0.4, WIDE - 0.4, 1.1, 6.6), 8.2, -0.2, "proton", range(9), AXIS, mark=False)
    trace(c, s, 834, cut=0.12, top=0.62)
    for v, words, _ in GUESTS:
        x = s.x(v) - (0.75 if v > 7 else 0)
        c.text((x if v else x - 0.35, s.y(0.88)), STRUT + words, color=ALIEN)
        c.text((x if v else x - 0.35, s.y(0.79)), STRUT + f"{v:.2f}", color=ALIEN)
        c.arrow((x, s.y(0.74)), (s.x(v), s.y(0.645)), color=ALIEN, width=1.1)
    for v, dx in ((7.07, 0.45), (2.31, 0)):
        s.name(v, 0.64, f"{v}", colour=PROTON, dx=dx)
