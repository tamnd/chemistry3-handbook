"""B2, Chapter 12: three guesses about two lamps."""

from _b2_12 import BLUE, RED, energy, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.5
RATIO = energy(450) / energy(660)
GUESS = ((1.0, 1.0), (RATIO, 1.0), (RATIO, RATIO))


@figure("b2-12-check-photon", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three panels with two pairs of bars each, red and blue. Guess 1: energy equal, electrons equal. Guess 2: the blue bar for the energy is higher, the electrons are equal. "
            "Guess 3: the blue bar is higher in both pairs.")
def guesses(c):
    page(c, FULL, H)
    for k, pair in enumerate(GUESS):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.3, 6.1, "muted", 0.97)
        words(c, x0 + 2.15, 5.7, f"guess {k + 1}")
        c.segment((x0 + 0.3, 1.1), (x0 + 4.0, 1.1), color="ink", width=0.9)
        for j, (t, v) in enumerate(zip(("energy", "electrons"), pair, strict=True)):
            m = x0 + 1.15 + 2.0 * j
            for s, h, ink, n in ((-1, 1.0, RED, "red"), (1, v, BLUE, "blue")):
                a = m + 0.38 * s
                c.polygon([(a - 0.32, 1.1), (a + 0.32, 1.1), (a + 0.32, 1.1 + 2.4 * h), (a - 0.32, 1.1 + 2.4 * h)], fill=tint(ink, 0.45), color=ink, width=1.0)
                words(c, a, 1.1 + 2.4 * h + 0.25, n, ink)
            words(c, m, 0.65, t)
