"""O1, Chapter 13, fig:oxy-three-ways. Three helpers, what each of them makes of the OH, and what leaves then."""

from _o1_13 import OUT, arrow, lines, page, shape, words

from chb.figlib import FULL, figure

H = 3.3
ROWS = (("a proton", r"$\mathrm{H^+}$", "butyloxonium", (5,), ["water"], 0.8),
        ("a sulfonate", r"$\mathrm{TsCl}$", "butyl-tosylate", tuple(range(5, 16)), ["the ion of a", "sulfonic acid"], 0.62),
        ("a phosphorus partner", r"$\mathrm{PBr_3}$", "butyl-phosphorodibromidite", (5, 6, 7, 8), ["an ion with", "O and P"], 0.72))


@figure("o1-13-three-ways-out", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three lines. A proton turns the OH of butan-1-ol into a group with two hydrogen atoms and a plus sign, and water leaves. Tosyl chloride turns it into "
            "a tosylate with a sulfur atom and a ring, and the ion of a sulfonic acid leaves. Phosphorus tribromide puts a phosphorus atom with two bromine "
            "atoms on the oxygen atom, and an ion with oxygen and phosphorus leaves. The part that leaves is marked.")
def three_ways_out(c):
    page(c, FULL, H)
    words(c, 1.75, 7.95, "the helper", "mutedtext")
    words(c, 6.8, 7.95, "what the OH is now", "mutedtext")
    words(c, 11.85, 7.95, "what leaves", "mutedtext")
    for y, (name, formula, mol, lit, leaves, bond) in zip((6.55, 3.95, 1.25), ROWS, strict=True):
        words(c, 1.75, y + 0.25, name)
        words(c, 1.75, y - 0.25, formula)
        d = shape(c, mol, 6.8, y, bond=bond, highlight=lit)
        assert d.at
        arrow(c, (3.45, y), (4.05, y))
        arrow(c, (9.75, y), (10.35, y), OUT)
        lines(c, 11.85, y, leaves, OUT)
    for y in (5.3, 2.6):
        c.segment((0.3, y), (13.1, y), color="light", width=0.8)
