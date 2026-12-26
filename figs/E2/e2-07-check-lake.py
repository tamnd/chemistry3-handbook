"""E2, Chapter 7: the curve of the pH of a lake against its buffer on squared paper, with three invented lakes."""

from _e2_07 import COMPUTED, FULL, STUFF, Plot, figure, lake_ph, page, squares, words

H = 3.3


@figure("e2-07-check-lake", size=(FULL, H), kind="graph",
        alt="The pH from 4.4 to 8 against the buffer from minus 40 to 440 micromoles in a litre, on squared paper with a line for each 20 micromoles and each tenth of the pH. The calculated curve climbs steeply around zero and flattens. Three open rings on it: P at a buffer of 30, Q at 60 and R at 400.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.0, 1.25, 13.1, 7.7), (-40, 440), (4.4, 8.0))
    squares(c, p, range(-20, 441, 20), [4.4 + 0.1 * k for k in range(1, 37)])
    for v in range(0, 401, 100):
        p.upright(v, color="muted", width=0.8, dash="solid")
    for v in (5, 6, 7, 8):
        p.level(v, color="muted", width=0.8, dash="solid")
    p.axes((0, 100, 200, 300, 400), (5, 6, 7, 8), "buffer in µmol of charge in a litre", "pH", fx="{:.0f}")
    p.curve(lake_ph, color=COMPUTED, width=1.8, n=900)
    for name, v, d in (("P", 30, (-0.35, 0.1)), ("Q", 60, (-0.35, 0.15)), ("R", 400, (0.0, 0.42))):
        x, y = p.at(v, float(lake_ph(v)))
        c.point((x, y), color=STUFF, r=3.0, hollow=True)
        c.circle((x + d[0], y + d[1]), 0.21, color=None, fill="white")
        words(c, x + d[0], y + d[1], name, STUFF)
