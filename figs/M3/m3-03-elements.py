"""M3, Chapter 3, Section 3.5 and its problem: where an X-ray line comes from, and spectra with places from the table."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    GREY,
    SHORE,
    VIOLET,
    data,
    foot,
    page,
    panel,
    pattern,
    say,
)
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ENERGY = data.energies()                                                                 # symbol: (number, energy in eV)


def eV(name):
    return ENERGY[name][1]


def atom(c, x, y, gone=(), falls=False):
    """An aluminium atom with 2, 8 and 3 electrons; gone has the numbers of the electrons of the first shell that are missing."""
    for r in (0.62, 1.15, 1.68):
        c.circle((x, y), r, n=80, color=SHORE, width=0.8, fill=None)
    c.circle((x, y), 0.27, fill=CLAY, color=CLAY)
    say(c, x, y, r"\textcolor{white}{13+}", size="footnotesize")
    for r, n, turn in ((0.62, 2, 90), (1.15, 8, 22.5), (1.68, 3, 85)):
        for k in range(n):
            a = math.radians(turn + 360 * k / n)
            p = (x + r * math.cos(a), y + r * math.sin(a))
            hole = (r == 0.62 and k in gone) or (falls and r == 1.15 and k == 1)
            c.circle(p, 0.09, n=24, fill="white" if hole else BLUE, color=BLUE, width=0.9, dash="solid")


@figure("m3-03-line-of-an-element", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Three drawings of an aluminium atom with 2, 8 and 3 electrons. First a fast electron comes in and one of the two inner electrons is thrown "
            "out. Then a hole is left in the inner shell. Last an electron from the second shell falls into the hole, and a wavy arrow leaves the atom: an X-ray.")
def line(c):
    page(c, FULL, 2.45)
    for k, title in enumerate(("1. A hit", "2. A hole", "3. A fall")):
        x = 0.05 + 4.5 * k
        panel(c, x, 0.1, x + 4.35, 6.1, title)
        mx, my = x + 2.18, 3.15
        atom(c, mx, my, gone=() if k != 1 else (0,), falls=k == 2)
        if k == 0:
            c.arrow((x + 0.2, 4.55), (mx - 0.12, my + 0.72), color=GREY, width=1.2)
            c.arrow((mx + 0.08, my + 0.72), (x + 3.7, 5.15), color=BLUE, width=1.2)
            say(c, mx, 0.95, "fast electron comes,")
            say(c, mx, 0.5, "inner electron goes")
        elif k == 1:
            say(c, mx, 0.7, "one place is empty")
        else:
            a = math.radians(67.5)
            c.arrow((mx + 1.02 * math.cos(a), my + 1.02 * math.sin(a)), (mx + 0.07, my + 0.72), color=BLUE, width=1.2)
            t = np.linspace(0, 1, 160)
            p, q = np.array([mx + 0.75, my + 0.55]), np.array([x + 3.85, 5.15])
            u = (q - p) / np.linalg.norm(q - p)
            c.path([tuple(p + (q - p) * v + 0.1 * math.sin(2 * math.pi * 7 * v) * np.array([-u[1], u[0]])) for v in t], color=VIOLET, width=1.2)
            c.arrow(tuple(q), tuple(q + 0.32 * u), color=VIOLET, width=1.2)
            say(c, mx, 0.7, "an X-ray leaves", color=VIOLET)


@figure("m3-03-moseley-again", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The root of the energy of the X-ray line against the number of the element, from boron to zinc and beyond. Sixteen dots lie close to a straight "
            "line that meets the axis at 1. Oxygen at 8 and aluminium at 13 carry their names.")
def moseley(c):
    page(c, FULL, 2.75)
    top = max(z for z, _ in ENERGY.values())
    f = ph.Frame(c, (0, 5 * math.ceil((top + 1) / 5)), (0, 10 * math.ceil(math.sqrt(max(e for _, e in ENERGY.values())) / 10)), box=(1.3, 1.15, 12.6, 6.3))
    for v in range(0, int(f.xr[1]) + 1, 5):
        c.segment(f(v, 0), f(v, f.yr[1]), color="#E2E8F0", width=0.6)
        say(c, f(v, 0)[0], 0.87, f"{v}")
    for v in range(0, int(f.yr[1]) + 1, 20):
        c.segment(f(0, v), f(f.xr[1], v), color="#E2E8F0", width=0.6)
        say(c, 1.15, f(0, v)[1], f"{v}", pos="left")
    c.path([f(0, f.yr[1]), f(0, 0), f(f.xr[1], 0)], color="ink", width=0.8)
    end = min(f.xr[1], 1 + f.yr[1] / math.sqrt(10.2))
    c.segment(f(1, 0), f(end, math.sqrt(10.2) * (end - 1)), color=GREY, width=1.1)
    for name, (z, e) in ENERGY.items():
        mine = name in ("O", "Al")
        c.circle(f(z, math.sqrt(e)), 0.1 if mine else 0.075, n=30, fill=CLAY if mine else BLUE, color=CLAY if mine else BLUE)
        if mine:
            say(c, *(f(z, math.sqrt(e)) + np.array([0.12, -0.32])), "oxygen" if name == "O" else "aluminium", pos="right", color=CLAY)
    say(c, 6.95, 0.33, "number of the element")
    say(c, 0.3, 6.75, r"$\sqrt{E_\mathrm{ph}}$, with $E_\mathrm{ph}$ in eV", pos="right")
    say(c, 9.0, 2.6, r"line: the rule, a model", pos="right", color=GREY)


def spectrum(c, width, height, x1, ticks, peaks, wide, noise=0.02, numbers=True, labels=(), hue=GREY, x0=0.0, top=1.2):
    """A row of peaks (energy in keV, height) over noise, with numbers in electronvolts."""
    page(c, width, height)
    f = foot(c, (0.5, 1.2, 13.0, 2.54 * height - 0.35), x0, x1, ticks, numbers=False, words="", top=top)
    pattern(c, f, peaks, hue, wide=wide, noise=noise, n=1800)
    for t in ticks:
        say(c, f(t, 0)[0], 0.88, f"{round(1000 * t)}" if t < 10 else rf"{int(t)}\,000")
    say(c, 6.75, 0.35, "energy in eV")
    for at, high, words, side in labels:
        p = f(at, high)
        say(c, p[0] + (0 if side == "center" else 0.18), p[1] + (0.42 if side == "center" else 0), words, pos=side)
    return f


@figure("m3-03-aluminium-and-oxygen", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Counts against energy from 0 to 2500 electronvolts. Two peaks stand above a low noise: a smaller one at 525, marked oxygen, and a high one at 1487, marked aluminium.")
def two(c):
    spectrum(c, FULL, 2.35, 2.5, (0, 0.5, 1.0, 1.5, 2.0, 2.5), [(eV("O") / 1000, 0.5), (eV("Al") / 1000, 1.0)], 0.09, hue=CLAY,
             labels=((eV("O") / 1000, 0.5, "O, 525 eV", "center"), (eV("Al") / 1000, 0.95, "Al, 1487 eV", "right")))


@figure("m3-03-check-name-the-line", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Counts against energy from 0 to 4500 electronvolts, with three peaks that carry their energies and no names: 277, 525 and 3692 electronvolts.")
def check(c):
    spectrum(c, FULL, 2.35, 4.5, (0, 1, 2, 3, 4), [(eV("C") / 1000, 0.35), (eV("O") / 1000, 0.62), (eV("Ca") / 1000, 1.0)], 0.12,
             labels=((eV("C") / 1000, 0.35, "277", "center"), (eV("O") / 1000, 0.58, "525", "right"), (eV("Ca") / 1000, 0.95, "3692", "right")))


@figure("m3-03-problem-holder-peak", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Counts against energy from 0 to 9500 electronvolts. Five peaks carry their energies: 277, 525, a small one at 1487, the highest at 1740, and one at 8048. "
            "At 8639 there is only noise.")
def holder(c):
    peaks = [(eV("C") / 1000, 0.3), (eV("O") / 1000, 0.68), (eV("Al") / 1000, 0.17), (eV("Si") / 1000, 1.0), (eV("Cu") / 1000, 0.36)]
    f = spectrum(c, FULL, 2.55, 9.5, range(10), peaks, 0.13, noise=0.025,
                 labels=((eV("Si") / 1000, 0.95, "1740", "right"), (eV("Cu") / 1000, 0.36, "8048", "center"), (eV("O") / 1000, 0.68, "525", "center")))
    c.segment(f(eV("C") / 1000 - 0.02, 0.33), f(0.13, 0.52), color=GREY, width=0.6)
    say(c, *(f(0.12, 0.52) + np.array([0, 0.22])), "277")
    c.segment(f(eV("Al") / 1000 - 0.02, 0.2), f(1.24, 0.42), color=GREY, width=0.6)
    say(c, *(f(1.22, 0.42) + np.array([0, 0.22])), "1487")
