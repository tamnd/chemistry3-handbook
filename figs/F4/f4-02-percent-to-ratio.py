"""F4, Chapter 2, fig:sym-percent. Glucose and aspirin: shares of the mass, and the count of atoms that follows from them."""

from _f4_signs import STRUT, TABLE, mass, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

W = 9.6
WEIGHT = {s: float(TABLE[s]["weight"]["abridged"]) for s in "CHO"}
COUNTS = {f: ch.atoms_of(f) for f in ("C6H12O6", "C9H8O4")}
SHARE = {f: {s: 100 * n * WEIGHT[s] / mass(f) for s, n in a.items()} for f, a in COUNTS.items()}
assert [round(SHARE[f]["C"], 2) for f in SHARE] == [40.0, 60.0]


@figure("f4-02-percent-to-ratio", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Two pairs of bars. Of the mass of glucose 40.0 percent is carbon, 6.7 hydrogen and 53.3 oxygen; of its atoms 6 are "
            "carbon, 12 hydrogen and 6 oxygen. Of the mass of aspirin 60.0 percent is carbon, 4.5 hydrogen and 35.5 oxygen; of its "
            "atoms 9 are carbon, 8 hydrogen and 4 oxygen.")
def percent_to_ratio(c):
    page(c, FULL, 2.15)
    for top, f, name in ((4.55, "C6H12O6", "glucose"), (1.95, "C9H8O4", "aspirin")):
        c.text((0.1, top - 0.1), STRUT + name, pos="right", gap=0)
        for y, words, parts, form in ((top - 0.4, r"mass, in \%", SHARE[f], "{:.1f}"), (top - 1.35, "atoms", COUNTS[f], "{}")):
            c.text((3.1, y), STRUT + words, pos="left", gap=0, color="mutedtext")
            x, all_ = 3.4, sum(parts.values())
            for s, n in parts.items():
                w = W * n / all_
                c.polygon([(x, y - 0.36), (x + w, y - 0.36), (x + w, y + 0.36), (x, y + 0.36)], fill=el.colour(s), width=0.9)
                if w > 1.6:
                    c.label((x + w / 2, y), rf"\mathrm{{{s}}}\quad " + form.format(n), pos="center", color=el.ink(s))
                else:
                    c.label((x + w / 2, y + 0.58), rf"\mathrm{{{s}}}\; " + form.format(n), pos="center")
                x += w
