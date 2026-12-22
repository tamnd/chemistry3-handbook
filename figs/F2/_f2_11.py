"""Shared by the figures of F2, Chapter 11: the numbers of one litre of air, molecules in small, and a table."""

from _f2_03 import GLASS, GOOD, LIQUID, STEEL

from chb.figlib import tint

NITROGEN, OXYGEN, WATER, ARGON = "#3B5BA5", "#C0392B", "#2E86AB", "#8A8F98"
HOT = "#C2571A"
OIL = "#D9A93A"
METAL = "#9AA3AD"

__all__ = ["ARGON", "GLASS", "GOOD", "HOT", "LIQUID", "METAL", "NITROGEN", "OIL", "OXYGEN", "STEEL", "WATER", "dot", "litre", "table", "tint"]


def litre(t=25.0, humidity=0.5, saturation=3.17, pressure=101.325, share=0.2095):
    """Millimoles of oxygen and of water in one litre of air. saturation is the vapour pressure of water in kPa at t in °C."""
    total = pressure / (8.314463 * (t + 273.15)) * 1000
    wet = humidity * saturation / pressure
    return total * (1 - wet) * share, total * wet


def dot(c, p, kind, r=0.13):
    """One molecule in small: two circles that touch for N2 and O2, one for argon, a large and two small ones for water."""
    x, y = p
    if kind == "Ar":
        c.circle(p, 1.15 * r, fill=tint(ARGON, 0.2), color="ink", width=0.4)
    elif kind == "H2O":
        for s in (-1, 1):
            c.circle((x + s * 0.8 * r, y - 0.62 * r), 0.62 * r, fill="white", color=WATER, width=0.6)
        c.circle(p, r, fill=OXYGEN, color=None)
    else:
        colour = NITROGEN if kind == "N2" else OXYGEN
        for s in (-1, 1):
            c.circle((x + s * 0.72 * r, y + s * 0.4 * r), r, fill=tint(colour, 0.35) if kind == "N2" else colour, color="white", width=0.4)


def table(c, xs, head, rows, width, top, step=1.0, marks=None):
    """A table: xs are the left edges of the columns. A cell is one line or a pair of lines."""
    c.path([(0, top - 0.8), (width, top - 0.8), (width, top), (0, top)], closed=True, fill=tint(STEEL, 0.78), color=None)
    for x, words in zip(xs, head, strict=True):
        c.text((x, top - 0.4), r"\strut " + words, pos="right", gap=0)
    y = top - 0.8
    for i, row in enumerate(rows):
        mid = y - step / 2
        for x, cell in zip(xs, row, strict=True):
            lines = [cell] if isinstance(cell, str) else cell
            for k, line in enumerate(lines):
                c.text((x, mid + 0.22 * (len(lines) - 1) - 0.44 * k), r"\strut " + line, pos="right", gap=0)
        if marks:
            c.circle((marks[0], mid), 0.13, fill=marks[1][i], color=None)
        y -= step
        c.segment((0, y), (width, y), color="light", width=0.6)
