"""O3, Chapter 2: is there a bond."""

from _o3_02_draw import FULL, page, axes, LARGE_RING, lines, model, np, SMALL_RING, figure


@figure("o3-02-is-there-a-bond", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two invented curves of the electron density along the line between the two inside atoms, 160 picometres apart, "
            "with the word model. Both have a tall peak at each atom. In the middle the solid curve stays high, and the "
            "dashed curve goes down nearly to zero.")
def is_there_a_bond(c):
    page(c, FULL, 2.5)
    at = axes(c, (1.2, 9.6, 1.3, 5.3), (-1.4, 1.4), (0, 1), [-0.8, 0.8], [], "place on the line", "electron density", ["inside atom", "inside atom"])
    s = np.linspace(-1.4, 1.4, 281)
    peaks = 0.92 * (np.exp(-np.abs(np.abs(s) - 0.8) * 5.5))
    one = np.maximum(peaks, 0) + 0.26 * np.exp(-(s / 0.55) ** 2)
    two = np.maximum(peaks, 0) + 0.045 * np.exp(-(s / 0.55) ** 2)
    c.path([at(a, min(b, 1)) for a, b in zip(s, one)], color=SMALL_RING, width=1.6)
    c.path([at(a, min(b, 1)) for a, b in zip(s, two)], color=LARGE_RING, width=1.4, dash="dashed")
    x = at(0, 0)[0]
    lines(c, 9.9, 4.2, ["Opinion 1:", "density in the", "middle, a bond"], SMALL_RING, pos="right")
    lines(c, 9.9, 2.4, ["Opinion 2:", "little there,", "no bond"], LARGE_RING, pos="right")
    model(c, 13.2, 5.9)
