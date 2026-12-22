"""The grid of ions for the first problem of Chapter 3, with or without its answers."""

from math import gcd

from _f4_tags import COUNT, MARK, PLUS, tint

ROWS = (("Na", "Na", 1, False), ("NH4", "NH_4", 1, True), ("Ca", "Ca", 2, False), ("Al", "Al", 3, False))
COLS = (("Cl", "Cl", 1, False), ("NO3", "NO_3", 1, True), ("S", "S", 2, False), ("SO4", "SO_4", 2, True), ("PO4", "PO_4", 3, True))
WORDS = {(1, 1): "one to one", (2, 1): "two to one", (1, 2): "one to two", (3, 1): "three to one", (1, 3): "one to three",
         (2, 3): "two to three", (3, 2): "three to two"}
TONES = {(1, 1): "#FFFFFF", (2, 1): tint(PLUS, 0.88), (1, 2): tint(COUNT, 0.88), (3, 1): tint(PLUS, 0.72), (1, 3): tint(COUNT, 0.72),
         (2, 3): tint(MARK, 0.86), (3, 2): tint(MARK, 0.72)}


def counts(a, b):
    """The smallest numbers of the two ions with the charges a and b."""
    g = gcd(a, b)
    p, q = b // g, a // g
    assert p * a == q * b and gcd(p, q) == 1
    return p, q


def head(tex, n, sign):
    """An ion with its charge."""
    return rf"\mathrm{{{tex}}}^{{{n if n > 1 else ''}{{{sign}}}}}"


def part(tex, n, many):
    """An ion in the formula, with a bracket when a group comes more than once."""
    body = rf"({tex})" if many and n > 1 else tex
    return body + (f"_{n}" if n > 1 else "")


def grid(c, x0, top, w, h, answers=False):
    """The heads of the rows and columns and the fields. With answers each field has its formula and its ratio."""
    for j, (_, tex, b, _) in enumerate(COLS):
        c.label((x0 + (j + 0.5) * w, top + 0.35), head(tex, b, "-"), pos="center")
        assert tex.replace("_", "") == COLS[j][0]
    for i, (name, tex, a, many) in enumerate(ROWS):
        y = top - (i + 1) * h
        c.label((x0 - 0.75, y + h / 2), head(tex, a, "+"), pos="center")
        for j, (_, other, b, group) in enumerate(COLS):
            p, q = counts(a, b)
            x = x0 + j * w
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=TONES[p, q] if answers else "white", color="ink", width=0.8)
            if answers:
                c.label((x + w / 2, y + 0.62 * h), rf"\mathrm{{{part(tex, p, many)}{part(other, q, group)}}}", pos="center")
                c.text((x + w / 2, y + 0.24 * h), r"\strut " + WORDS[p, q], color="mutedtext", size="footnotesize", tick=True)


__all__ = ["grid"]
