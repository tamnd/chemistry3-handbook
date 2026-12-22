"""F3, Chapter 12, fig:awt-delta-ruler. The deltas of hydrogen on three rulers, each a cut-out of the one above. The ranges are
those of refs/usgsranges2002.yaml and of the rivers in data/F3/usgs-rivers-2000; the glasses are from refs/possolo2015.yaml."""

from _f3_12 import DELTA, HEAVY, INTERVAL, LIGHT, MEAN, OTHER, RIVERS, delta_of, tint

from chb.figlib import FULL, figure

LONG = 13.6
RULERS = ((3.9, -1000, 1000, 500), (1.95, -250, 50, 50), (0.0, -30, 30, 10))
ENDS = [delta_of(a) for a in INTERVAL]


@figure("f3-12-delta-ruler", size=(FULL, 2.7), kind="graph",
        alt="Three rulers of the hydrogen delta, one below the other. The upper one runs from minus 1000 to plus 1000 per mill "
            "and holds the interval of the table, from about minus 900 to plus 820. The middle one runs from minus 250 to plus 50 and "
            "holds the rivers of the United States, from minus 198 to plus 12. The lower one runs from minus 30 to plus 30, with "
            "tap water at minus 16.8, the standard at 0 and juice at plus 16.2.")
def delta_ruler(c):
    def place(k, d):
        y, a, b, _ = RULERS[k]
        return ((d - a) / (b - a) * LONG, y)
    for k, (y, a, b, step) in enumerate(RULERS):
        c.segment((0, y), (LONG, y), width=1.0)
        for d in range(a, b + 1, step):
            c.tick(place(k, d), (0, 1))
            c.label(place(k, d), f"{d:+d}" if d else "0", pos="below", size="footnotesize", gap=2.6, tick=True)
        if k < 2:
            _, a1, b1, _ = RULERS[k + 1]
            p, q = place(k, a1), place(k, b1)
            down = RULERS[k + 1][0]
            c.polygon([(p[0], y - 0.62), (q[0], y - 0.62), (LONG, down + 0.75), (0, down + 0.75)], fill=tint("light", 0.45),
                      color="light", width=0.3)
    c.text((LONG + 0.15, RULERS[0][0]), "‰", pos="right", gap=0)
    for k, lo, hi, colour, words in ((0, *ENDS, MEAN, "interval of the table"),
                                     (1, *RIVERS, LIGHT, "rivers of the United States")):
        p, q = place(k, lo), place(k, hi)
        c.polygon([(p[0], p[1] + 0.08), (q[0], p[1] + 0.08), (q[0], p[1] + 0.3), (p[0], p[1] + 0.3)], fill=tint(colour, 0.35),
                  color=colour, width=0.8)
        c.text(((p[0] + q[0]) / 2, p[1] + 0.62), words, color=colour)
    c.point(place(0, -1000), color=HEAVY, r=2.6)
    c.text((-0.05, RULERS[0][0] + 1.05), "no heavy atoms", pos="right", gap=0, color=HEAVY)
    c.arrow((0.25, RULERS[0][0] + 0.8), (0.03, RULERS[0][0] + 0.15), color=HEAVY, width=0.8)
    for d, colour, words in ((DELTA["tap"], LIGHT, "tap water \\textminus16.8"), (0, "ink", "standard water"),
                             (DELTA["juice"], OTHER, "juice +16.2")):
        c.point(place(2, d), color=colour, r=2.8)
        c.text((place(2, d)[0], 0.38), words, color=colour)
