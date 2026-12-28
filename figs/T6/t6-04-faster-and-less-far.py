"""T6, Chapter 4, section 3. Speed and limit on one axis of temperature."""

# names
from _t6 import MADE, curve, page, plot, says, words
from _t6_04 import limit, quick, same

from chb.figlib import FULL, figure
# end

H = 3.6


@figure("t6-04-faster-and-less-far", size=(FULL, H), kind="graph",
        alt="Two graphs above each other with one axis of temperature from 200 to 450 degrees. The upper one is the speed: it climbs more and more steeply, from nearly nothing at 200 degrees over 1 at 300 to 12 at 400 and 33 at 450. The lower one is the limit: the conversion at equilibrium falls from 0.998 to 0.943.")
def way(c):
    page(c, FULL, H)
    same(quick(400), 12.1, 1)
    same(quick(450), 32.5, 1)
    up = plot(c, (2.0, 5.4, 9.4, 8.0), (200, 450), (0, 35), (), (0, 10, 20, 30), "", "how fast, 300 °C is 1", grid=True)
    curve(c, up, quick, 200, 450, colour=MADE, width=2.4)
    lo = plot(c, (2.0, 1.4, 9.4, 4.0), (200, 450), (0.92, 1.0), (200, 250, 300, 350, 400, 450), (0.94, 0.96, 0.98, 1.0), "temperature, °C", "how far, at most", grid=True, ytick=lambda v: f"{v:.2f}")
    limit(c, lo, 200, 450, width=2.4)
    words(c, 9.9, 7.2, ["warmer is faster:", "50 degrees more bring", "three to seven times"], pos="right", colour=MADE)
    words(c, 9.9, 2.8, ["warmer is less far:", "less hydrogen at best"], pos="right")
    assert 2.6 < quick(450) / quick(400) and 6.5 < quick(250) / quick(200) < 7.2
    says(c, 13.35, 0.4, "computed")
