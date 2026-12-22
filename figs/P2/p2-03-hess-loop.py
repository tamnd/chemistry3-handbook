"""P2, Chapter 3, fig:hea-hess-loop. A round trip from carbon to carbon dioxide and back in four steps, to scale.
The moving figure is interactive/hess-loop."""

from _p2_03 import HEAT_IN, HEAT_OUT, hf, step

from chb.figlib import FULL, figure

UNIT = 190.0             # kJ/mol for one centimetre of the drawing
ATOM, CO, CO2 = hf("C(g)"), hf("CO(g)"), hf("CO2(g)")
STEPS = [ATOM, CO2 - ATOM, CO - CO2, -CO]
assert [round(x, 2) for x in STEPS] == [716.68, -1110.19, 282.99, 110.52] and abs(sum(STEPS)) < 1e-9


@figure("p2-03-hess-loop", size=(FULL, 3.4), kind="energy-profile",
        alt="A closed path of four steps on a ladder of enthalpy, to scale. From graphite and oxygen up by 716.68 to carbon "
            "atoms and oxygen, down by 1110.19 to carbon dioxide, up by 282.99 to carbon monoxide and half an oxygen, and up "
            "by 110.52 to the start. The sum is zero.")
def hess_loop(c):
    start, high, low, end = 0.0, ATOM / UNIT, CO / UNIT, CO2 / UNIT
    step(c, 0, 3.3, start, r"\mathrm{C(graphite) + O_2(g)}")
    step(c, 5.2, 8.6, high, r"\mathrm{C(g) + O_2(g)}")
    step(c, 5.2, 8.6, low, r"\mathrm{CO(g) + \frac{1}{2}\,O_2(g)}")
    step(c, 10.5, 13.0, end, r"\mathrm{CO_2(g)}", pos="below")
    for a, b, words, pos in (((3.3, start), (5.2, high), "+716.68", "left"), ((8.6, high), (10.5, end), "-1110.19", "right"),
                             ((10.5, end), (8.6, low), "+282.99", "below left"), ((5.2, low), (3.3, start), "+110.52", "below left")):
        colour = HEAT_OUT if words[0] == "-" else HEAT_IN
        c.arrow(a, b, color=colour, width=1.3)
        c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), words, pos=pos, gap=5, color=colour)
    c.arrow((-0.6, end), (-0.6, high + 0.4), width=0.9)
    c.label((-0.6, high + 0.4), r"H\ (\mathrm{kJ/mol})", pos="above")
