"""Shared by the figures of P5, Chapter 1: words that stay on their line, the records and the lines of 1960, the comb of carbon monoxide
with calculated depths, a lower axis, and the three ladders of carbon monoxide.

The places of the lines are measured (data/P5/nbs-gas-bands-1960, plyler1960). The constants of carbon monoxide are those of
huberherzberg2026 in data/Q1/diatomic-constants. Run the file by itself: it compares the numbers with those of the text.
"""

import csv
from pathlib import Path

from _p5 import GREY, JUMP, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, atom, cross, electron, hook, invented, lamp, levels, measured, molecule, page, photon, says, tint, tube
from _p5_ideas import box, link
from _p5_numbers import PAIRS, band, called, crowd, factor, gauss, heat, math, turning_lines, units

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                                     # the width of the page in centimetres
CO = PAIRS["CO"]
JUMP_CO, LOSE_CO = 64748.48, 14.0142                                # the first violet step in waves for each centimetre, and the energy that takes an electron, in eV
EV = 8065.54                                                        # waves for each centimetre in one electronvolt
DATA = Path(__file__).resolve().parents[2] / "data" / "P5" / "nbs-gas-bands-1960" / "extract"


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def record(gas, strip):
    """One strip of the pen: a list of (wavenumber, upper edge, lower edge) of the ink, 0 at the top and 100 at the deepest place."""
    out = [(float(r["wavenumber_cm-1"]), float(r["top"]), float(r["bottom"])) for r in rows(f"{gas}-record.csv") if r["strip"] == str(strip)]
    return sorted(out)


def pen(c, trace, x, y0, y1, colour="ink", width=0.35):
    """The ink of a strip as one closed shape. x turns a wavenumber into a place on the page, y0 is the deepest place and y1 the top."""
    def y(p):
        return y1 - p / 100 * (y1 - y0)
    line = [(x(k), y(a) + 0.008) for k, a, _ in trace] + [(x(k), y(b) - 0.008) for k, _, b in reversed(trace)]
    c.path(line, closed=True, color=colour, width=width, fill=colour)


def co_lines():
    """The 48 measured lines of carbon monoxide: (name, place)."""
    return [(r["line"], float(r["observed_cm-1"])) for r in rows("co-lines.csv")]


def co_comb(T=298.0):
    """(name, place, calculated strength) of the 57 teeth from P28 to R28. 48 places are measured, and the nine that the table leaves
    out are calculated. The largest strength is 1."""
    seen = dict(co_lines())
    return [(f"{a}{j}", seen.get(f"{a}{j}", place), s) for a, j, place, s in band(CO.step(), CO.b(0), CO.b(1), T, CO.d) if j <= 28]


def base(c, f, name, ticks, y=0.0, over=0.3, labels=None, back=False, drop=0.62):
    """Only the lower axis of a frame, with its ticks and its name below the right end. back turns the arrow to the left."""
    (x0, x1), low = f.xr, f.yr[0] + y
    a, b = f(x0, low), f(x1, low)
    c.arrow(b if back else a, (a[0] - over, a[1]) if back else (b[0] + over, b[1]), width=0.8)
    for k, t in enumerate(ticks):
        c.tick(f(t, low), (0, 1))
        words = labels[k] if labels else f"{t:g}"
        if words:
            say(c, *(f(t, low) - (0, 0.24)), words, pos="center", size="footnotesize")
    if name:
        say(c, max(a[0], b[0]) + over, a[1] - drop, name, pos="left", color="mutedtext")


def more(c, x, y, length=1.0, left=False):
    """An arrow that points to more energy, with its words."""
    c.arrow((x + length, y) if left else (x, y), (x, y) if left else (x + length, y), color=RIGHT, width=1.4)
    say(c, x - 0.1 if left else x + length + 0.1, y, "more energy", pos="left" if left else "right", color=RIGHT)


def check():
    assert abs(CO.step() - 2143.27) < 0.05 and abs(2 * CO.b() - 3.845) < 0.001 and abs(heat() - 207.1) < 0.1
    assert len(co_lines()) == 48 and abs(factor(667.4) - 0.0399) < 1e-4 and abs(called(3.845) - 53.4) < 0.1
    comb = {n: s for n, _, s in co_comb()}
    assert len(comb) == 57
    assert max((n for n in comb if n[0] == "R"), key=comb.get) == "R7", comb
    assert abs(LOSE_CO * EV - 113030) < 40 and abs(units(2886)[1] - 86.52) < 0.01


if __name__ == "__main__":
    check()

__all__ = ["BACK", "CO", "EV", "FULL", "Frame", "GREY", "JUMP", "JUMP_CO", "LOSE_CO", "LOST", "MARK", "PAIRS", "RIGHT", "SHAKE", "TURN", "W", "WRONG", "atom", "base", "box", "called", "co_comb", "co_lines",
           "cross", "crowd", "electron", "factor", "figure", "gauss", "heat", "hook", "invented", "lamp", "levels", "link", "math", "measured", "molecule", "more", "page", "pen", "photon",
           "record", "say", "says", "tint", "tube", "turning_lines", "units"]
