"""P6, Chapter 4, fig:mon-check-divide. Four samples, to decide where the names count."""

from _p6_04 import ENERGY, FULL, GREY, SMALL, WAY, disc, page, places, rect, tint, words

from chb.figlib import figure


@figure("p6-04-check-divide-or-not", size=(FULL, 2.2), kind="drawing",
        alt="Four samples side by side: (a) a box with a litre of neon, (b) a crystal of argon with rows of atoms, (c) a box "
            "with neon and argon mixed, (d) a surface with argon atoms that sit in fixed hollows.")
def f(c):
    page(c, FULL, 2.2)
    for i, s in enumerate(("neon gas", "argon crystal", "neon and argon gas", "argon on a surface")):
        x = 0.35 + 3.3 * i
        words(c, x + 1.4, 5.15, f"({'abcd'[i]})")
        words(c, x + 1.4, 0.45, s, size=SMALL)
        if i != 3:
            rect(c, x, 1.0, x + 2.8, 4.7, width=1.2 if i != 1 else 0.4, color="ink" if i != 1 else GREY)
        if i in (0, 2):
            for n, p in enumerate(places(20 + i, 12, x + 0.3, 1.3, x + 2.5, 4.4, 0.5)):
                other = i == 0 or n % 2
                disc(c, *p, r=0.12 if other else 0.16, color=ENERGY if other else WAY, light=bool(other))
        if i == 1:
            for a in range(6):
                for b in range(9):
                    disc(c, x + 0.35 + 0.42 * a, 1.25 + 0.4 * b, r=0.16)
        if i == 3:
            top = [(x + 0.35 * k / 10, 1.9 - 0.13 * (1 if k % 10 in (3, 4, 5, 6, 7) else 0)) for k in range(81)]
            c.path([(x, 1.0), *top, (x + 2.8, 1.0)], closed=True, width=1.0, fill=tint(GREY, 0.7))
            for k in (0, 1, 3, 4, 6):
                disc(c, x + 0.175 + 0.35 * k, 1.94, r=0.16)
            words(c, x + 1.4, 3.4, "each atom stays", size=SMALL, color=GREY)
            words(c, x + 1.4, 3.0, "in its hollow", size=SMALL, color=GREY)
