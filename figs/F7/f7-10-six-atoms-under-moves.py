"""F7, Chapter 10, fig:cmb-six-atoms. Which clouds of benzene stay in place under six kinds of moves."""

from _f7_10 import CLASS, DARK, EDGE, FILL, HEAD, INK, MIRROR, SAME, TURN, act, around, chars, colour, move, page, polar

from chb.figlib import FULL, figure

RING = [(*polar(1, 60 * k), 0) for k in range(6)]
SHOW = ("E", "C6", "C2'", "sh", "sd", "sv")
LINE = {"C2'": 0, "sv": 0, "sd": 30}


def stays(m):
    """For each atom 0 if it leaves its place, else the sign of its cloud."""
    return [round(act(m, (0, 0, 1))[2]) if sum((a - b) ** 2 for a, b in zip(act(m, p), p, strict=True)) < 0.01 else 0 for p in RING]


@figure("f7-10-six-atoms-under-moves", size=(FULL, 1.75), kind="drawing",
        alt="Six hexagons from above. E: all six atoms stay with plus 1, the sum is 6. C6: no atom stays, the sum is 0. C2 prime, an axis through two atoms: these two stay with minus 1, the sum is minus 2. Sigma h: all six atoms stay with minus 1, the sum is minus 6. Sigma d, a mirror between the atoms: no atom stays, the sum is 0. Sigma v, a mirror through two atoms: these two stay with plus 1, the sum is 2.")
def kinds(c):
    page(c, FULL, 1.75)
    names = [n for _, n in HEAD["D6h"]]
    all_ = chars("D6h", lambda m: sum(stays(m)))
    for k, name in enumerate(SHOW):
        at, col = (1.1 + 2.25 * k, 2.8), names.index(name)
        best = CLASS["D6h"][col]
        m = next((q for q in best if name not in LINE or name == "sd" or stays(q)[0]), best[0])
        values = stays(m)
        assert sum(values) == all_[col]
        ink = colour(name)
        if name in LINE:
            c.segment(polar(1.05, LINE[name], at), polar(1.05, LINE[name] + 180, at), color=ink, width=1.2, dash="solid" if name[0] == "C" else "dashed")
        c.path([polar(0.72, 60 * j, at) for j in range(6)], closed=True, color="#94A3B8", width=1.5)
        for j, x in enumerate(values):
            p = polar(0.72, 60 * j, at)
            c.circle(p, 0.25 if x else 0.09, fill=FILL[x] if x else "white", color=EDGE[x] if x else "muted", width=0.9)
            if x:
                c.label(p, str(x), pos="center", size="footnotesize", color=INK[x])
        if name == "C6":
            around(c, at, 0.4, 0, 60, kind=TURN)
        c.label((at[0], 1.2), move(name), pos="center", color=ink)
        c.label((at[0], 0.5), str(all_[col]), pos="center", color=DARK)
    assert MIRROR != SAME
