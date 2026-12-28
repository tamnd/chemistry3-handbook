"""B3, Chapter 10, fig:swi-three-states. The states empty, polymerase and repressor with the weights 1, 0.05 and 10/4.6e6 exp(15) = 7.1, and their shares."""

from _b3 import page
from _b3_01 import panel, words
from _b3_10 import BRAKE, GREY, WORKER, dna, place, polymerase, repressor, tint, weight
from chb.figlib import FULL, figure


@figure("b3-10-three-states", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three panels. The empty start of the gene with weight 1 and a share of 12 percent. The polymerase on it with weight 0.05 and 0.6 percent. The repressor on it with weight 7.1 and 87 percent. Bars show the shares.")
def three_states(c):
    page(c, FULL, 3.0)
    w = (1.0, 0.05, weight(10, 15))
    names, inks = ("empty", "polymerase", "repressor"), (GREY, WORKER, BRAKE)
    for k in range(3):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 7.45, inks[k], 0.96)
        m = x + 2.12
        words(c, m, 7.05, names[k], colour=inks[k] if k else "ink")
        dna(c, x + 0.3, 4.75, 3.65)
        place(c, m - 0.45, 4.75, 1.0, WORKER, 0.2)
        place(c, m + 0.45, 4.75, 0.8, BRAKE, 0.2)
        if k == 1:
            polymerase(c, m - 0.1, 4.9, 1.05)
        if k == 2:
            repressor(c, m + 0.45, 4.88, 0.95)
        c.text((m, 3.85), ("$w = 1$", "$w_\\mathrm{P} = 0.05$", f"$w_\\mathrm{{R}} = {w[2]:.1f}$")[k])
        p = w[k] / sum(w)
        c.polygon([(x + 0.45, 1.6), (x + 3.8, 1.6), (x + 3.8, 2.3), (x + 0.45, 2.3)], fill="white", color="#4B5563", width=0.8)
        c.polygon([(x + 0.45, 1.6), (x + 0.45 + 3.35 * p, 1.6), (x + 0.45 + 3.35 * p, 2.3), (x + 0.45, 2.3)], fill=tint(inks[k], 0.3), color=None)
        words(c, m, 2.75, "share of the time")
        words(c, m, 1.0, f"{100 * p:.1f} percent" if p < 0.01 else f"{100 * p:.0f} percent")
