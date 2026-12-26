"""P6, Chapter 6, fig:oph-who. Six molecules and their two kinds, or none."""

from _p6_06 import EVEN, FULL, GREY, MARK, ODD, SMALL, STORE, page, tint, words

from chb.figlib import figure

# molecule, letters and spins of the atoms, weights even to odd, what a thermometer sees, what light sees
ROWS = ((r"H$_2$", (("H", "½"), ("H", "½")), "1 to 3", "two gases", "strong, weak"),
        (r"D$_2$", (("D", "1"), ("D", "1")), "6 to 3", "two gases", "strong, weak"),
        (r"HD", (("H", "½"), ("D", "1")), "no rule", "one gas", "no pattern"),
        (r"N$_2$", (("N", "1"), ("N", "1")), "6 to 3", "one gas", "strong, weak"),
        (r"O$_2$", (("O", "0"), ("O", "0")), "0 to 1", "one gas", "every second is missing"),
        (r"H$_2$O", (("H", "½"), ("O", "0"), ("H", "½")), "1 to 3", "one gas", "strong, weak"))


@figure("p6-06-who-has-two-kinds", size=(FULL, 3.3), kind="drawing",
        alt="Six rows. Hydrogen, spins one half: weights 1 to 3, two gases. Deuterium, spins 1: 6 to 3, two gases. HD: no rule, one gas. "
            "Nitrogen, spins 1: 6 to 3, one gas. Oxygen, spins 0: 0 to 1, one gas, every second line is missing. Water: 1 to 3, one "
            "gas.")
def f(c):
    page(c, FULL, 3.3)
    for x, s in ((2.7, "spins of the nuclei"), (5.75, "weights"), (8.35, "a thermometer"), (11.2, "lines in the light")):
        words(c, x, 7.9, s, size=SMALL, color=STORE)
    c.segment((0.2, 7.6), (13.2, 7.6), color=STORE, width=0.8)
    for i, (name, atoms, w, warm, light) in enumerate(ROWS):
        y = 6.95 - 1.18 * i
        words(c, 0.3, y, name, pos="right")
        n = len(atoms)
        for a, (letter, s) in enumerate(atoms):
            x = 2.7 + 0.72 * (a - (n - 1) / 2)
            z = y + (0.2 if n == 3 and a == 1 else -0.08 if n == 3 else 0)
            color = GREY if s == "0" else STORE
            c.circle((x, z), 0.38, color=color, width=1.0, fill="white" if s == "0" else tint(STORE, 0.8), layer=MARK)
            words(c, x, z, s, size=SMALL)
        words(c, 5.75, y, w)
        words(c, 8.35, y, warm, color=EVEN if warm == "two gases" else "ink")
        words(c, 11.2, y, light, size=SMALL, color=ODD if "missing" in light else "ink")
        if i < 5:
            c.segment((0.2, y - 0.59), (13.2, y - 0.59), color=GREY, width=0.3)
