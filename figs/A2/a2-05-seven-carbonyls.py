"""A2, Chapter 5, fig:ifr-seven-carbonyls. The strip of the C=O of seven measured curves."""

from _a2_05 import FULL, WIDTH, Curve, page, record, text

from chb.figlib import figure

H = 3.6
ROWS = (("A", "phenol-diester-375606", (1762,)), ("B", "dimethyl-ester-313335", (1727,)), ("C", "keto-ester-575862", (1720, 1664)),
        ("D", "amino-ester-468524", (1703,)), ("E", "diacid-316107", (1701, 1677)), ("F", "ketone-on-ring-712450", (1676,)), ("G", "enal-497861", (1669,)))


@figure("a2-05-seven-carbonyls", size=(FULL, H), kind="spectrum",
        alt="Seven measured curves from 1850 to 1600 under one another, with the letters A to G. The deep valley moves from the left in A to the right in G: 1762, 1727, 1720 and 1664, 1703, 1701 and 1677, 1676, 1669.")
def seven(c):
    page(c, FULL, H)
    for k, (letter, name, bands) in enumerate(ROWS):
        y = 7.8 - 1.1 * k
        s = Curve(c, (0.8, WIDTH - 1.9, y, y + 1.05), record(name), 1850, 1600, (1850, 1800, 1750, 1700, 1650, 1600) if k == 6 else (), "wavenumber in cm$^{-1}$" if k == 6 else "")
        for v in bands:
            assert abs(s.deepest(v - 6, v + 6) - v) <= 1.5, (name, v, s.deepest(v - 6, v + 6))
        text(c, 0.4, y + 0.6, letter, size="normalsize")
        text(c, WIDTH - 1.7, y + 0.5, ", ".join(str(v) for v in bands), pos="right", gap=0)
