"""M2, Chapter 7, fig:rtb-why-pairs. The electrons win a little, the frame costs a little, and the sum has its lowest place off the middle. Model."""

from _m2_bands import (
    ANTI,
    BAND,
    BOND,
    FULL,
    figure,
    math,
    note,
    np,
    page,
    pair_band,
    pl,
    say,
)

T = (np.arange(20000) + 0.5) / 20000 * math.pi


def electrons(d):
    """Energy of the electrons of one atom, in |beta|, with the links 1 + d and 1 - d and one electron from each atom, against equal links."""
    return -float(np.mean(pair_band(T, 1 + d, 1 - d))) + 4 / math.pi


D0 = 0.10
STIFF = -(electrons(D0 + 1e-3) - electrons(D0 - 1e-3)) / 2e-3 / D0            # chosen so that the lowest place is at 0.10


def total(d):
    return electrons(d) + STIFF * d * d / 2


assert 3.2 < STIFF < 3.5 and abs(electrons(D0) + 0.0204) < 1e-4 and total(D0) < 0 and total(0.01) < 0
assert min(np.linspace(0, 0.18, 181), key=total) == D0 or abs(min(np.linspace(0, 0.18, 181), key=total) - D0) < 0.0011


@figure("m2-07-why-the-chain-pairs", size=(FULL, 3.0), kind="graph",
        alt="A graph over the shift of the atoms, from pairs at the left through equal links in the middle to pairs the other way at the right. The energy of the electrons falls "
            "to both sides, the energy of the frame rises to both sides like a bowl, and their sum has a small hill in the middle and two lowest places at links of 1.1 and 0.9.")
def why(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (-0.17, 0.17), (-50, 50), box=(1.6, 1.2, 9.6, 6.6))
    f.axes(x="", y="", xticks=[-0.1, 0, 0.1], yticks=[-40, -20, 0, 20, 40], grid=False)
    d = np.linspace(-0.165, 0.165, 121)
    for g, ink, w in ((electrons, BOND, 1.8), (lambda x: STIFF * x * x / 2, ANTI, 1.8), (total, BAND, 2.6)):
        c.path([f(x, 1000 * g(abs(x))) for x in d], color=ink, width=w)
    c.segment(f(-0.17, 0), f(0.17, 0), color="muted", width=0.6, dash="dashed")
    for s in (-1, 1):
        c.point(f(s * D0, 1000 * total(D0)), color=BAND, r=2.8)
    say(c, 9.8, f(0, 1000 * STIFF * 0.0136)[1], "what the frame", "of the chain costs", pos="right", color=ANTI)
    say(c, 9.8, f(0, 1000 * total(0.165))[1] + 0.35, "the sum", pos="right", color=BAND)
    say(c, 9.8, f(0, 1000 * electrons(0.165))[1] + 0.6, "what the electrons", "win", pos="right", color=BOND)
    say(c, 1.75, 7.2, "energy of each atom, in thousandths of $|\\beta|$", pos="right")
    say(c, 5.6, 0.35, "pairs one way, equal links, pairs the other way")
    note(c, 13.2, 0.35)
