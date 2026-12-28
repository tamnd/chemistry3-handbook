"""M2, Chapter 8, fig:mse-magnesium. The s band and the p band of a metal of group 2 as the atoms come closer."""

from _m2_08 import (
    ANTI,
    BACK,
    BAND,
    FULL,
    FULLC,
    figure,
    math,
    note,
    np,
    page,
    pl,
    say,
    tint,
)

STEP, S0, P0 = 2.7, 0.0, 2.7                              # eV from the 3s to the 3p level, a round number near that of the free atom


def widths(d):
    """Half the widths of the two bands in eV at the distance d in pm. The p orbitals reach farther."""
    return 2.2 * math.exp(-(d - 320) / 90), 3.2 * math.exp(-(d - 320) / 90)


def ends(d):
    s, p = widths(d)
    return S0 + s, P0 - p


MEET = 320 + 90 * math.log(5.4 / 2.7)
assert abs(ends(MEET)[0] - ends(MEET)[1]) < 1e-9 and round(MEET) == 382


@figure("m2-08-magnesium-overlaps", size=(FULL, 3.0), kind="graph",
        alt="Energy over the distance of the atoms, from 700 pm at the right to 260 pm at the left. Two lines, 3s and 3p, open into two bands as the atoms come closer. At 382 pm the "
            "bands touch, and at the distance in the metal, 320 pm, they overlap by about 2.7 electronvolts.")
def overlap(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (260, 700), (-5, 9.5), box=(1.6, 1.3, 10.4, 7.0))
    d = np.linspace(260, 700, 200)
    s, p = np.array([widths(x) for x in d]).T
    for up, w, ink in ((S0, s, FULLC), (P0, p, BAND)):
        lo, hi = np.maximum(up - w, -5), np.minimum(up + w, 9.5)
        c.polygon([f(a, b) for a, b in zip(d, lo, strict=True)] + [f(a, b) for a, b in zip(d[::-1], hi[::-1], strict=True)], color=None, fill=tint(ink, 0.72), layer=BACK)
        for line in (lo, hi):
            c.path([f(a, b) for a, b in zip(d, line, strict=True)], color=ink, width=1.5)
    c.path([(1.6, 1.3), (10.7, 1.3)], color="ink", width=0.9, arrow="->")
    c.path([(1.6, 1.3), (1.6, 7.2)], color="ink", width=0.9, arrow="->")
    for x in (300, 400, 500, 600, 700):
        q = f(x, -5)
        c.segment(q, (q[0], q[1] - 0.1), color="ink", width=0.8)
        c.text((q[0], q[1] - 0.12), str(x), pos="below", gap=1)
    say(c, 6.0, 0.4, "distance of the atoms in pm")
    c.text((1.6, 7.2), r"\strut energy", pos="above", gap=1)
    x = f(320, 0)[0]
    c.segment((x, 1.3), (x, 7.0), color=ANTI, width=1.0, dash="dashed")
    say(c, x + 0.15, 6.7, "in the metal", pos="right", color="ink")
    say(c, 10.55, f(0, P0)[1], "3p, empty", "in the atom", pos="right")
    say(c, 10.55, f(0, S0)[1], "3s, two", "electrons", pos="right")
    note(c, 13.2, 0.4)
