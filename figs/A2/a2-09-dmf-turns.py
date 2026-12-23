"""A2, Chapter 9, fig:exh-dmf-turns. The turn about the C-N bond: three moments and a simple curve of the energy."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, amide, axes, figure, np, page

COLOURS = "real"
HILL = 88.0


@figure("a2-09-dmf-turns", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="Above, three ball models of the molecule at 0, 90 and 180 degrees. The two CH3 groups carry the numbers 1 and 2: at 0 number 1 is up, beside the "
            "oxygen atom, at 90 it hides number 2, and at 180 it is down. Below, a curve of the energy from 0 to 180 degrees with its top of 88 kJ/mol at 90 degrees.")
def turns(c):
    page(c, FULL, 3.4)
    at = axes(c, (1.7, 12.6, 1.15, 4.4), (0, 180), (0, 110), (0, 45, 90, 135, 180), (0, 50, 100), "angle of the turn in degrees", "energy in kJ/mol")
    t = np.linspace(0, 180, 181)
    c.path([at(a, HILL * np.sin(np.radians(a)) ** 2) for a in t], color=PROTON, width=1.5)
    c.segment(at(0, HILL), at(90, HILL), color=GREY, width=0.7, dash="dashed")
    c.text((at(50, 0)[0], at(0, HILL)[1] + 0.25), STRUT + "88", color=GREY)
    for a, x in ((0, 2.55), (90, 7.15), (180, 11.35)):
        ends = amide(c, x, 6.65, 0.72, a, r=0.27)
        for (u, v), w in zip(ends, "21", strict=True):
            if a != 90 or w == "1":                        # at 90 degrees the group 1 stands in front of the group 2
                c.text((u, v), w, color="white")
        if a == 90:
            c.text((x, 5.35), STRUT + "1 in front of 2", color="mutedtext")
        c.point(at(a, HILL * np.sin(np.radians(a)) ** 2), color=WRONG, r=2.4)
