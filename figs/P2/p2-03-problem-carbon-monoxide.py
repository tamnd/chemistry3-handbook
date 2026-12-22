"""P2, Chapter 3, fig:hea-problem-carbon-monoxide. A box with carbon monoxide and oxygen, before and after the spark."""

from _p2_03_atoms import CO2, O2, price

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

CO = price("CO(g)", C=1, O=1)
assert (round(CO, 2), round(2 * CO + O2, 2), round(2 * CO2, 2), round(2 * CO + O2 - 2 * CO2, 2)) == (
    1076.37, 2651.08, 3217.06, -565.98)
BEFORE, AFTER = {"CO": 4, "O2": 3}, {"CO2": 4, "O2": 1}
R = 0.46


@figure("p2-03-problem-carbon-monoxide", size=(FULL, 2.2), kind="particles",
        alt="Two boxes. The first holds four molecules of carbon monoxide and three of oxygen. The second holds four molecules of "
            "carbon dioxide and one of oxygen.")
def carbon_monoxide(c):
    ch.conserved(BEFORE, AFTER)
    for x, words in ((0, "before the spark"), (7.6, "after it")):
        c.rounded_rect(x, 0, x + 6.2, 4.0, 0.15, width=0.9)
        c.text((x + 3.1, -0.45), words, pos="center")
    for p, name, turn in (((0.95, 3.0), "CO", 20), ((3.0, 3.15), "O2", -35), ((5.0, 3.1), "CO", 100), ((1.2, 1.1), "O2", 65),
                          ((3.0, 1.9), "CO", -20), ((3.3, 0.7), "O2", 10), ((5.2, 1.2), "CO", 45)):
        ch.molecule(c, p, name, r=R, turn=turn)
    for p, name, turn in (((9.0, 3.1), "CO2", 15), ((11.9, 3.0), "CO2", -30), ((9.0, 1.0), "CO2", -40), ((12.3, 1.0), "CO2", 35),
                          ((10.6, 1.9), "O2", 50)):
        ch.molecule(c, p, name, r=R, turn=turn)
    c.arrow((6.4, 2.0), (7.4, 2.0), width=1.6)
