"""Shared by the figures of I2, Chapter 6: the pull of a magnet per gram and per mole, the bill of a filling, the shift of a line in a tube
inside a tube, and the share of a solid that has changed its spin.

    molar("(NH4)2Mn(SO4)2.6H2O")          # ((kelvin, cm^3/mol), ...) with the closed shells added back
    bill(6, "low", 12, 7)                 # (steps up, pairs, cost)
    share(260, 22.2, 85.3)                # the share of high spin at 260 K for a heat in kJ/mol and an entropy in J/(K mol)

Every measured number comes from _i2_numbers.py, and what is computed from it is computed here. Run the file to check it.
"""

import math

from _i2 import (
    AIMS,
    BETWEEN,
    INSIDE,
    METAL,
    RIGHT,
    WRONG,
    cross,
    fill,
    hook,
    page,
    shelves,
    tint,
    unpaired,
)
from _i2_numbers import GAP, KJ, MAGNETS, MOMENTS, NONMAGNETIC, spin_only
from chb.figlib import boxes
from chb.figlib import physics as ph

GREY = "#64748B"
HUE = {"Cr": "#0F6868", "Mn": "#BE185D", "Fe": "#B45309", "Co": "#1D4ED8", "Ni": "#15803D", "Cu": "#0E7490", "Gd": "#7C3AED"}
NAME = {"Cr": "chromium", "Mn": "manganese", "Fe": "iron", "Co": "cobalt", "Ni": "nickel", "Cu": "copper", "Gd": "gadolinium"}
TWIN = {m: f"(NH4)2{m}(SO4)2.6H2O" for m in ("Mn", "Fe", "Co", "Ni")}          # four salts with the same crystal
SHAPE = {"Mn": 5, "Fe": 4, "Co": 3, "Ni": 0, "Cr": 6, "Cu": 0, "Gd": 6}        # corners of the mark, 0 for a circle
CYAN = "K3[Fe(CN)6]"
ALUM = "(NH4)Fe(SO4)2.12H2O"
C1 = 0.125                                     # cm^3 K/mol: chi_m T is C1 n(n+2), with the constants of nature rounded to 0.3 %


def molar(salt):
    """The molar susceptibility in cm^3/mol of the single electrons alone, at each temperature of the table."""
    mass, _, closed, rows = MAGNETS[salt]
    return tuple((k, (x * mass - closed) * 1e-6) for k, x in rows)


def bill(n, spin, gap, pair):
    """How many electrons of d^n stand on the upper shelf, how many pairs there are, and what both cost together."""
    low, high = fill(n, spin)
    up = sum(map(len, high))
    pairs = sum(x == "ud" for x in low + high)
    return up, pairs, up * gap + pairs * pair


def partners(n, spin):
    """How many pairs of electrons with the same direction of spin there are."""
    held = fill(n, spin)
    out = 0
    for s in "ud":
        m = sum(x.count(s) for shelf in held for x in shelf)
        out += m * (m - 1) // 2
    return out


def shift(chi, millimol):
    """The shift of the inner line against the outer one in ppm, for chi in cm^3/mol and a concentration in mmol/L."""
    return 4 * math.pi / 3 * chi * millimol * 1e-6 * 1e6


def share(kelvin, heat, entropy):
    """The share of high spin when each molecule changes by itself."""
    return 1 / (1 + math.exp((1000 * heat / kelvin - entropy) / 8.314462618))


def frame(c, xr, yr, box):
    return ph.Frame(c, xr, yr, box=box)


def mark(c, p, metal, r=0.11, hollow=False, hue=None):
    """The mark of a metal: its colour, and its shape too, so that a figure reads in grey."""
    hue, n = hue or HUE[metal], SHAPE[metal]
    body = "white" if hollow else hue
    if n == 0:
        c.circle(p, r, fill=body, color=hue, width=1.2)
        return
    turn = math.pi / 4 if n == 4 else math.pi / 2
    r *= {3: 1.35, 4: 1.25, 5: 1.2, 6: 1.15}[n]
    c.polygon([(p[0] + r * math.cos(turn + 2 * math.pi * k / n), p[1] + r * math.sin(turn + 2 * math.pi * k / n)) for k in range(n)], fill=body, color=hue, width=1.2)


