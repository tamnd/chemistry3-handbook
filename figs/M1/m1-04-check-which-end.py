"""M1, Chapter 4, fig:stg-check-which-end. Three flasks in which the reaction has stopped."""

from _m1_04 import ONE, TWO, page, panel, rod, words

from chb.figlib import FULL, figure

W = FULL * 0.9
FLASKS = {"X": [(5, "acid", "acid"), (7, "acid", "acid"), (3, "acid", "acid")], "Y": [(7, "amine", "amine"), (3, "amine", "amine"), (5, "amine", "amine")],
          "Z": [(5, "guest", "acid"), (3, "guest", "acid"), (7, "guest", "guest")]}


@figure("m1-04-check-which-end", size=(W, 1.75), kind="particles",
        alt="Three panels X, Y and Z with three chains each. In X all chain ends are full. In Y all chain ends are open. In Z each chain has a crossed square at one end or at both.")
def which(c):
    page(c, W, 1.75)
    for k, (name, chains) in enumerate(FLASKS.items()):
        x = 0.2 + 4.0 * k
        panel(c, x, 0.2, x + 3.7, 3.55, k=0.97)
        words(c, x + 1.85, 3.95, name)
        for j, (n, a, b) in enumerate(chains):
            kinds = [ONE, TWO] * 4
            if a == "amine":
                kinds = kinds[1:]
            long = 0.42 * n
            rod(c, x + 0.35 + (0.18 if j == 1 else 0), 2.95 - 1.05 * j, long, a, b, kinds[:n])
