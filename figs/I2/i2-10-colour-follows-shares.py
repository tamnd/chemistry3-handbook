"""I2, Chapter 10, fig:stb-colour-follows. Points: table 24 of J. Bjerrum 1932, seven of the twelve mixtures. Lines: the shares from the
constants of 1931 times the spectra of the single ions of table 26, joined by straight pieces between the wavelengths he used."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, HUE, LIGHT, SINGLE, WAVES, Frame, mean, shares

from chb.figlib import FULL, figure

H = 3.2
TAG = {"XII": (686, 2.6), "XI": (686, 8.4), "X": (686, 14.4), "IX": (686, 20.6), "VII": (708, 30.6), "V": (708, 33.6), "III": (583, 55.6)}


@figure("i2-10-colour-follows-shares", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven rows of points between 520 and 700 nm, each with a line near them. With no ammonia the points are low and climb towards the red. "
            "With more ammonia they lie higher, and the top moves to about 590 nm.")
def light(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 12.4, 7.0, (510, 702), (0, 60))
    f.axes([520, 560, 600, 640, 680], [0, 20, 40, 60], xname="wavelength in nm", yname="light taken, in L/(mol cm)")
    for i, (numeral, (free, seen)) in enumerate(LIGHT.items()):
        part, hue = shares(AMMONIA["Cu"], free), HUE[i]
        line = []
        for j, w in enumerate(WAVES):
            if all(SINGLE[n][j] is not None for n in range(6) if part[n] > 0.02):
                line.append((w, sum(p * (SINGLE[n][j] or 0) for n, p in enumerate(part))))
        c.path([f.at(*p) for p in line], color=hue, width=1.5)
        f.dots([(w, v) for w, v in zip(WAVES, seen) if v is not None], r=0.085, fill=hue, color="white", width=0.6)
        n = mean(AMMONIA["Cu"], free)
        c.label(f.at(*TAG[numeral]), "0" if n == 0 else f"{n:.1f}", pos="center", gap=0, color=hue)
    c.text((12.4, 7.3), STRUT + "ammonia on copper", pos="left", gap=0, color="mutedtext")
