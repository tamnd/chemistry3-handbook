"""T3, Chapter 5, fig:cbr-ledger. Eight pairs of cards in the order of the kilograms that are saved."""

from _t3 import GONE, ROUND, STRUT, page, says
from _t3_05 import LEDGER, Paper, bar, beside

from chb.figlib import figure


@figure("t3-05-cards-of-the-ledger", size=(5.3, 3.6), kind="graph", aspect="auto",
     alt="Eight pairs of bars of waste for one kilogram of product, the used-up reagent above and the catalyst below. Acetic acid 5.93 and 0.30 kg, ethanol 3.47 and 0, vanillin 1.23 and 0.12, gluconic acid 0.86 and 0, cyclohexanol 0.25, xylitol 0.17, menthol 0.16 and sorbitol 0.14 and 0.")
def ledger(c):
    page(c, 5.3, 3.6)
    p = Paper(c, (3.0, 12.4), (1.35, 7.95), (0, 6.5), (8, 0))
    p.bottom(range(0, 7), "waste for 1 kg of product, in kilograms", grid=True)
    k = p.at(1, 0)[0] - p.at(0, 0)[0]
    for i, (n, a, b) in enumerate(LEDGER):
        q = p.at(0, i + 0.5)
        bar(c, q[0], q[1] + 0.02, a * k, 0.32, GONE, hatch=True)
        bar(c, q[0], q[1] - 0.3, max(b * k, 0.02), 0.28, ROUND)
        c.text((q[0] - 0.15, q[1]), STRUT + n, pos="left", gap=0)
        beside(c, (q[0] + a * k, q[1] + (0.17 if b else 0)), f"{a:.2f}", "right", 0.12)
        if b:
            beside(c, (q[0] + b * k, q[1] - 0.18), f"{b:.2f}", "right", 0.12, color=ROUND)
    bar(c, 8.4, 3.4, 0.5, 0.32, GONE, hatch=True)
    beside(c, (8.9, 3.56), "with a used-up reagent", "right", 0.15)
    bar(c, 8.4, 2.7, 0.5, 0.28, ROUND)
    beside(c, (8.9, 2.84), "with a catalyst", "right", 0.15)
    says(c, 13.2, 8.6, "computed from the formulas")
