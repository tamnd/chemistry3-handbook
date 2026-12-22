"""F4, Chapter 2, fig:sym-hill-sorter. Two formulas put into the order of Hill, one with carbon and one without."""

from _f4_signs import COUNT, MARK, STRUT, cut, page, tag

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def hill(formula):
    """The symbols with their numbers in the order of Hill: with carbon C, then H, then the alphabet; without it the alphabet."""
    a = ch.atoms_of(formula)
    first = [s for s in "CH" if s in a] if "C" in a else []
    return [(s, a[s]) for s in first + sorted(set(a) - set(first))]


def tex(s, n):
    return rf"\mathrm{{{s}}}" + (f"_{{{n}}}" if n > 1 else "")


@figure("f4-02-hill-sorter", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two rows of cards. NaHCO3 has a carbon: C goes first, H second, then Na and O by the alphabet, CHNaO3. H2SO4 has no carbon: "
            "all go by the alphabet, H2O4S.")
def hill_sorter(c):
    page(c, FULL, 2.0)
    w = 0.95
    for y, f, words in ((3.35, "NaHCO3", "with carbon: C, then H, then the alphabet"), (0.85, "H2SO4", "without carbon: the alphabet")):
        old, new = cut(f), hill(f)
        assert sorted(old) == sorted(new)
        x0, x1 = 0.7, 8.2
        for k, (s, n) in enumerate(old):
            tag(c, x0 + 1.15 * k, y, tex(s, n), w, "muted", math=True, h=0.7)
        for k, (s, n) in enumerate(new):
            tag(c, x1 + 1.15 * k, y, tex(s, n), w, COUNT if s in "CH" and "C" in dict(new) else MARK, math=True, h=0.7)
        c.arrow((5.7, y + 0.35), (7.5, y + 0.35), color="muted", width=1.6)
        c.text((6.73, y - 0.42), STRUT + words, color="mutedtext")
    assert "".join(s + (str(n) if n > 1 else "") for s, n in hill("NaHCO3")) == "CHNaO3"
