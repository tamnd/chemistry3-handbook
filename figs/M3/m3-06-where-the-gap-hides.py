"""M3, Chapter 6, fig:jnc-hides. A model of one diode: I = A exp((eU' - E_g)/kT) with E_g = 2.65 eV, A = 8.4 A and 10 ohms in a row.

The two currents for the eye are invented. The third rule is the tangent at 10 mA, followed back to zero.
"""

from _m3_06 import (
    ANTI,
    ELECTRON,
    FULL,
    HOLE,
    MARK,
    VT,
    figure,
    math,
    note,
    np,
    page,
    pl,
    say,
)

EG, A, R = 2.65, 8.4, 10.0


def volts(i):
    """The voltage in V for the current i in A."""
    return EG - VT * math.log(A / i) + R * i


FIRST, SECOND_RULE = volts(1e-6), volts(1e-4)
THIRD = volts(0.01) - 0.01 * (VT / 0.01 + R)
assert [round(x, 2) for x in (FIRST, SECOND_RULE, THIRD)] == [2.24, 2.36, 2.45]


@figure("m3-06-where-the-gap-hides", size=(FULL, 3.2), kind="graph",
        alt="The current of a model diode in milliamperes against the voltage from 2.1 to 2.8 volts. The curve leaves zero without a corner and gets steep. Three marks on the voltage axis: "
            "2.24 for the first light in a dark room, 2.36 in a bright room, 2.45 where the straight part meets zero. A dashed line at 2.65 marks the gap.")
def hides(c):
    page(c, FULL, 3.2)
    f = pl.Frame(c, (2.1, 2.8), (0, 22), box=(1.4, 1.9, 12.6, 7.1))
    ticks = [2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8]
    f.axes(x="", y="", xticks=ticks, xticklabels=[f"{t:.1f}" for t in ticks], yticks=[0, 5, 10, 15, 20])
    cur = np.concatenate([np.geomspace(1e-8, 1e-4, 80), np.geomspace(1.05e-4, 0.0205, 160)])
    c.path([f(volts(i), 1000 * i) for i in cur if volts(i) > 2.1], color=ELECTRON, width=2.0)
    top = 0.0205
    c.path([tuple(f(THIRD, 0)), tuple(f(THIRD + top * (VT / 0.01 + R), 1000 * top))], color=HOLE, width=1.1, dash="dashed")
    c.segment(f(EG, 0), f(EG, 22), color="ink", width=1.1, dash="dashed")
    say(c, f(EG, 0)[0] + 0.15, f(0, 3.0)[1], "the gap", "over e", pos="right")
    for u, high, words in ((FIRST, 9.0, ("eye in a", "dark room")), (SECOND_RULE, 14.5, ("eye in a", "bright room")), (THIRD, 19.5, ("straight part,", "followed back"))):
        p = f(u, 0)
        c.circle(p, 0.11, color=ANTI, width=1, fill=ANTI, layer=MARK)
        c.path([(p[0], f(0, high)[1] - 0.55), (p[0], p[1] + 0.2)], color="muted", width=0.8, arrow="->")
        say(c, p[0], f(0, high)[1], *words)
    say(c, 7.0, 0.85, "voltage / V")
    say(c, 0.3, 7.6, "current / mA", pos="right")
    note(c, 12.8, 7.6, "model")
