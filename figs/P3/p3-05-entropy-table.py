"""P3, Chapter 5, fig:low-entropy-table. The standard entropies of sixteen substances at 25 degrees."""

from _p3_05 import ENTROPY, GREY, HEAT, MATTER, WORK, dot, page, physics, top, words

from chb.figlib import FULL, figure

# J/(mol K): cox1989; diamond from robie1995, benzoic acid from furukawa1951
LANES = (("hard crystals", GREY, (("diamond", 2.38, 5), ("graphite", 5.74, 14), ("copper", 33.15, -1), ("quartz", 41.46, 3), ("corundum", 50.92, 6))),
         ("soft crystals", MATTER, (("lead", 64.80, 0), ("silver chloride", 96.25, -4), ("iodine", 116.14, 0), ("benzoic acid", 167.59, 0))),
         ("liquids", WORK, (("water", 69.95, -4), ("mercury", 75.90, 4), ("bromine", 152.21, 7))),
         ("gases", HEAT, (("helium", 126.153, 0), ("nitrogen", 191.609, 0), ("carbon dioxide", 213.785, 0), ("sulfur dioxide", 248.223, -6))))


@figure("p3-05-entropy-table", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Sixteen substances on one upright scale from 0 to 250, in four columns. Hard crystals from diamond, 2.4, to corundum, 51. Soft crystals from lead, 65, to benzoic acid, 168. Liquids from water, 70, to bromine, 152. "
            "Gases from helium, 126, to sulfur dioxide, 248.")
def scale(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (0, 4), (0, 260), box=(1.05, 0.95, 13.3, 8.4))
    f.axes("", "", "", "", xticks=(), yticks=(0, 50, 100, 150, 200, 250), over=(0, 0.2))
    assert sum(len(lane[2]) for lane in LANES) == 16
    for k, (name, col, items) in enumerate(LANES):
        x = f(k, 0)[0] + 0.3
        c.segment((x, f(0, 0)[1]), (x, f(0, 255)[1]), color="light", width=1.4)
        for word, v, d in items:
            dot(c, (x, f(0, v)[1]), col, 0.09)
            words(c, x + 0.17, f(0, v + d)[1], f"{word} {v:.0f}" if v > 9 else f"{word} {v:.1f}", col, pos="right", size="footnotesize")
        words(c, x - 0.15, 0.45, name, col, pos="right")
    assert ENTROPY
    top(c, 8.85, r"$S_\mathrm{m}^\circ$ \strut in J/(mol K)")
