"""P4, Chapter 4, fig:ste-problem-ozone. Two steps for the end of ozone, with their particles."""

from _p4_04 import BACK, FORWARD, FULL, mol, page, pt, step, to

from chb.figlib import figure


@figure("p4-04-problem-ozone-steps", size=(FULL, 1.65), kind="mechanism",
        alt="Step 1 with its way back: O3 opens into O2 and O, with the constants k1 and k-1. Step 2: O and O3 give two O2, with k2. Beside each step its particles.")
def ozone(c):
    page(c, FULL, 1.65)
    pt.conserved({"O": 1, "O3": 1}, {"O2": 2})
    r = 0.24
    step(c, 0.1, 2.55, 6.6, 0.9, 1, "O3 <=> O2 + O", r"k_1,\ k_{-1}")
    mol(c, 8.0, 3.0, "O3", r)
    c.arrow((9.0, 3.1), (9.8, 3.1), color=FORWARD, width=1.1)
    c.arrow((9.8, 2.9), (9.0, 2.9), color=BACK, width=1.1)
    mol(c, 10.7, 3.0, "O2", r, 20)
    mol(c, 12.1, 3.0, "O", r)
    step(c, 0.1, 0.75, 6.6, 0.9, 2, "O + O3 -> 2O2", "k_2")
    mol(c, 7.4, 1.2, "O", r)
    mol(c, 8.3, 1.2, "O3", r)
    to(c, 9.05, 9.8, 1.2)
    mol(c, 10.7, 1.2, "O2", r, 20)
    mol(c, 12.1, 1.2, "O2", r, -25)
