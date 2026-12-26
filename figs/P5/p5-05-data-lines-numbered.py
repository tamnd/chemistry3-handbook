"""P5, Chapter 5, fig:hcl-data-numbered. The 38 measured lines, in two rows, one name for each pair."""

from _p5_05 import FULL, MARKED, P_COLOUR, R_COLOUR, SHARE37, Frame, base, figure, hcl, line, measured_places, page, say, says

H = 3.4


@figure("p5-05-data-lines-numbered", size=(FULL, H), kind="spectrum",
        alt="Two rows. Above, the ten pairs of the P branch from 2650 to 2866, named P(10) to P(1). Below, the nine pairs of the R branch from 2904 to 3046, named R(0) to R(8). In each pair the right line is chlorine 35, and the left one, a third as high, chlorine 37.")
def draw(c):
    page(c, FULL, H)
    count = 0
    for letter, a, b, y0, ticks, colour, dash in (("P", 2640, 2875, 4.9, range(2650, 2851, 50), P_COLOUR, "densely dashed"), ("R", 2875, 3110, 1.3, range(2900, 3051, 50), R_COLOUR, "solid")):
        f = Frame(c, (a, b), (0, 1), (0.6, y0, 12.8, y0 + 2.5))
        for twin, share in ((0, 1.0), (1, SHARE37)):
            for (one, j), place in measured_places(twin).items():
                if one == letter:
                    s = line(hcl(298, twin), one, j)[3] * share
                    c.segment(f(place, 0), f(place, s), color=colour if twin == 0 else MARKED, width=1.5, dash=dash if twin == 0 else "solid")
                    count += 1
                    if twin == 0:
                        say(c, *(f(place, s) + (0, 0.24)), f"{one}({j})", pos="center", size="footnotesize")
        base(c, f, "place, cm⁻¹" if letter == "R" else "", ticks)
    assert count == 38
    say(c, 10.2, 3.3, "right: H³⁵Cl", color=R_COLOUR)
    say(c, 10.2, 2.85, "left: H³⁷Cl", color=MARKED)
    says(c, 0.6, 0.35, "measured places, calculated heights", pos="right")
