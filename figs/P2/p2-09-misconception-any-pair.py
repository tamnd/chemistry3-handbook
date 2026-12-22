"""P2, Chapter 9, fig:buf-misconception-any-pair. Four mixtures of an acid and a base, before and after the reaction."""

from _p2_09 import ACID, BASE, ethanoate, ph_of

from chb.figlib import FULL, figure, tint

HAC, AC = "\\mathrm{HA}", "\\mathrm{A^-}"
OH, H3O, CL = "\\mathrm{OH^-}", "\\mathrm{H_3O^+}", "\\mathrm{Cl^-}"
STRONG_BASE, STRONG_ACID, GREY = "#2F5D9B", "#E07B39", "#9AA3AF"
# what goes in (mmol), what is there after the reaction, the pH in 100 mL
MIX = (
    ("A", ((HAC, 10, ACID), (OH, 10, STRONG_BASE)), ((HAC, 0, ACID), (AC, 10, BASE)), ethanoate(0, 10)),
    ("B", ((H3O, 10, STRONG_ACID), (OH, 5, STRONG_BASE)), ((H3O, 5, STRONG_ACID), (CL, 10, GREY)), ph_of(-0.05, [])),
    ("C", ((HAC, 10, ACID), (OH, 5, STRONG_BASE)), ((HAC, 5, ACID), (AC, 5, BASE)), ethanoate(5, 5)),
    ("D", ((AC, 10, BASE), (H3O, 5, STRONG_ACID)), ((HAC, 5, ACID), (AC, 5, BASE)), ethanoate(5, 5)),
)
assert [round(m[3], 2) for m in MIX] == [8.88, 1.30, 4.76, 4.76], [m[3] for m in MIX]


def bars(c, x0, y0, species):
    """Two bars with their names; the height is the amount."""
    c.segment((x0, y0), (x0 + 3.5, y0), width=0.9)
    for k, (name, n, col) in enumerate(species):
        x = x0 + 0.35 + 1.75 * k
        if n:
            c.path([(x, y0), (x + 1.05, y0), (x + 1.05, y0 + 0.2 * n), (x, y0 + 0.2 * n)], closed=True, fill=tint(col, 0.45),
                   color="ink", width=0.7)
        c.label((x + 0.52, y0 + 0.2 * n), f"{n}", pos="above", gap=2, tick=True)
        c.label((x + 0.52, y0), name, pos="below", gap=4, tick=True)


@figure("p2-09-misconception-any-pair", size=(FULL, 3.2), kind="graph",
        alt="Four mixtures, amounts in millimoles before and after the reaction. A: 10 of a weak acid HA and 10 of hydroxide "
            "become 10 of its base A- and no acid. B: 10 of oxonium and 5 of hydroxide become 5 of oxonium, with 10 of "
            "chloride. C: 10 of HA and 5 of hydroxide become 5 of each partner. D: 10 of A- and 5 of "
            "oxonium become 5 of each partner.")
def misconception_any_pair(c):
    for k, (name, before, after, _) in enumerate(MIX):
        x0 = 4.35 * k
        c.text((x0 + 1.75, 7.6), name)
        bars(c, x0, 4.6, before)
        c.arrow((x0 + 1.75, 3.65), (x0 + 1.75, 2.95), width=1.1, color="accent")
        bars(c, x0, 0.0, after)
    c.text((-0.35, 5.6), "in", pos="left", gap=0)
    c.text((-0.35, 1.0), "left", pos="left", gap=0)
    c.view(-1.3, 16.7, -0.8, 7.9)
