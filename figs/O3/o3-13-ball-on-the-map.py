"""O3, Chapter 13: ball on the map."""

from _o3_13 import BALLS, STEPS, Land, number, page, road, rolled, words
from chb.figlib import FULL, figure


@figure("o3-13-ball-on-the-map", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Three copies of the map, each with the way of one ball that starts in the lower right valley. Ball 1 crosses the "
            "pass and goes up the left valley in waves. Ball 2 swings, comes near the pass and goes back. Ball 3 runs over the "
            "bend up the wall and goes back.")
def ball_on_the_map(c):
    page(c, FULL, 2.35)
    for k, (name, e, a, t, say) in enumerate((("1", 36, 0, None, "36 kJ/mol, straight"), ("2", 36, 35, None, "36 kJ/mol, with a swing"), ("3", 80, 20, None, "80 kJ/mol, a small swing"))):
        x = 0.2 + 4.48 * k
        m = Land(c, road, (0.8, 3.3), (0.8, 3.3), (x, 1.0, 4.1, 4.1), STEPS, n=60)
        w, end = rolled(e, a, t)
        assert end == ("through" if name == "1" else "back")
        m.way(w, name, 1.3)
        m.cross(1.389, 1.389, 0.1)
        number(c, x + 0.35, 5.45, name, BALLS[name][0])
        words(c, x + 0.7, 5.45, say, pos="right")
        words(c, x + 2.05, 0.62, "it crosses" if name == "1" else "it turns back", BALLS[name][0])
    words(c, 6.73, 0.2, "across: distance A to B, upwards: distance B to C. Model.", "mutedtext")
