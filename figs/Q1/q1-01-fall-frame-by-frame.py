"""Q1, Chapter 1, fig:col-fall-frames. Four moments of the fall with the distance, the time of a turn and the wavelength."""

from _q1 import GREY, KINETIC, page, tint
from _q1_01 import A0, LIFE, electron, fallen, nucleus, turn

from chb.figlib import FULL, figure

PARTS = (0, 0.5, 0.9, 0.999)
ROWS = [(LIFE * p, fallen(p), turn(fallen(p))[0] * 1e18, turn(fallen(p))[1]) for p in PARTS]
assert [round(r[1], 1) for r in ROWS] == [52.9, 42.0, 24.6, 5.3]


@figure("q1-01-fall-frame-by-frame", size=(FULL, 2.35), kind="drawing", aspect="auto",
        alt="Four frames of the fall. At the start the circle has 52.9 picometres, after 7.8 picoseconds 42.0, after 14.0 it has 24.6 and "
            "shortly before the end 5.3. Under each frame stand the time for one turn, from 152 down to 4.8 attoseconds, and the "
            "wavelength of the light, from 45.6 down to 1.4 nanometres.")
def frames(c):
    page(c, FULL, 2.35)
    for k, (t, r, turns, wave) in enumerate(ROWS):
        x = 3.35 * k + 1.7
        c.rounded_rect(x - 1.6, 2.0, x + 1.6, 5.2, 0.1, color=tint(GREY, 0.5), width=0.8)
        q = (x, 3.6)
        big = 1.4 * r / A0
        c.circle(q, 1.4, color=tint(GREY, 0.55), width=0.7, dash="dotted")
        c.circle(q, big, color=KINETIC, width=1.0)
        nucleus(c, q, 0.07, sign=False)
        electron(c, (x + big * 0.5, 3.6 + big * 0.866), 0.1, sign=False)
        c.text((x, 5.55), f"{t:.1f} ps" if k < 3 else "15.5 ps", pos="center")
        c.label((x, 1.6), rf"r = {r:.1f}\,\mathrm{{pm}}", pos="center", size="footnotesize")
        c.text((x, 1.0), f"one turn {turns:.0f} as" if turns > 10 else f"one turn {turns:.1f} as", pos="center", size="footnotesize")
        c.text((x, 0.4), f"light {wave:.1f} nm", pos="center", size="footnotesize")
