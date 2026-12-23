"""P4, Chapter 4, fig:ste-check-molecularity. Four steps of a gas, each as particles, for a check question."""

from _p4_04 import FORWARD, FULL, ce, mol, other, page, pt, tint, to

from chb.figlib import figure


@figure("p4-04-check-molecularity", size=(FULL, 2.35), kind="particles",
        alt="Four frames with the letters a to d. a: one O3 gives O2 and O. b: NO and O3 give NO2 and O2. c: NO3 and NO3 give two NO2 and O2. d: O and O2 "
            "and a particle M give O3 and M.")
def four(c):
    page(c, FULL, 2.35)
    pt.conserved({"NO3": 2}, {"NO2": 2, "O2": 1})
    pt.conserved({"NO": 1, "O3": 1}, {"NO2": 1, "O2": 1})
    for i, line in enumerate(("O3 -> O2 + O", "NO + O3 -> NO2 + O2", "2NO3 -> 2NO2 + O2", "O + O2 + M -> O3 + M")):
        x, y = 0.1 + 6.75 * (i % 2), 3.05 - 2.95 * (i // 2)
        c.rounded_rect(x, y, x + 6.5, y + 2.8, 0.14, color=FORWARD, width=0.9, fill=tint(FORWARD, 0.96))
        c.text((x + 0.35, y + 2.4), f"({'abcd'[i]})", pos="center")
        c.label((x + 3.25, y + 0.4), ce(line), pos="center")
        to(c, x + 2.95, x + 3.5, y + 1.6)
    r = 0.23
    mol(c, 1.9, 4.65, "O3", r)
    mol(c, 4.55, 4.65, "O2", r, 30)
    mol(c, 5.75, 4.65, "O", r)
    mol(c, 7.75, 4.65, "NO", r, 60)
    mol(c, 9.0, 4.65, "O3", r, 20)
    mol(c, 11.2, 4.65, "NO2", r)
    mol(c, 12.55, 4.65, "O2", r, 60)
    mol(c, 0.8, 1.6, "NO3", r)
    mol(c, 2.15, 1.6, "NO3", r, 180)
    mol(c, 4.3, 2.1, "NO2", r)
    mol(c, 5.05, 1.25, "O2", r, 0)
    mol(c, 5.8, 1.95, "NO2", r)
    mol(c, 7.7, 2.15, "O", r)
    mol(c, 7.75, 1.2, "O2", r, 10)
    other(c, 9.0, 1.7, 0.26)
    mol(c, 11.3, 1.75, "O3", r)
    other(c, 12.6, 1.7, 0.26)
