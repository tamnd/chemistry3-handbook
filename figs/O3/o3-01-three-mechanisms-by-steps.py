"""O3, Chapter 1: three mechanisms by steps."""

from _o3_01 import GREY, IN, LEFT_OVER, MODELS, axes, np, page, way, words

from chb.figlib import FULL, figure

def course(kind, back=200.0, share=0.05, last=3.0, n=6000):
    """The amounts of A, of the hidden species and of P. One step: A + B -> P with k = 1. Balance: A + B <=> I with the constants
    share * back and back, and I -> P with 1 / share, so that k2 K = 1. Dead end: A + B -> P with 1 and A + B <=> D."""
    h, y, out = last / n, np.array([1.0, 0.0, 0.0]), []
    on = share * back if kind else 0.0
    direct, out_of = (0.0, 1 / share) if kind == 1 else (1.0, 0.0)

    def slope(v):
        a, x, _ = v
        into, home, made, through = on * a * a, back * x, direct * a * a, out_of * x
        return np.array([home - into - made, into - home - through, made + through])

    for i in range(n + 1):
        if i % 40 == 0:
            out.append((i * h, *y))
        k1 = slope(y)
        k2 = slope(y + h / 2 * k1)
        k3 = slope(y + h / 2 * k2)
        k4 = slope(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return out


@figure("o3-01-three-mechanisms-by-steps", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three panels with the amounts of the species against the time, for the three mechanisms with invented constants. In "
            "each one A falls from 1 and P rises from 0, and the two curves are nearly the same in all three. In the second and the "
            "third panel a hidden species, I or D, is drawn ten times too high: it jumps up at the start and falls slowly.")
def three_mechanisms_by_steps(c):
    page(c, FULL, 2.75)
    for k, (t, hidden) in enumerate((("one step", ""), ("a balance, then a slow step", "I"), ("a dead end beside the way", "D"))):
        x0 = 0.75 + 4.5 * k
        at = axes(c, (x0, x0 + 3.6, 1.6, 5.9), (0, 3), (0, 1), [], [0, 0.5, 1] if k == 0 else [], "time", "", ywords=["0", "0.5", "1"] if k == 0 else None)
        words(c, x0 + 1.8, 6.4, t)
        run = course(k)
        c.path([at(q[0], q[1]) for q in run], color=IN, width=1.4)
        c.path([at(q[0], q[3]) for q in run], color=LEFT_OVER, width=1.9)
        words(c, at(2.6, 0)[0], at(0, 0.36)[1], "A", IN)
        words(c, at(2.6, 0)[0], at(0, 0.82)[1], "P", LEFT_OVER)
        if hidden:
            ink = MODELS["C" if k == 1 else "B"]
            c.path([at(q[0], 10 * q[2]) for q in run], color=ink, width=1.2, dash="dashed")
            words(c, at(1.3, 0)[0], at(0, 0.2)[1], hidden, ink)
    c.segment((3.3, 0.5), (4.2, 0.5), color=GREY, width=1.2, dash="dashed")
    words(c, 4.4, 0.5, "the hidden species, drawn ten times too high", "mutedtext", pos="right")
