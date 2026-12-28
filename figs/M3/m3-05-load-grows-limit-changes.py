"""M3, Chapter 5, fig:idx-load. The mass of a pole of the aluminium alloy against its load: stiffness rules below 670 N, strength above. Computed from map-of-solids."""

from _propmap import (
    FULL,
    LOAD,
    MARK,
    WRONG,
    figure,
    note,
    page,
    paper,
    rod,
    say,
    strong_rod,
)


@figure("m3-05-load-grows-limit-changes", size=(FULL, 3.2), kind="graph",
        alt="Mass of a pole of aluminium alloy against the load, both with powers of ten, the load from 10 to 10 000 newtons. The line for the stiffness has the slope one half, the line for the strength the slope two thirds. They cross near 670 newtons. The higher line of the two is drawn thick.")
def load(c):
    page(c, FULL, 3.2)
    at = paper(c, (1.7, 1.3, 12.4, 7.0), (10, 10000), (10, 3000), "load in N", "mass in g")
    turn = 674.5
    stiff, strong = (lambda f: rod("Al", f)[1]), (lambda f: strong_rod("Al", f)[1])
    for fn, ink, best in ((stiff, LOAD, (10, turn)), (strong, WRONG, (turn, 10000))):
        lo = 10 if fn(10) >= 10 else 17.7 * (10 / fn(17.7)) ** 1.5
        c.path([at(lo, fn(lo)), at(10000, fn(10000))], color=ink, width=1.0, dash="dashed")
        c.path([at(f, fn(f)) for f in best], color=ink, width=3.0)
    c.circle(at(turn, stiff(turn)), 0.11, color="ink", width=1.0, fill="white", layer=MARK)
    say(c, at(turn, 1)[0] + 0.25, at(turn, stiff(turn))[1] - 0.35, "670 N", pos="right")
    say(c, at(13, 220)[0], at(13, 220)[1], "the stiffness rules", pos="right", color=LOAD)
    say(c, at(900, 1900)[0], at(900, 1900)[1], "the strength rules", pos="left", color=WRONG)
    c.circle(at(100, stiff(100)), 0.1, color="white", width=0.5, fill=LOAD, layer=MARK)
    say(c, at(100, 60)[0] + 0.2, at(100, 60)[1], "the bet: 100 N, 94 g", pos="right", color=LOAD)
    note(c, 13.3, 0.3, "computed")
