"""A2, Chapter 11, fig:noe-summary. Four steps from the combs to one place on the ring, with lines for the reader's own case."""

from _a2_11 import FULL, GREY, HMBC, NOE, PROTON, Signal, between, comb, figure, frames, hydrogens, np, page, ring, way, words


@figure("a2-11-summary-place-on-a-ring", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four frames. First, the combs: a doublet, a doublet and a single line; how many have a large step? Second, one spot: a ring with an "
            "arrow of three bonds from the CH3 group to the carbon atom with the OH; which carbon atom does it see? Third, near in space: a "
            "dotted thread from the CH3 group to the hydrogen atom beside it; who grows? Fourth, one set or two: a large and a small line. "
            "Each frame has an empty line for an answer.")
def steps(c):
    page(c, FULL, 3.0)
    f = frames(c, ("1. The combs", "2. One spot", "3. Near in space", "4. One set or two"), 6.85, gap=0.16)
    asks = (("how many large", "steps?"), ("which carbon atom", "does the group see?"), ("whose line grows?", "none: no verdict"), ("is there a second", "line everywhere?"))
    for (x, a, b), (u, v) in zip(f, asks, strict=True):
        words(c, x, 2.3, u)
        words(c, x, 1.85, v)
        words(c, x, 1.15, "in my case:")
        c.segment((a + 0.3, 0.45), (b - 0.3, 0.45), color=GREY, width=0.8, dash="dotted")
    x, a, b = f[0]
    d = ((8.0, 1),)
    comb(c, (a + 0.2, b - 0.2, 3.6, 6.4), (Signal(7.0, 1, d), Signal(6.85, 1, d), Signal(6.7, 1)), 7.1, 6.6, axis="", mhz=300)
    x, _, _ = f[1]
    m = ring(c, "carvacrol", x - 0.25, 4.6, 0.55, middle="all")
    way(c, m, m.part["CH3"][0], m.part["ring"][0], HMBC, numbers=False)
    x, _, _ = f[2]
    me = m.mol._near(m.part["CH3"][0])[0]
    beside = next(i for i in m.mol._near(me) if m.mol.atoms[i].symbol == "C" and m.mol.atoms[i].h == 1)
    n = ring(c, "carvacrol", x - 0.25, 4.6, 0.55, middle="all", h=[beside + 1])
    h = hydrogens(n, beside)
    between(c, np.array(n.at[n.part["CH3"][0]]), np.array(n.at[h[0]]), colour=NOE, bend=0.35, short=0.24, width=1.9)
    x, a, b = f[3]
    s = comb(c, (a + 0.2, b - 0.2, 3.6, 6.4), (Signal(2.28, 0.2), Signal(2.21, 0.8)), 2.34, 2.15, axis="")
    s.name(2.28, 0.24, "?", colour=PROTON)
