"""Shared by the figures of I2: the page in centimetres, the colours of the volume, the two shelves of d orbitals, the passport of a
complex, and the signs for right and wrong.

    shelves(c, 2.0, 1.0, 2.4, 6, "low")          # six electrons, all below; 2.4 cm between the shelves
    passport(c, 0.3, 6.0, {"formula": r"$\\mathrm{[Co(NH_3)_6]^{3+}}$", "d electrons": "6"})      # the other lines say "open"

A letter or a word repeats each colour, so that a figure reads in grey too. The numbers are in _i2_numbers.py, the drawings of
complexes in _i2_complex.py, the characters in _i2_symmetry.py.
"""

from chb.figlib import boxes, tint

METAL, DISC = "#475569", "#CBD5E1"                 # the metal: its line and its disc
INSIDE, OUTSIDE = "#1D4ED8", "#B45309"             # a ligand, inside the bracket; an ion outside
AIMS, BETWEEN = "#7C3AED", "#0F6868"               # an orbital that aims at a ligand; one that aims between
FREED = "#0E7490"                                  # water that was held and is free now
RIGHT, WRONG = "#15803D", "#BE123C"                # only for the hook and the cross, so not the colours of the shelves
STRUT = r"\strut "                                 # keeps the words of a row on one line

LINES = ("formula", "neighbours and shape", "oxidation number", "d electrons", "gap", "spin", "strongest constant", "one ligand stays")
SHELVES = {"octahedron": ((3, BETWEEN, r"\mathrm{t_{2g}}", "aim between"), (2, AIMS, r"\mathrm{e_g}", "aim at a ligand")),
           "tetrahedron": ((2, BETWEEN, r"\mathrm{e}", "aim between"), (3, AIMS, r"\mathrm{t_2}", "aim closer to a ligand"))}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong drawing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right drawing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def fill(n, spin="high", shape="octahedron"):
    """The electrons of d^n on the lower and on the upper shelf, orbital by orbital, as ["ud", "u", "u"] and ["u", "u"].

    "high": each of the five orbitals gets one electron before one gets two. "low": the lower shelf is full before the upper one
    gets an electron."""
    if n not in range(11) or spin not in ("high", "low"):
        raise ValueError("n is 0 to 10, and spin is high or low")
    a, b = (part[0] for part in SHELVES[shape])
    order = [*range(5), *range(5)] if spin == "high" else [*range(a), *range(a), *range(a, 5), *range(a, 5)]
    held = [""] * 5
    for k in order[:n]:
        held[k] += "d" if held[k] else "u"
    return held[:a], held[a:a + b]


def unpaired(n, spin="high", shape="octahedron"):
    """The number of electrons that have an orbital for themselves."""
    return sum(len(x) == 1 for shelf in fill(n, spin, shape) for x in shelf)


def shelves(c, x, y, gap, n=0, spin="high", shape="octahedron", names=True, words=False, middle=False, w=0.62, side=0.62, label=""):
    """The two shelves of the d orbitals with n electrons. The lower shelf stands at the height y, the upper one gap higher, and
    both have their middle at x. names writes t2g and e_g on the left, words says on the right where the orbitals aim, middle draws
    the mean of the five orbitals as a broken line, and label stands beside an arrow of the gap. Gives the two heights."""
    held = fill(n, spin, shape)
    wide = 3 * w + 2 * 0.14
    for (count, colour, name, say), electrons, level in zip(SHELVES[shape], held, (y, y + gap)):
        left = x - (count * w + (count - 1) * 0.14) / 2
        for k, arrows in enumerate(electrons):
            a = left + k * (w + 0.14)
            c.segment((a, level), (a + w, level), color=colour, width=2.2)
            if arrows:
                boxes.spin(c, a + w / 2, level + 0.4 * side, arrows, height=side)
        if names:
            c.label((x - wide / 2 - 0.12, level), name, pos="left", gap=0, color=colour)
        if words:
            c.text((x + wide / 2 + (0.6 if label else 0.12), level), STRUT + say, pos="right", gap=0, color=colour)
    if middle:
        share = SHELVES[shape][1][0] / 5
        c.segment((x - wide / 2, y + share * gap), (x + wide / 2, y + share * gap), color="muted", width=0.8, dash="dashed")
    if label:
        at = x + wide / 2 + 0.22
        c.arrow((at, y + gap / 2), (at, y + gap), color="ink", width=0.9)
        c.arrow((at, y + gap / 2), (at, y), color="ink", width=0.9)
        c.label((at + 0.1, y + gap / 2), label, pos="right", gap=0, math=label.startswith("\\Delta"))
    return y, y + gap


def passport(c, x, y, facts, w=6.4, left=3.3, h=0.5, title=""):
    """The passport of a complex, with its upper left corner at (x, y). facts gives a line its words by the names in LINES; a line
    that is not there says "open". Gives the height of the lower edge."""
    unknown = set(facts) - set(LINES)
    if unknown:
        raise ValueError(f"no line of the passport: {sorted(unknown)}")
    top = h if title else 0
    low = y - top - len(LINES) * h
    c.rounded_rect(x, low, x + w, y, 0.1, color=METAL, width=1.1, fill="white")
    if title:
        c.text((x + 0.18, y - h / 2), STRUT + r"\textbf{" + title + "}", pos="right", gap=0)
    for k, line in enumerate(LINES):
        at = y - top - (k + 0.5) * h
        if k or title:
            c.segment((x, at + h / 2), (x + w, at + h / 2), color="light", width=0.7)
        c.text((x + 0.18, at), STRUT + line, pos="right", gap=0, color="mutedtext")
        c.text((x + left, at), STRUT + facts.get(line, "open"), pos="right", gap=0, color="ink" if line in facts else "mutedtext")
    return low


def check():
    from _i2_numbers import spin_only
    high, low = [unpaired(n) for n in range(11)], [unpaired(n, "low") for n in range(11)]
    assert high == [0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0] and low == [0, 1, 2, 3, 2, 1, 0, 1, 2, 1, 0]
    assert [unpaired(n, "high", "tetrahedron") for n in range(11)] == high
    assert [unpaired(n, "low", "tetrahedron") for n in range(11)] == [0, 1, 2, 1, 0, 1, 2, 3, 2, 1, 0]
    assert fill(6, "low") == (["ud", "ud", "ud"], ["", ""]) and fill(7) == (["ud", "ud", "u"], ["u", "u"])
    assert round(spin_only(5), 2) == 5.92
    for a, b in SHELVES.values():
        assert a[0] + b[0] == 5
    print("the shelves of I2: checked")


__all__ = ["AIMS", "BETWEEN", "DISC", "FREED", "INSIDE", "LINES", "METAL", "OUTSIDE", "RIGHT", "SHELVES", "STRUT", "WRONG", "check", "cross",
           "fill", "hook", "page", "passport", "shelves", "tint", "unpaired"]

if __name__ == "__main__":
    check()
