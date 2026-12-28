"""Q2, Chapter 11, fig:chg-turn-moving. Two filled levels of water at three angles, and the sum of their squares."""

from _q2_11 import BACK, FULL, GREY, MARK, MINUS, PLUS, SMALL, cos, np, orbital, page, radians, rect, sin, spots, tint, value, words

from chb.figlib import figure


@figure("q2-11-turn-the-orbitals", size=(FULL, 2.6), kind="graph",
        alt="Three groups at the angles 0, 45 and 90 degrees. Each has two maps of an orbital with blue and orange fields and one map of the density of both. The orbital maps differ from "
            "group to group. The three density maps are the same.")
def fig(c):
    page(c, FULL, 2.6)
    s = np.linspace(-1.65, 1.65, 67)
    p = np.stack([np.meshgrid(s, s)[0], np.zeros((67, 67)), -np.meshgrid(s, s)[1]], axis=-1)
    a, b = value(orbital("levels", 4), p), value(orbital("levels", 5), p)
    k = 0.5
    for i, t in enumerate((0, 45, 90)):
        x0 = 0.05 + 4.55 * i
        u, v = cos(radians(t)) * a + sin(radians(t)) * b, -sin(radians(t)) * a + cos(radians(t)) * b
        for g, at in ((u, (x0 + 1.15, 4.4)), (v, (x0 + 3.05, 4.4))):
            rect(c, at[0] - 0.84, at[1] - 0.84, at[0] + 0.84, at[1] + 0.84, color=GREY, width=0.5)
            for h, light in ((0.06, 0.8), (0.15, 0.6), (0.3, 0.38)):
                for sign, color in ((1, PLUS), (-1, MINUS)):
                    spots(c, s, s, sign * g - h, tint(color, light), at, k, layer=BACK)
        at = (x0 + 2.1, 2.05)
        rect(c, at[0] - 0.84, at[1] - 0.84, at[0] + 0.84, at[1] + 0.84, color=GREY, width=0.5)
        for h, light in ((0.0036, 0.9), (0.02, 0.75), (0.06, 0.55), (0.15, 0.35)):
            spots(c, s, s, u ** 2 + v ** 2 - h, tint(GREY, light), at, k, layer=BACK)
        for q in ((x0 + 1.15, 4.4), (x0 + 3.05, 4.4), at):
            c.circle(q, 0.045, color=None, fill="ink", layer=MARK)
        words(c, x0 + 2.1, 5.6, f"{t}°")
        words(c, x0 + 2.1, 3.15, "the two orbitals", size=SMALL)
        words(c, x0 + 2.1, 0.85, "both together", size=SMALL)
    assert abs(((cos(1) * a + sin(1) * b) ** 2 + (cos(1) * b - sin(1) * a) ** 2 - a * a - b * b)).max() < 1e-12
