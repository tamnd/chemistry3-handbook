"""Q1, Chapter 2, fig:box-flat-high-low-potential. One electron with 3 eV over a step of 2 eV: short and low waves, then long and high ones."""

from _q1_02 import BACK, HBAR2, INK, KINETIC, MOST, POTENTIAL, TOTAL, block, frame, math, np, page, text, upright, wave

from chb.figlib import figure

H = 2.9
E, V = 3.0, 2.0
KL, KR = math.sqrt(E / HBAR2), math.sqrt((E - V) / HBAR2)
assert (round(2 * math.pi / KL, 3), round(2 * math.pi / KR, 2)) == (0.708, 1.23)
PHASE = -0.35                                                  # of the wave on the left at the step


def psi(x):
    """A real wave: a sine on the left, and a sine that joins it without a kink on the right."""
    a, s = math.sin(PHASE), KL * math.cos(PHASE)
    return math.sin(KL * x + PHASE) if x < 0 else a * math.cos(KR * x) + s / KR * math.sin(KR * x)


@figure("q1-02-flat-high-low-potential", size=(MOST, H), kind="graph",
        alt="Above: a flat floor at zero that goes up by a step of 2 electronvolts, and a flat line of the total energy at 3. An arrow for the motion is 3 long on the left and 1 long on the "
            "right. Below: the wave is short and low on the left and long and high on the right, and it goes over the step without a kink.")
def step(c):
    page(c, MOST, H)
    f = frame(c, (-2.0, 2.6), (0, 3), (1.3, 3.9, 11.4, 6.7))
    upright(c, f, (0, 1, 2, 3))
    a, b = f(0, 0), f(2.6, V)
    block(c, a[0], a[1], b[0], b[1])
    c.path([f(-2, 0), f(0, 0), f(0, V), f(2.6, V)], color=POTENTIAL, width=1.8)
    c.segment(f(-2, E), f(2.6, E), color=TOTAL, width=1.6)
    for x, lo, words in ((-1.8, 0, "3 eV for the motion"), (1.1, V, "1 eV")):
        c.arrow(f(x, lo), f(x, E), color=KINETIC, width=1.2)
        text(c, *f(x, (lo + E) / 2), words, KINETIC, "right", gap=4)
    text(c, *f(2.6, E), "$E$", TOTAL, "right", gap=3)
    text(c, *f(2.6, V), "$V$", POTENTIAL, "right", gap=3)
    g = frame(c, (-2.0, 2.6), (-1.9, 1.9), (1.3, 0.75, 11.4, 3.45))
    base = g(0, 0)[1]
    c.path([g(-2, 0), g(2.6, 0)], color=INK, width=0.5, layer=BACK)
    wave(c, [g(x, psi(x)) for x in np.linspace(-2, 2.6, 500)], base)
    c.segment((a[0], 0.75), (a[0], a[1]), color=INK, width=0.5, dash="dotted")
    text(c, 1.15, base, r"$\psi$", INK, "left", gap=3)
    text(c, *g(-1.0, -1.9), "wave of 0.71 nm", INK, "below", gap=2)
    text(c, *g(1.3, -1.9), "wave of 1.23 nm", INK, "below", gap=2)
