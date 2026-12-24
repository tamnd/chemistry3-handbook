"""P6, Chapter 4, fig:mon-crowd. Waves as discs in argon at 87 K and helium at 4.2 K, on one scale."""

from _p6_04 import ATM, BOILS, FULL, GREY, K_B, MANY, MARK, SMALL, WAY, page, places, rect, tint, wave, words

from chb.figlib import figure


@figure("p6-04-crowd-of-waves", size=(FULL, 3.0), kind="drawing",
        alt="Two boxes with a side of 5.5 nanometres. Left, argon at 87 kelvin: six tiny dots far from each other, each 30 "
            "picometres wide. Right, helium at 4.2 kelvin: 44 discs, each 425 picometres wide, which nearly touch.")
def f(c):
    page(c, FULL, 3.0)
    for x, g, t, n, apart, color, seed in ((0.6, "Ar", 87.3, 6, 1.5, MANY, 4), (7.2, "He", 4.22, 44, 0.56, WAY, 8)):
        far = 1e9 * (K_B * BOILS[g] / ATM) ** (1 / 3)
        assert round(5.5**2 / far**2) == n and BOILS[g] == t
        lam = wave(g, t) / 1000
        assert abs(lam - {"Ar": 0.0296, "He": 0.425}[g]) < 0.001
        rect(c, x, 0.95, x + 5.5, 6.45, width=1.3)
        for p in places(seed, n, x + 0.25, 1.2, x + 5.25, 6.2, apart):
            c.circle(p, lam / 2, color=color, width=0.4 if g == "Ar" else 0.8, fill=color if g == "Ar" else tint(color, 0.7), layer=MARK)
        words(c, x + 2.75, 7.15, f"{'argon' if g == 'Ar' else 'helium'}, {t:.0f} K" if g == "Ar" else "helium, 4.2 K", color=color)
        words(c, x + 2.75, 6.75, rf"$\Lambda$ = {1000 * lam:.0f} pm, next atom {far:.2f} nm away", size=SMALL)
    c.segment((0.6, 0.5), (1.6, 0.5), width=1.6)
    words(c, 1.75, 0.5, "1 nm", pos="right", size=SMALL)
    words(c, 12.7, 0.5, "places invented", pos="left", size=SMALL, color=GREY)
