"""P9, Chapter 8: the figures of the third section, and the two curves of the same form in the fifth section and in the problems. A share is kt/(1 + kt)."""

from _p9_nap import (
    ACID,
    BASE,
    FULL,
    GREY,
    INK,
    Plot,
    W,
    bold,
    card,
    figure,
    np,
    page,
    power,
    rows,
    star,
    words,
)
from _streams import split

COLOURS = "real"
LOSS = {r["liquid"]: float(r["k_per_s"]) for r in rows("acids-in-light", "extract", "time-for-a-proton.csv") if r["acid"] == "B"}


def share(k, tau):
    """The share that takes the step before the light comes, for a rate constant k per second and a lifetime tau in seconds."""
    return k * tau / (1 + k * tau)


@figure("p9-08-proton-against-the-clock", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A stream comes from the left, from the excited pyranine. Nearly all of it goes up to the right as the loss of the proton within 90 picoseconds, 97.8 percent. A thread goes down as the glow of the acid within 4 nanoseconds, 2.2 percent.")
def clock(c):
    """P9, Chapter 8, fig:nap-clock."""
    page(c, FULL, 2.3)
    a, b = 1 / 0.090, 1 / 4.0            # per nanosecond
    s = a / (a + b)
    assert round(s, 3) == 0.978
    split(c, 3.2, 3.0, 5.0, 8.4, [(a, BASE, 3.7), (b, ACID, 1.0)], scale=0.18)
    card(c, 0.1, 2.35, 3.0, 3.65, color="muted")
    words(c, 1.55, 3.25, "excited")
    words(c, 1.55, 2.75, "pyranine")
    star(c, 3.0, 3.65, 0.2)
    words(c, 9.15, 4.0, bold("the proton goes: 97.8 \\%"), pos="right", color=BASE)
    words(c, 9.15, 3.45, "within 90 ps", pos="right", color=BASE)
    words(c, 9.15, 1.25, bold("glow of the acid: 2.2 \\%"), pos="right", color=ACID)
    words(c, 9.15, 0.7, "all else, within 4 ns", pos="right", color=ACID)
    words(c, 3.2, 5.3, "the width is the rate constant", pos="right", color=GREY)


@figure("p9-08-right-but-too-late", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share that loses its proton in time, from 0 to 1, against the rate constant from ten to the seventh to ten to the twelfth per second. The curve is one half at 2.5 times ten to the eighth. Five dots for one photoacid: acetone 0.50, DMSO 0.83, ethanol 0.95, methanol 0.97, water 0.999.")
def late(c):
    """P9, Chapter 8, fig:nap-too-late."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.15, 12.9, 6.0), (7, 12), (0, 1.05))
    p.axes(xticks=range(7, 13), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="rate constant for the loss of the proton, $\\mathrm{s^{-1}}$", ylabel="share in time", fx=lambda n: power(int(n)))
    p.curve(lambda x: share(10**x, 4e-9), color=BASE, width=2.0)
    want = {"water": 0.999, "methanol": 0.97, "ethanol": 0.95, "DMSO": 0.83, "acetone": 0.50}
    for name, s in want.items():
        y = share(LOSS[name], 4e-9)
        assert round(y, 3 if name == "water" else 2) == s
        p.dots([np.log10(LOSS[name])], [y], r=2.4, color=INK)
    for name, start in (("methanol", (10.25, 0.78)), ("ethanol", (9.95, 0.62)), ("DMSO", (9.4, 0.62)), ("acetone", (8.75, 0.4))):
        p.show(name, start, np.log10(LOSS[name]) + 0.02, share(LOSS[name], 4e-9) - 0.03, pos="right")
    p.level(0.5, b=np.log10(2.5e8))
    p.upright(np.log10(2.5e8), y1=0.5)
    p.text(np.log10(LOSS["water"]), 0.9, "water")
    p.text(8.47, 0.07, "one loss in 4 ns", color=GREY, pos="right")


@figure("p9-08-check-enough-time", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share in time against the rate constant from ten to the sixth to ten to the eleventh per second, for a lifetime of 10 nanoseconds. Point Q lies at ten to the seventh near 0.1, P at ten to the eighth at one half, and R at ten to the ninth near 0.9.")
def enough(c):
    """P9, Chapter 8, fig:nap-check-time. Invented."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.15, 12.9, 5.7), (6, 11), (0, 1.05))
    p.axes(xticks=range(6, 12), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="rate constant for the loss of the proton, $\\mathrm{s^{-1}}$", ylabel="share in time", fx=lambda n: power(int(n)))
    for y in (0.25, 0.5, 0.75, 1):
        p.level(y, color="#D1D5DB", width=0.6, dash="solid")
    p.curve(lambda x: share(10**x, 1e-8), color=BASE, width=2.0)
    for name, x, s in (("Q", 7, 0.09), ("P", 8, 0.5), ("R", 9, 0.91)):
        y = share(10**x, 1e-8)
        assert round(y, 2) == s
        p.dots([x], [y], r=2.6, color=INK, hollow=True)
        p.text(x - 0.1, y + 0.08, bold(name), pos="left")
    words(c, W - 0.05, 6.15, "lifetime 10 ns", pos="left", color=GREY)


@figure("p9-08-long-life-pays", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of excited molecules that meet a partner in time, against its concentration from ten to the minus five to 1 mole per litre. The curve for 650 nanoseconds reaches one half at 0.0002. The curve for 4 nanoseconds reaches one half at 0.034. At 0.010 the shares are 0.98 and 0.23.")
def life(c):
    """P9, Chapter 8, fig:nap-long-life."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.15, 12.9, 5.7), (-5, 0), (0, 1.05))
    p.axes(xticks=range(-5, 1), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="partner, mol/L", ylabel="share that meets a partner in time", fx=lambda n: "1" if n == 0 else power(int(n)))
    for tau, color, s in ((650e-9, "#B45309", 0.98), (4e-9, ACID, 0.23)):
        p.curve(lambda x, tau=tau: share(7.4e9 * 10**x, tau), color=color, width=2.0)
        y = share(7.4e9 * 0.010, tau)
        assert round(y, 2) == s
        p.dots([-2], [y], r=2.6, color=color)
        p.text(-1.9, y - 0.07, f"{s}", color=color, pos="right")
    p.upright(-2)
    p.text(-4.25, 0.62, "lives 650 ns", color="#B45309", pos="center")
    p.text(-0.85, 0.52, "lives 4 ns", color=ACID, pos="right")
    words(c, W - 0.05, 0.3, "model", pos="left", color=GREY)


def base_share(ph, k=1.5, pka=9.0, star_=3.0):
    a = 1 / (1 + 10 ** (np.asarray(ph, float) - pka))
    return ((1 - a) * (1 + k) + a * k) / (1 + k + k * 10 ** (star_ - np.asarray(ph, float)))


@figure("p9-08-problem-glow-in-two-steps", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share of the base in the glow against the pH from 0 to 12, with a fine grid. The curve rises from 0 to a flat piece at 0.6, with the middle of this step near pH 2.8, and then from 0.6 to 1 with the middle of the step at pH 9.")
def steps(c):
    """P9, Chapter 8, fig:nap-problem-steps. Invented."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.15, 12.9, 6.0), (0, 12), (0, 1))
    p.axes(xticks=range(13), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="pH", ylabel="share of the base in the glow")
    for x in range(1, 13):
        p.upright(x, color="#D1D5DB", width=0.6, dash="solid")
    for y in (0.2, 0.4, 0.6, 0.8, 1):
        p.level(y, color="#D1D5DB", width=0.6, dash="solid")
    p.curve(base_share, color=BASE, width=2.2)
    assert abs(float(base_share(6)) - 0.6) < 1e-3
    middle = 3.0 + np.log10(1.5 / 2.5)
    assert round(middle, 1) == 2.8 and abs(float(base_share(middle)) - 0.3) < 1e-3 and abs(float(base_share(9)) - 0.8) < 1e-3
    p.dots([middle, 9], [float(base_share(middle)), float(base_share(9))], r=2.6, color=INK, hollow=True)



