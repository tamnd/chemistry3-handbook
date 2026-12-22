"""P2, Chapter 3, fig:hea-problem-three-ladders. Three ladders for 2NO2 -> N2O4, and one of them is right."""

from _p2_03 import HEAT_IN, HEAT_OUT, hf, step

from chb.figlib import FULL, figure

NO2, N2O4 = hf("NO2(g)"), hf("N2O4(g)")
assert (NO2, N2O4, round(N2O4 - 2 * NO2, 2)) == (33.18, 9.16, -57.20)
UNIT = 13.0              # kJ/mol for one centimetre of the drawing


@figure("p2-03-problem-three-ladders", size=(FULL, 2.8), panels=3, kind="energy-profile",
        alt="Three ladders with the elements at zero. In (a) the two NO2 stand at 33.2 and N2O4 at 9.2. In (b) the two NO2 "
            "stand at 66.4 and N2O4 at 9.2. In (c) the two NO2 stand at 9.2 and N2O4 at 66.4 kilojoules per mole.")
def three_ladders(*panels):
    for c, (start, end) in zip(panels, ((NO2, N2O4), (2 * NO2, N2O4), (N2O4, 2 * NO2)), strict=True):
        c.view(-0.3, 5.3, -0.8, 6.1)
        c.helper((0, 0), (5.0, 0))
        c.text((2.5, 0), "elements: 0", pos="below", gap=3, size="footnotesize")
        for x0, x1, h, name in ((0, 2.0, start, r"\mathrm{2\,NO_2(g)}"), (2.6, 4.8, end, r"\mathrm{N_2O_4(g)}")):
            step(c, x0, x1, h / UNIT)
            c.label(((x0 + x1) / 2, h / UNIT), rf"{name}", pos="above", gap=3, size="footnotesize")
            c.label((x0 + 0.05 if x0 == 0 else x1 - 0.05, h / UNIT), f"{h:+.1f}", pos="below right" if x0 == 0 else "below left",
                    gap=2, size="footnotesize")
        c.helper((2.0, start / UNIT), (2.85, start / UNIT))
        c.arrow((2.3, start / UNIT), (2.3, end / UNIT), color=HEAT_IN if end > start else HEAT_OUT, width=1.6)
        c.helper((2.0, end / UNIT), (2.6, end / UNIT))
