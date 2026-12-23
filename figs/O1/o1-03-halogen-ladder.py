"""O1, Chapter 3, fig:whe-halogen-ladder. The acids with one halogen, on a ladder and against the electronegativity."""

from _o1_03 import page, pka, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.0
ROWS = [("H", 2.20, "ethanoic acid"), ("I", 2.66, "iodoethanoic acid"), ("Br", 2.96, "bromoethanoic acid"),
        ("Cl", 3.16, "chloroethanoic acid"), ("F", 3.98, "fluoroethanoic acid")]
VALUE = [pka(name) for _, _, name in ROWS]
assert VALUE == sorted(VALUE, reverse=True) and VALUE[0] - VALUE[1] > 2.6 * (VALUE[1] - VALUE[4])


@figure("o1-03-halogen-ladder", size=(FULL, H), kind="graph",
        alt="Two pictures of five acids. On the left a ladder of the pKa with 4.76 for ethanoic acid at the top, then a wide gap, and 3.17 for iodoethanoic, "
            "2.90 for bromoethanoic, 2.87 for chloroethanoic and 2.58 for fluoroethanoic acid. On the right the same values against the electronegativity "
            "of the atom in the place of one hydrogen: they fall steeply from hydrogen to iodine and then slowly to fluorine.")
def ladder(c):
    page(c, FULL, H)
    def up(v):
        return 0.9 + (v - 2.4) * 2.35
    c.segment((0.9, 0.7), (0.9, 6.75), color="ink", width=1.0)
    c.segment((2.0, 0.7), (2.0, 6.75), color="ink", width=1.0)
    words(c, 0.3, 7.2, r"$\mathrm{p}K_\mathrm{a}$", "ink", "right")
    for (atom, _, name), v in zip(ROWS, VALUE, strict=True):
        c.segment((0.9, up(v)), (2.0, up(v)), color="accent", width=1.8)
        dy = {"Br": 0.2, "Cl": -0.2}.get(atom, 0)
        words(c, 2.2, up(v) + dy, f"{v:.2f}", "ink", "right")
        words(c, 3.1, up(v) + dy, name, "ink", "right")
    f = ph.Frame(c, (2, 4.2), (2, 5), box=(7.7, 1.3, 12.8, 6.7))
    f.axes(x="", y="", xticks=[2, 2.5, 3, 3.5, 4], yticks=[2, 3, 4, 5])
    words(c, 6.9, 7.2, r"$\mathrm{p}K_\mathrm{a}$", "ink", "right")
    words(c, 10.2, 0.4, "electronegativity", "mutedtext")
    c.polyline([f(x, v) for (_, x, _), v in zip(ROWS, VALUE, strict=True)], color="muted", width=0.9)
    for (atom, x, _), v in zip(ROWS, VALUE, strict=True):
        p = f(x, v)
        c.circle(p, 0.1, fill="ink", color="white", width=0.6)
        words(c, p[0] + (0.0 if atom != "H" else 0.3), p[1] + (0.36 if atom != "H" else 0.1), atom)
