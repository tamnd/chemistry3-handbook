"""P1, Chapter 1, fig:ato-perrin-table. The thirteen values of the number of molecules in a mole, Les Atomes, page 289."""

from _p1_01 import GRAIN, MARK, NA

from chb.figlib import FULL, figure

ROWS = (("how a gas flows: its viscosity", 62), ("grains: how they thin out with height", 68.3),
        ("grains: how far they get", 68.8), ("grains: how they turn", 65), ("grains: how they spread", 69),
        ("the clouding of a liquid near its critical point", 75), ("the blue of the sky", 60),
        ("the light of a hot black body", 64), ("the charge of droplets in a gas", 68),
        ("radioactivity: the charge that is thrown out", 62.5), ("radioactivity: the helium that is made", 64),
        ("radioactivity: the radium that disappears", 71), ("radioactivity: the energy that is given off", 60))
assert len(ROWS) == 13 and round(sum(v for _, v in ROWS) / 13) == 66


@figure("p1-01-perrin-table", size=(FULL, 3.55), kind="graph",
        alt="Thirteen rows, one for each way to count, with a point on a scale from 5.5 to 8 times ten to the power 23. "
            "The points lie between 6.0 and 7.5. A dashed line marks the value of today, 6.022.")
def table(c):
    u, step = 2.35, 0.5
    top = step * 13
    for i, (words, v) in enumerate(ROWS):
        y = top - step * (i + 0.5)
        c.text((-0.2, y), words, pos="left")
        c.segment((0, y), (2.5 * u, y), color="light", width=0.6)
        c.circle(((v / 10 - 5.5) * u, y), 0.12, fill=GRAIN, color=GRAIN)
    c.segment((0, 0), (2.5 * u, 0), width=0.9)
    for k in range(6):
        x = 0.5 * k * u
        c.segment((x, 0), (x, -0.1), width=0.8)
        c.text((x, -0.4), f"{5.5 + 0.5 * k:.1f}")
    c.text((1.25 * u, -0.95), "molecules in one mole, in 10²³")
    t = (NA / 1e23 - 5.5) * u
    c.segment((t, 0), (t, top + 0.1), color=MARK, dash="dashed", width=1.1)
    c.text((t, top + 0.35), "today 6.022", color=MARK)
