"""S13, Chapter 8, fig:men-guess-from-neighbours. Three ways to guess the mass and the density of germanium. The moving figure is
interactive/guess-from-neighbours."""

from _s13 import page
from _s13_cards import card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WAYS = ((("Si", "Sn"), "above and below"), (("Si", "Sn", "Zn", "As"), "the four of 1871"), (("Si", "Sn", "Ga", "As"), "the four of today"))
MASS = [sum(card(s).mass for s in w) / len(w) for w, _ in WAYS]
RHO = [sum(card(s).density for s in w) / len(w) for w, _ in WAYS]
GE = card("Ge")


@figure("s13-08-guess-from-neighbours", size=(FULL, 2.5), kind="graph",
        alt="Two scales with three guesses each and a line for the measured value. Mass: 73.40 from silicon and tin, 71.77 from silicon, tin, zinc and "
            "arsenic, 72.86 with gallium in place of zinc, measured 72.63. Density: 4.81, 5.63 and 5.33, measured 5.33.")
def guess(c):
    page(c, FULL, 2.5)
    for box, lo, hi, ticks, vals, true, words, digits in (((3.6, 1.3, 8.1, 5.0), 70, 75, range(70, 76), MASS, GE.mass, "Mass of an atom", 2),
                                                          ((8.8, 1.3, 13.2, 5.0), 4, 6.5, (4, 5, 6), RHO, GE.density, "Density in g/cm³", 2)):
        f = ph.Frame(c, (lo, hi), (0, 3), box=box)
        f.axes("", "", "", "", xticks=ticks, yticks=())
        c.segment(f(true, 0), f(true, 3), color="#BE123C", width=1.4, dash="dashed")
        c.label(f(true, 3), rf"\text{{measured }}{true:.{digits}f}", pos="above", size="footnotesize", color="#BE123C", gap=3)
        for k, v in enumerate(vals):
            y = 2.5 - k
            c.point(f(v, y), r=2.6, color="accent")
            c.label(f(v, y), f"{v:.{digits}f}", pos="left" if v < true else "right", size="footnotesize", gap=5)
        c.text(((box[0] + box[2]) / 2, 0.35), words)
    for k, (w, words) in enumerate(WAYS):
        y = 1.3 + 3.7 * (2.5 - k) / 3
        c.text((0.1, y + 0.2), words, pos="right", gap=0, size="footnotesize")
        c.text((0.1, y - 0.25), ", ".join(w), pos="right", gap=0, size="footnotesize", color="mutedtext")
