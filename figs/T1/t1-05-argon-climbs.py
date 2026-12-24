"""T1, Chapter 5, Section 4. Argon before the reactor in a loop without a purge: 1 mol more in each minute."""

from _t1 import GONE, GREY, page, tint, words
from _t1_05 import plot

from chb.figlib import FULL, figure

H = 2.8
REACTANTS = 99 / 0.2
share = {t: round(100 * t / (t + REACTANTS)) for t in (60, 1440)}
assert REACTANTS == 495 or abs(REACTANTS - 495) < 1e-9
assert share == {60: 11, 1440: 74}


@figure("t1-05-argon-climbs", size=(FULL, H), kind="graph",
        alt="Moles of argon before the reactor against the hours of one day. The line is straight: 60 mol after an hour, which is 11 percent of the gas, 720 after twelve hours, 1440 mol after a day, which is 74 percent. A flat grey line marks the 495 mol of nitrogen and hydrogen. The argon passes it after 8 hours and a quarter.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 12.6, 5.75), (0, 24), (0, 1500), range(0, 25, 4), (0, 500, 1000, 1500), "hours since the way out was closed", "mol in the stream before the reactor", grid=True)
    c.path([at(0, 0), at(24, 0), at(24, 1440)], closed=True, color=None, fill=tint(GONE, 0.85), layer=0)
    c.path([at(0, 0), at(24, 1440)], color=GONE, width=2.6)
    c.path([at(0, REACTANTS), at(24, REACTANTS)], color=GREY, width=1.8, dash="dashed")
    words(c, *[at(17.6, 0)[0], at(0, 495)[1] + 0.27], "nitrogen and hydrogen, 495 mol", colour="mutedtext")
    words(c, at(13.8, 0)[0], at(0, 1090)[1], "argon", colour=GONE, size="large")
    for t, x, y, pos in ((1, 2.6, 75, "right"), (24, 23.2, 1440, "left")):
        p = at(t, 60 * t)
        c.circle(p, 0.09, color=GONE, fill=GONE)
        words(c, at(x, 0)[0], at(0, y)[1], f"{60 * t} mol, {share[60 * t]} percent of the gas", pos=pos)
