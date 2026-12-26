"""P7, Chapter 2, fig:sit-what-the-meter-compares. The electrons in two wires, as energy and as potential."""

from _p7 import STRUT, electron, page
from _p7_02 import POTENTIAL
from _p7_numbers import F

from chb.figlib import FULL, figure

E = POTENTIAL["Cu"] - POTENTIAL["Zn"]
assert round(E * F / 1000) == 106


@figure("p7-02-what-the-meter-compares", size=(FULL, 2.6), kind="graph",
        alt="Two panels. Left: the energy of the electrons for one mole is high in the left wire, at the zinc, and lower by 106 "
            "kilojoules in the right wire, at the copper. An electron goes down. Right: the potential is low in the left wire and "
            "higher by 1.10 volts in the right wire.")
def compare(c):
    page(c, FULL, 2.6)
    low, high = 1.7, 4.5
    for x0, name, left, right in ((0.9, r"\tilde\mu_\mathrm{e}", high, low), (8.0, r"\varphi", low, high)):
        c.arrow((x0, 1.0), (x0, 5.7), width=0.6)
        c.label((x0 + 0.1, 5.7), name, pos="right", gap=1)
        c.segment((x0 + 0.3, left), (x0 + 1.9, left), color="accent", width=2.0)
        c.segment((x0 + 2.8, right), (x0 + 4.4, right), color="accent", width=2.0)
        c.text((x0 + 1.1, 0.95), STRUT + "left wire", pos="below", gap=0)
        c.text((x0 + 1.1, 0.5), STRUT + "(zinc)", pos="below", gap=0)
        c.text((x0 + 3.6, 0.95), STRUT + "right wire", pos="below", gap=0)
        c.text((x0 + 3.6, 0.5), STRUT + "(copper)", pos="below", gap=0)
        x = x0 + (3.6 if left > right else 1.1)
        c.helper((x0 + 1.9, high), (x0 + 3.9, high)) if left > right else c.helper((x0 + 0.8, high), (x0 + 2.8, high))
        c.arrow((x, low + 0.05), (x, high - 0.05), width=0.9, both=True)
        c.text((x + 0.1, (low + high) / 2 + (0.35 if left > right else 0)), "106 kJ/mol" if left > right else "1.10 V", pos="right", gap=1)
    electron(c, 2.05, high + 0.25, 0.15)
    c.arrow((2.3, high + 0.15), (3.55, low + 0.35), width=1.1)
    electron(c, 3.75, low + 0.22, 0.15)
