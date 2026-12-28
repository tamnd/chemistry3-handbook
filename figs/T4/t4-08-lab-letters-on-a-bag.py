"""T4, Chapter 8: six invented bags of 25 kg for the lab"""

from _t4_08 import bag, data, GREY, ground, IRON_INK, page, PHOSPHATE_INK, POTASH_INK, says, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-lab-letters-on-a-bag", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six bags in one row, each with a letter, four numbers for N, P2O5, K2O and S, and a price. A: 46-0-0-0, 17.00 euros. B: 0-18-0-12, 10.50. C: 0-45-0-0, 19.50. D: 0-0-60-0, 14.00. E: 15-15-15-0, 21.00. F: 0-0-50-18, 19.00. Each has 25 kg.")
def f(c):
    page(c, FULL, H)
    INKS = {"A": IRON_INK, "B": PHOSPHATE_INK, "C": PHOSPHATE_INK, "D": POTASH_INK, "E": GREY, "F": POTASH_INK}
    rows = data("T4", "six-bags", "extract", "bags.csv")
    assert len(rows) == 6
    ground(c, 0.1, 13.4, 1.75)
    for k, r in enumerate(rows):
        x = 1.2 + 2.21 * k
        label = "-".join(r[n] for n in ("N_percent", "P2O5_percent", "K2O_percent", "S_percent"))
        bag(c, x, 1.75, 2.0, 4.4, ink=INKS[r["bag"]])
        words(c, x, 5.35, r"\Large " + r["bag"], colour=INKS[r["bag"]])
        words(c, x, 4.35, r"\large " + label)
        words(c, x, 3.45, {"superphosphate": ["super-", "phosphate"], "triple superphosphate": ["triple super-", "phosphate"]}.get(r["name"], r["name"].split()), colour=GREY)
        words(c, x, 2.35, "25 kg", colour=GREY)
        words(c, x, 1.3, f"{float(r['price_euro']):.2f} €")
    words(c, 0.2, 6.75, r"the four numbers: $\mathrm{N}$-$\mathrm{P_2O_5}$-$\mathrm{K_2O}$-$\mathrm{S}$, in percent of the mass", pos="right")
    says(c, 13.3, 0.4, "invented")
