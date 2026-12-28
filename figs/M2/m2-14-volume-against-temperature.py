"""M2, Chapter 14, fig:flp-volume. The volume of quartz and of tin against the temperature on one scale. Quartz: quartz-cells. Tin: the cells of cod9012005 and cod9008568."""

from _m2_14 import COLD, FULL, HOT, figure, page, pl, records, say

GREY, WHITE = 273.511 / 8, 108.183 / 4                                   # cubic angstrom for one atom
JUMP = 100 * GREY / WHITE
assert round(JUMP, 1) == 126.4


@figure("m2-14-volume-against-temperature", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with one scale of volume from 98 to 130 percent. Left, quartz: the points rise slowly from 100 at room temperature to 104 near 573 degrees, with a small step, and then run "
            "flat. Right, tin: the volume falls from 126 percent to 100 in one large step at 13 degrees.")
def volume(c):
    page(c, FULL, 2.7)
    all_ = records()
    first = all_[0]["volume"]
    f = pl.Frame(c, (0, 850), (98, 130), box=(1.5, 1.35, 6.7, 6.0))
    f.axes(x="", y="", xticks=[0, 200, 400, 600, 800], yticks=[100, 110, 120, 130])
    for hot, ink in ((False, COLD), (True, HOT)):
        pts = [f(r["kelvin"] - 273.15, 100 * r["volume"] / first) for r in all_ if r["hot"] == hot]
        c.path(pts, color=ink, width=1.6)
        for p in pts:
            c.point(p, color=ink, r=2.2)
    say(c, 4.1, 6.4, "quartz")
    say(c, *f(600, 107.8), "573 °C")
    g = pl.Frame(c, (-40, 60), (98, 130), box=(7.9, 1.35, 13.0, 6.0))
    g.axes(x="", y="", xticks=[-40, -20, 0, 20, 40, 60], xticklabels=["\N{MINUS SIGN}40", "\N{MINUS SIGN}20", "0", "20", "40", "60"], yticks=[100, 110, 120, 130])
    c.path([g(-40, JUMP), g(13.2, JUMP)], color=COLD, width=2.4)
    c.path([g(13.2, 100), g(60, 100)], color=HOT, width=2.4)
    c.segment(g(13.2, 100), g(13.2, JUMP), color="muted", width=1.0, dash="dashed")
    say(c, 10.45, 6.4, "tin")
    say(c, *g(-14, 123.6), "grey", color=COLD)
    say(c, *g(38, 102.8), "white", color=HOT)
    say(c, *g(16, 113), "13 °C", pos="right")
    say(c, 0.35, 6.85, "volume in percent", pos="right")
    say(c, 7.2, 0.4, "temperature in °C")
