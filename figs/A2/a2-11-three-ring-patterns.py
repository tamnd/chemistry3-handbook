"""A2, Chapter 11, fig:noe-three-patterns. The rings of the three families with their hydrogen atoms, and the combs of these at 500 MHz."""

from _a2_11 import FULL, GREY, PROTON, Signal, comb, figure, frames, math, page, plain, words

CASES = (("1, 2, 3", (1, 2, 3), (Signal(7.10, 1, ((8.0, 2),)), Signal(6.90, 1, ((8.0, 1), (2.0, 1))), Signal(6.72, 1, ((8.0, 1), (2.0, 1)))),
          ("5", "4", "6"), "a large step in three"),
         ("1, 2, 4", (1, 2, 4), (Signal(7.10, 1, ((8.0, 1),)), Signal(6.90, 1, ((8.0, 1), (2.0, 1))), Signal(6.72, 1, ((2.0, 1),))),
          ("6", "5", "3"), "a large step in two"),
         ("1, 3, 5", (1, 3, 5), (Signal(7.10, 1, ((2.0, 2),)), Signal(6.90, 1, ((2.0, 2),)), Signal(6.72, 1, ((2.0, 2),))),
          ("2", "4", "6"), "no large step"))


@figure("a2-11-three-ring-patterns", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="Three frames, one for each family. Above a ring with three grey discs for the groups and a blue H on each other corner, "
            "with the number of the corner. Below the three signals of these hydrogen atoms. Pattern 1, 2, 3: a triplet of 8 Hz and two "
            "doublets of 8 Hz. Pattern 1, 2, 4: two doublets of 8 Hz and one narrow doublet of 2 Hz. Pattern 1, 3, 5: three narrow triplets.")
def three(c):
    page(c, FULL, 3.3)
    for (title, taken, signals, names, foot), (x, a, b) in zip(CASES, frames(c, [f"groups on {t[0]}" for t in CASES], 7.6), strict=True):
        d = plain(c, "benzene", x, 5.85, 0.68)
        for n in range(1, 7):
            k = math.radians(90 - 60 * (n - 1))
            u, v = math.cos(k), math.sin(k)
            c.segment((x + 0.7 * u, 5.85 + 0.7 * v), (x + 1.05 * u, 5.85 + 1.05 * v), color="ink", width=1.0)
            if n in taken:
                c.circle((x + 1.25 * u, 5.85 + 1.25 * v), 0.2, n=40, color=GREY, fill=GREY)
            else:
                words(c, x + 1.27 * u, 5.85 + 1.27 * v, f"H$^{{{n}}}$", colour=PROTON)
        assert min(abs(math.hypot(p[0] - x, p[1] - 5.85) - 0.68) for p in d.at) < 0.02
        comb(c, (a + 0.2, b - 0.2, 1.05, 3.9), signals, 7.2, 6.62, axis="", names=[f"H$^{{{n}}}$" for n in names], top=0.8)
        words(c, x, 0.5, foot)
