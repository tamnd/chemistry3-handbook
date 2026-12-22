"""P2, Chapter 3, fig:hea-hess-n2o5. Dinitrogen pentoxide to nitrogen dioxide, straight and over the elements, to scale."""

from _p2_03 import HEAT_IN, HEAT_OUT, hf, step

from chb.figlib import WIDE, figure

UNIT = 17.0              # kJ/mol for one centimetre of the drawing
START, END = hf("N2O5(g)"), 2 * hf("NO2(g)")
assert (START, round(END, 2), round(END - START, 2)) == (11.3, 66.36, 55.06)


@figure("p2-03-hess-n2o5", size=(WIDE, 2.9), kind="energy-profile",
        alt="A ladder of enthalpy, to scale. The elements, nitrogen and oxygen, are at the bottom. Dinitrogen pentoxide stands "
            "11.3 kilojoules for each mole above them, and two nitrogen dioxide with half an oxygen stand 66.36 above them. "
            "One arrow goes straight up by 55.06. Two others go down to the elements and up from there.")
def hess_n2o5(c):
    low, start, end = 0.0, START / UNIT, END / UNIT
    step(c, 0, 5.2, start, r"\mathrm{N_2O_5(g)}", pos="above left")
    step(c, 3.6, 10, end, r"\mathrm{2\,NO_2(g) + \frac{1}{2}\,O_2(g)}")
    step(c, 0, 10, low, r"\mathrm{N_2(g) + \frac{5}{2}\,O_2(g)}", pos="below")
    for x, y0, y1, words in ((4.4, start, end, "55.06"), (1.1, start, low, "-11.3"), (8.4, low, end, r"2 \times 33.18")):
        up = y1 > y0
        c.arrow((x, y0), (x, y1), color=HEAT_IN if up else HEAT_OUT, width=1.2)
        c.label((x + 0.1, (y0 + y1) / 2), ("+" if up and words[0] != "2" else "") + words, pos="right",
                color=HEAT_IN if up else HEAT_OUT)
    c.arrow((-0.5, low), (-0.5, end + 0.5), width=0.9)
    c.label((-0.5, end + 0.5), r"H\ (\mathrm{kJ/mol})", pos="above")