def say(c, x, y, words, pos="center", hue="ink", bold=False, small=False):
    """Words on the page, with a strut so that a row stays on its line."""
    c.text((x, y), r"\strut " + (rf"\textbf{{{words}}}" if bold else words), pos=pos, gap=0, color=hue, **({"size": "footnotesize"} if small else {}))


def panel(c, x0, y0, x1, y1, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="light", width=1.0, fill=fill)


def tube(c, x, low, high, w, hue, full=0.7, wall="#475569"):
    """A glass tube with a round foot, filled up to the share full."""
    r = w / 2
    foot = [(x + r * math.cos(math.pi + math.pi * k / 16), low + r + r * math.sin(math.pi + math.pi * k / 16)) for k in range(17)]
    level = low + r + full * (high - low - r)
    c.polygon([(x - r, level), *foot, (x + r, level)], fill=hue, color=None, width=0)
    c.path([(x - r, high), *foot, (x + r, high)], color=wall, width=1.3)
    return level


def pole(c, x0, x1, y0, y1, letter, hue):
    """One pole of a magnet with its letter."""
    c.rounded_rect(x0, y0, x1, y1, 0.08, color=METAL, width=1.1, fill=tint(hue, 0.75))
    say(c, (x0 + x1) / 2, (y0 + y1) / 2, letter, bold=True)


def peak(x, at, wide, tall):
    """A line of a spectrum."""
    return tall / (1 + ((x - at) / wide) ** 2)


def seats(c, x, y, held, w=0.62, gap=1.2, prices=True):
    """Three low and two high places as open boxes with the electrons in them: held is what fill() gives."""
    out = []
    for shelf, level, hue in ((held[0], y, BETWEEN), (held[1], y + gap, AIMS)):
        left = x - len(shelf) * w / 2
        for k, arrows in enumerate(shelf):
            c.rounded_rect(left + k * w, level, left + (k + 1) * w, level + w, 0.02, color=hue, width=1.2, fill="white")
            if arrows:
                boxes.spin(c, left + (k + 0.5) * w, level + w / 2, arrows, height=0.72 * w)
            out.append((left + (k + 0.5) * w, level + w / 2))
    return out


def check():
    near = lambda a, b, e: abs(a - b) < e
    for salt, row in MOMENTS.items():
        assert all(near(m, 2.828 * math.sqrt(k * x), 0.012) for m, (k, x) in zip(row, molar(salt), strict=True)), salt
    k, x = molar(TWIN["Mn"])[-1]
    assert near(k * x, 4.341, 0.002) and near(C1 * 5 * 7, 4.375, 1e-9) and near(x, 0.01498, 1e-5)
    k, x = molar(TWIN["Ni"])[-1]
    assert near(shift(x, 20), 0.370, 1e-3) and near(400 * shift(x, 20), 147.9, 0.2)
    for n in range(4, 8):                                      # for each step saved one pair is made
        up, pairs, _ = (a - b for a, b in zip(bill(n, "high", 1, 1), bill(n, "low", 1, 1), strict=True))
        assert up == -pairs == {4: 1, 5: 2, 6: 2, 7: 1}[n]
    assert [partners(n, "high") - partners(n, "low") for n in range(4, 8)] == [3, 6, 4, 2]
    assert (bill(6, "high", 4, 7), bill(6, "low", 4, 7)) == ((2, 1, 15), (0, 3, 21)) and bill(6, "high", 12, 7)[2] == 31
    assert near(share(22200 / 85.3, 22.2, 85.3), 0.5, 1e-9) and near(9000 / 49, 183.7, 0.1)
    assert near(8.314462618 * math.log(5), 13.38, 0.01)
    assert GAP["[Fe(H2O)6]2+"][0] == 10400 and NONMAGNETIC["K4[Fe(CN)6].3H2O"] < 0 and near(spin_only(2), 2.83, 0.01)
    assert near(18000 * KJ, 215, 1)
    print("Chapter 6 of I2: checked")


__all__ = ["AIMS", "ALUM", "BETWEEN", "C1", "CYAN", "GAP", "GREY", "HUE", "INSIDE", "KJ", "MAGNETS", "METAL", "MOMENTS", "NAME", "NONMAGNETIC", "RIGHT", "TWIN", "WRONG",
           "bill", "boxes", "check", "cross", "fill", "frame", "hook", "mark", "molar", "page", "panel", "partners", "peak", "pole", "say", "seats", "share", "shelves", "shift",
           "spin_only", "tint", "tube", "unpaired"]

if __name__ == "__main__":
    check()
