"""O1, Chapter 9, fig:eli-warmer. Shares of alkene at several temperatures, from the papers of 1948."""

from _o1_09 import CENTRE, OUT, page, table, tint, words

from chb.figlib import FULL, figure

E2 = [(float(r["celsius"]), float(r["alkene_percent"])) for r in table("elimination-1948", "temperature")
      if r["substance"] == "2-bromopropane" and r["ethanol_percent"] == "60"]
E1 = [(float(r["celsius"]), float(r["alkene_percent"])) for r in table("elimination-1948", "no-base")
      if r["substance"] == "tert-amyldimethylsulfonium" and r["ethanol_percent"] == "80"]
assert E2 == [(45, 53.2), (75, 57.5), (100, 63.6)] and E1 == [(65, 49.4), (83, 53.4)]


@figure("o1-09-warmer-more-alkene", size=(FULL, 2.6), kind="graph",
        alt="The share of alkene in percent, from 0 to 80, against the temperature from 40 to 100 degrees Celsius. 2-Bromopropane with a strong base: 53.2 percent at "
            "45, 57.5 at 75 and 63.6 at 100 degrees. The cation of 2-methylbutane: 49.4 percent at 65 and 53.4 at 83 degrees. Both lines rise a little.")
def warmer(c):
    page(c, FULL, 2.6)
    x0, x1, y0, y1 = 1.5, 8.6, 1.3, 5.9
    X = lambda t: x0 + (x1 - x0) * (t - 40) / 65
    Y = lambda s: y0 + (y1 - y0) * s / 80
    for s in range(0, 81, 20):
        c.segment((x0, Y(s)), (x1, Y(s)), color="ink" if s == 0 else tint("ink", 0.85), width=0.8 if s == 0 else 0.6)
        c.text((x0 - 0.2, Y(s)), "$%d$" % s, pos="left")
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for t in range(40, 101, 20):
        c.segment((X(t), y0), (X(t), y0 - 0.1), color="ink", width=0.8)
        c.text((X(t), y0 - 0.38), "$%d$" % t)
    words(c, (x0 + x1) / 2, 0.35, "temperature in °C", "mutedtext")
    words(c, 0.2, y1 + 0.35, "alkene in percent", "mutedtext", "right")
    for pts, colour, side in ((E2, OUT, 0.32), (E1, CENTRE, -0.32)):
        c.path([(X(t), Y(s)) for t, s in pts], color=colour, width=1.2)
        for t, s in pts:
            c.circle((X(t), Y(s)), 0.1, fill=colour, color=None)
            words(c, X(t), Y(s) + side, "$%.1f$" % s, colour)
    words(c, 9.0, Y(66), "2-bromopropane", OUT, "right")
    words(c, 9.0, Y(66) - 0.45, "and a strong base (E2)", OUT, "right")
    words(c, 9.0, Y(45), "the cation", CENTRE, "right")
    words(c, 9.0, Y(45) - 0.45, "of 2-methylbutane (E1)", CENTRE, "right")
