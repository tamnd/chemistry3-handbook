"""Shared by the figures of P1, Chapter 5: the wavelengths and energies of the chapter, the colour of a wavelength, and
three things that are drawn again and again: the strip of a spectrum, a ladder of levels, and a wave.

Each number that the text gives is checked here with an `assert`. The wavelengths of the lines are single values from
a table: the NIST Handbook of Basic Atomic Spectroscopic Data (sansonetti2005), in air above 200 nm.
"""

import math

from chb.figlib import BACK, tint

H, C, QE, NA = 6.62607015e-34, 299792458.0, 1.602176634e-19, 6.02214076e23      # exact in the SI
HC = H * C / QE * 1e9                     # eV nm
MOLAR = QE * NA / 1000                    # kJ/mol for 1 eV each
AIR = 1.000277                            # refractive index of air for the visible lines
R_INF = 10973731.568157                   # 1/m, CODATA 2022
ME_MP = 1 / 1836.152673426
R_H = R_INF / (1 + ME_MP)                 # 1/m
E1 = 13.598433                            # eV, ionization energy of hydrogen (NIST)
assert round(HC, 2) == 1239.84 and round(MOLAR, 3) == 96.485 and round(R_H) == 10967758
assert abs(E1 - 13.5983) < 2e-4 and round(R_H / 1e7, 5) == 1.09678

NIGHT = "#161A22"                         # the dark ground of a strip
SHADE = "#6B7280"


def line_h(n1, n2, z=1, r=R_H):
    """The wavelength in nm, in a vacuum, of the line between the levels n1 < n2."""
    return 1e9 / (r * z * z * (1 / n1 ** 2 - 1 / n2 ** 2))


BALMER = (656.28, 486.13, 434.05, 410.17)          # nm in air: H from 3, 4, 5, 6 to 2
for _w, _n in zip(BALMER, (3, 4, 5, 6), strict=True):
    assert abs(line_h(2, _n) / AIR - _w) < 0.02, (_w, line_h(2, _n) / AIR)

# strong lines that the eye can see, nm in air, from the tables of single values
CODES = {
    "H": ((656.28, 1.0), (486.13, 0.8), (434.05, 0.6), (410.17, 0.5)),
    "He": ((706.52, 0.6), (667.82, 0.8), (587.56, 1.0), (501.57, 0.7), (492.19, 0.5), (471.31, 0.5), (447.15, 0.8),
           (402.62, 0.4)),
    "Ne": ((703.24, 0.9), (692.95, 0.9), (659.90, 0.7), (650.65, 0.8), (640.22, 1.0), (638.30, 0.8), (633.44, 0.7),
           (626.65, 0.8), (621.73, 0.7), (616.36, 0.7), (614.31, 0.8), (607.43, 0.8), (603.00, 0.7), (588.19, 0.7),
           (585.25, 0.9), (540.06, 0.6)),
    "Na": ((589.59, 0.9), (589.00, 1.0)),
    "Hg": ((579.07, 0.8), (576.96, 0.8), (546.07, 1.0), (435.83, 1.0), (404.66, 0.7)),
    "Li": ((670.78, 1.0), (610.35, 0.8), (460.28, 0.4)),
    "K": ((769.90, 0.9), (766.49, 1.0), (404.72, 0.6), (404.41, 0.7)),
    "Cs": ((459.32, 0.9), (455.53, 1.0)),
}
NAMES = {"H": "hydrogen", "He": "helium", "Li": "lithium", "Na": "sodium", "K": "potassium", "Cs": "caesium",
         "Ne": "neon", "Hg": "mercury"}


def rgb(w):
    """An approximate colour of light of the wavelength w in nm, as three numbers from 0 to 1. A screen or an ink cannot
    show the true one. Outside 380 to 750 nm the eye sees nothing, and the colour is black."""
    if w < 380 or w > 750:
        return (0.0, 0.0, 0.0)
    if w < 440:
        c = ((440 - w) / 60, 0.0, 1.0)
    elif w < 490:
        c = (0.0, (w - 440) / 50, 1.0)
    elif w < 510:
        c = (0.0, 1.0, (510 - w) / 20)
    elif w < 580:
        c = ((w - 510) / 70, 1.0, 0.0)
    elif w < 645:
        c = (1.0, (645 - w) / 65, 0.0)
    else:
        c = (1.0, 0.0, 0.0)
    k = 1.0 if 420 <= w <= 680 else (0.35 + 0.65 * (w - 380) / 40 if w < 420 else 0.35 + 0.65 * (750 - w) / 70)
    return tuple((k * x) ** 0.8 for x in c)


