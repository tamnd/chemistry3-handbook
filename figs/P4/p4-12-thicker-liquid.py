"""P4, Chapter 12, fig:cro-thicker. The constant in a thicker liquid as a share of the one in water, for a fast and a slow act."""

from _p4_12 import ACT, ETA, FULL, WAY, frame, limit, page, whole

from chb.figlib import figure


def share(act, eta):
    return whole(act, limit(1e-3 * eta)) / whole(act)


@figure("p4-12-thicker-liquid", size=(FULL, 2.4), kind="graph",
        alt="Two curves from one point at the viscosity of water. The violet one stays at 1. The teal one falls, to about one half at twice the viscosity and "
            "to about one tenth at ten times the viscosity.")
def thicker(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 10), (0, 1.2), (1.7, 1.1, 12.7, 5.4))
    f.axes(r"\eta", r"k/k(\text{water})", r"mPa\,s", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"])
    f.curve(lambda e: share(1e7, e), 1e3 * ETA, 10, color=ACT, width=2.2)
    f.curve(lambda e: share(1e11, e), 1e3 * ETA, 10, color=WAY, width=2.2)
    f.point(1e3 * ETA, 1, color="ink", r=2.8)
    assert 0.5 < share(1e11, 2e3 * ETA) < 0.54 and share(1e7, 10) > 0.98
    c.text(tuple(f(1e3 * ETA, 1)), "water", pos="above", gap=4)
    c.text(tuple(f(7, 1)), "waits for the act", pos="below", gap=5, color=ACT)
    c.text(tuple(f(4.2, 0.3)), "waits for the way", pos="right", gap=0, color=WAY)
