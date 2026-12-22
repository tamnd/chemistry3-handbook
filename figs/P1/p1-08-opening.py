"""P1, Chapter 8, fig:pul-opening. The first ionization energies as a landscape over the periodic table."""

from _p1_08 import FIRST, LEFT

from chb.figlib import FULL, figure, tint
from chb.figlib.ptable import group, period

# eV: NIST Atomic Spectra Database, version 5.12. The groups 3 to 12 are left out.
MORE = {"Ga": 5.999302, "Ge": 7.899435, "As": 9.78855, "Se": 9.752368, "Br": 11.81381, "Kr": 13.999606, "Rb": 4.177128,
        "Sr": 5.694867, "In": 5.786356, "Sn": 7.343918, "Sb": 8.608389, "Te": 9.009808, "I": 10.451236, "Xe": 12.129844,
        "Cs": 3.893906, "Ba": 5.211665, "Tl": 6.108287, "Pb": 7.41668, "Bi": 7.285516, "Po": 8.41807, "At": 9.31751,
        "Rn": 10.7485}
UP, DX, DY = 0.17, 0.42, 0.56          # height for one eV, and the step to the back for one period


@figure("p1-08-opening", size=(FULL, 3.5), kind="map",
        alt="A landscape of blocks in the places of the periodic table, without the groups 3 to 12. The height of a block "
            "is the energy that takes one electron from an atom. Helium, at the back on the right, is the highest with "
            "24.6 eV. Caesium, at the front on the left, is the lowest with 3.9 eV. Each row climbs to the right, with "
            "small steps down at boron and oxygen, and each column falls to the front.")
def opening(c):
    prices = {**FIRST, **MORE}
    assert max(prices, key=prices.get) == "He" and min(prices, key=prices.get) == "Cs"
    place = {}
    for s in sorted(prices, key=lambda s: (period(s), group(s))):
        g, p, h = group(s), period(s), UP * prices[s]
        x = (g if g < 3 else g - 9.6) * 1.12 - DX * p
        y = -DY * p
        k = 0.75 - 0.72 * (prices[s] - 3.8) / 21
        w = 1.0
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(LEFT, max(k - 0.12, 0)), color="white", width=0.5)
        c.polygon([(x + w, y), (x + w + DX, y + DY), (x + w + DX, y + DY + h), (x + w, y + h)],
                  fill=tint(LEFT, max(k - 0.25, 0)), color="white", width=0.5)
        c.polygon([(x, y + h), (x + w, y + h), (x + w + DX, y + h + DY), (x + DX, y + h + DY)], fill=tint(LEFT, min(k + 0.12, 0.9)),
                  color="white", width=0.5)
        c.label((x + (w + DX) / 2, y + h + DY / 2), rf"\mathrm{{{s}}}", pos="center", size="footnotesize", tick=True,
                color="ink" if k > 0.3 else "white")
        place[s] = (x, y, h)
    x, y, h = place["He"]
    c.text((x - 0.15, y + h + 0.2), "helium 24.6 eV", pos="left")
    x, y, h = place["Cs"]
    c.text((x - 0.1, y + 0.35), "caesium 3.9 eV", pos="left")
    for s in ("B", "O"):
        x, y, h = place[s]
        c.arrow((x + 0.6, y + h + 1.75), (x + 0.7, y + h + 0.72), width=1.1)
    c.text((place["B"][0] + 0.6, place["B"][1] + place["B"][2] + 1.8), "a step down", pos="above", gap=1)
    c.text((place["O"][0] + 0.3, place["O"][1] + place["O"][2] + 1.8), "and one more", pos="above", gap=1)