def colour(w, bright=1.0):
    """The colour of light of wavelength w on the dark ground of a strip, with a brightness from 0 to 1."""
    g = [int(NIGHT[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 * (b + (x - b) * bright)):02X}" for x, b in zip(rgb(w), g, strict=True))


class Strip:
    """A strip of a spectrum: the wavelengths lo to hi (nm) from x0 to x1, between the heights y0 and y1."""

    def __init__(self, c, x0, x1, y0, y1, lo=380.0, hi=750.0):
        self.c, self.x0, self.x1, self.y0, self.y1, self.lo, self.hi = c, x0, x1, y0, y1, lo, hi

    def x(self, w):
        return self.x0 + (self.x1 - self.x0) * (w - self.lo) / (self.hi - self.lo)

    def ground(self, colour_=NIGHT):
        self.c.polygon([(self.x0, self.y0), (self.x1, self.y0), (self.x1, self.y1), (self.x0, self.y1)], color=None,
                       fill=colour_, layer=BACK)
        return self

    def band(self, bright=lambda w: 1.0, step=2.5):
        """All wavelengths, each with its brightness."""
        n = round((self.hi - self.lo) / step)
        for i in range(n):
            a, b = self.lo + (self.hi - self.lo) * i / n, self.lo + (self.hi - self.lo) * (i + 1) / n
            m = (a + b) / 2
            xb = self.x(b) + (0.01 if self.x1 > self.x0 else -0.01) * (i < n - 1)
            self.c.polygon([(self.x(a), self.y0), (xb, self.y0), (xb, self.y1), (self.x(a), self.y1)], color=None,
                           fill=colour(m, bright(m)), layer=BACK)
        return self

    def lines(self, lines, width=1.5):
        """Bright lines: pairs of a wavelength and a brightness."""
        for w, b in lines:
            self.c.segment((self.x(w), self.y0), (self.x(w), self.y1), color=colour(w, 0.45 + 0.55 * b), width=width)
        return self

    def frame(self, color="muted"):
        self.c.path([(self.x0, self.y0), (self.x1, self.y0), (self.x1, self.y1), (self.x0, self.y1)], closed=True,
                    color=color, width=0.5)
        return self

    def dark(self, waves, width=1.2):
        for w in waves:
            self.c.segment((self.x(w), self.y0), (self.x(w), self.y1), color=NIGHT, width=width)
        return self

    def scale(self, ticks=range(400, 751, 50), words=True, gap=3):
        for t in ticks:
            self.c.segment((self.x(t), self.y0), (self.x(t), self.y0 - 0.1), color="ink", width=0.5)
            self.c.text((self.x(t), self.y0 - 0.1), str(t), pos="below", gap=gap, size="footnotesize")
        if words:
            self.c.text(((self.x0 + self.x1) / 2, self.y0 - 0.1), "wavelength in nm", pos="below", gap=gap + 11)
        return self


def wave(c, x0, x1, y, amp, length, phase=0.0, color="ink", width=1.0, n=160, **kw):
    """A wave with the given amplitude, wavelength and phase (in wavelengths) along the line at height y."""
    pts = [(x0 + (x1 - x0) * i / n, y + amp * math.sin(2 * math.pi * ((x0 + (x1 - x0) * i / n - x0) / length + phase)))
           for i in range(n + 1)]
    c.path(pts, color=color, width=width, **kw)


def glass(k=0.93):
    return tint(SHADE, k)


def level(n, z=1):
    """The energy in eV of the level n of hydrogen (z = 1), or of an ion with one electron and the charge number z."""
    return -E1 * z * z / n ** 2


assert [round(level(n), 3) for n in range(1, 7)] == [-13.598, -3.400, -1.511, -0.850, -0.544, -0.378]


EHE = 54.41776                            # eV, ionization energy of the ion He+ (NIST)
HE1 = 24.587387                           # eV, first ionization energy of the helium atom (NIST)
A0 = 52.917721                            # pm, the radius of the first circle of Bohr
KE2 = 1439.964                            # eV pm, the Coulomb energy of two charges e at a distance of 1 pm
assert round(KE2 / (2 * A0), 2) == 13.61 and abs(EHE / E1 - 4) < 0.002


def bohr_helium():
    """What two electrons, opposite each other on one circle, would need for the first ionization, in eV. Each electron
    feels the charge 2 - 1/4, because the other one pushes with 1/4 of the force of a charge e at the centre."""
    ry = KE2 / (2 * A0)
    return 2 * 1.75 ** 2 * ry - 4 * ry


assert round(bohr_helium(), 1) == 28.9
