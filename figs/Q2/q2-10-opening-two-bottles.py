"""Q2, Chapter 10, fig:irn-opening. Two measured curves without names."""

from _q2_10 import FULL, HYBRID, SMALL, Strip, films, page, rect, tint, words

from chb.figlib import figure


@figure("q2-10-opening-two-bottles", size=(FULL, 3.0), kind="spectrum",
        alt="Two bottles with the labels A and B, and beside each one an infrared curve from 3500 to 600 wavenumbers. Curve A has two tall narrow "
            "bands near 1160 and 1090 and one near 920. Curve B has a broad band near 3300, bands near 2970 and a tall narrow one near 1050.")
def fig(c):
    page(c, FULL, 3.0)
    for i, (name, letter) in enumerate((("dimethyl-ether", "A"), ("ethanol", "B"))):
        y = 4.55 - 3.05 * i
        f = films(name)
        c.path([(0.5, y), (0.5, y + 1.35), (0.85, y + 1.75), (0.85, y + 2.15), (1.45, y + 2.15), (1.45, y + 1.75), (1.8, y + 1.35), (1.8, y)], closed=True, width=1.3)
        c.path([(0.56, y + 0.06), (0.56, y + 1.0), (1.74, y + 1.0), (1.74, y + 0.06)], closed=True, color=None, fill=tint(HYBRID, 0.85))
        rect(c, 0.72, y + 0.3, 1.58, y + 1.2, fill="#FFFFFF", k=0)
        words(c, 1.15, y + 0.75, letter)
        s = Strip(c, 3.0, 13.2, y, 2.2, top=max(v for _, v in f) * 1.03)
        s.axis(labels=i == 1, name="wavenumber / cm$^{-1}$" if i else "")
        s.draw(f)
    words(c, 2.65, 7.2, "light taken up", pos="right", size=SMALL)
