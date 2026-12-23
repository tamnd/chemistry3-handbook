"""P4, Chapter 6, fig:nev-added-from-outside. A <=> B + P, B -> C: the share of A with and without P at the start."""

from _p4_06 import FULL, HIDDEN, USED, frame, np, page

from chb.figlib import figure

K1, KM, K2, P = 1.0, 40.0, 10.0, 1.0                   # 1/h, L/(mol h), 1/h, mol/L


def run(p0, a0=1.0, end=4.0, n=4000):
    """The share of A by small steps (fourth order), with the steady state for B: dA/dt = -k1 k2 A/(k-1 P + k2)."""
    f = lambda a: -K1 * K2 * a / (KM * (p0 + a0 - a) + K2)   # noqa: E731
    a, h, out = a0, end / n, [a0]
    for _ in range(n):
        q1 = f(a)
        q2 = f(a + h * q1 / 2)
        q3 = f(a + h * q2 / 2)
        a += h * (q1 + 2 * q2 + 2 * q3 + f(a + h * q3)) / 6
        out.append(a)
    return np.array(out)


BARE, ADDED = run(0.0), run(P)
assert K1 * K2 / (KM * P + K2) == 0.2 and ADDED[-1] > BARE[-1] + 0.1


@figure("p4-06-added-from-outside", size=(FULL, 2.6), kind="graph",
        alt="The share of A against the time from 0 to 4 hours. Without P at the start the curve falls steeply at first and then bends and becomes slow. With P "
            "from outside it falls slowly from the first moment and stays above the other curve.")
def added(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 4), (0, 1.05), (1.0, 0.9, 12.4, 5.7))
    f.axes("t", "\\text{share of A that is left}", "h", "", xticks=range(5), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.3)
    ts = np.linspace(0, 4, 4001)
    c.path([f(t, a) for t, a in zip(ts[::40], BARE[::40], strict=True)], color=USED, width=1.5)
    c.path([f(t, a) for t, a in zip(ts[::40], ADDED[::40], strict=True)], color=HIDDEN, width=1.5, dash="dashed")
    c.text(f(1.9, BARE[1900]), "no P at the start", pos="below left", gap=4, color=USED)
    c.text(f(1.9, ADDED[1900]), "P from outside", pos="above right", gap=4, color=HIDDEN)
