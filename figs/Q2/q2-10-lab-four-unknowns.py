"""Q2, Chapter 10, fig:irn-lab-unknowns. Four measured films without names."""

from _q2_10 import FULL, SMALL, Strip, films, page, words

from chb.figlib import figure


@figure("q2-10-lab-four-unknowns", size=(FULL, 3.6), kind="spectrum",
        alt="Four infrared curves from 3500 to 600 wavenumbers. P has a broad band near 3260 and a tall one near 1030. Q has its tallest band near 910 and others "
            "near 990, 1450 and 1640. R has its tallest near 1712 and two near 1364 and 1228. S has a very broad hump around 3000 and a tall band near 1715.")
def fig(c):
    page(c, FULL, 3.6)
    for i, (letter, name) in enumerate((("P", "methanol"), ("Q", "propene"), ("R", "acetone"), ("S", "acetic-acid"))):
        f = films(name)
        s = Strip(c, 1.0, 13.3, 6.85 - 1.95 * i, 1.65, top=max(v for _, v in f) * 1.03)
        s.axis(labels=i == 3, name="wavenumber / cm$^{-1}$" if i == 3 else "")
        s.draw(f)
        words(c, 0.5, 7.6 - 1.95 * i, letter)
    words(c, 0.2, 8.8, "light taken up", pos="right", size=SMALL)
