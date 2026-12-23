"""P4, Chapter 3, fig:hon-interval-by-a-cut. The smallest Q for each k, run 26 with a free end."""

from _p4_03 import FORWARD, GONE26, HIDDEN, K3, NOTE3, T26, U3, WIDE, frame, np, page, tint

from chb.figlib import FILL, figure


def floor(k):
    m = np.column_stack([np.ones_like(T26), -np.exp(-k * T26)])
    b = np.linalg.lstsq(m, GONE26, rcond=None)[0]
    return float(((GONE26 - m @ b) ** 2).sum())


CUT = NOTE3.Q * (1 + 1 / 13)
assert f"{NOTE3.Q:.2f} {CUT:.2f}" == "1.50 1.62"
_in = [k for k in np.arange(0.0910, 0.0936, 0.00001) if floor(k) <= CUT]
A, B = min(_in), max(_in)
assert f"{A:.4f} {B:.4f}" == "0.0920 0.0926" and abs(B - K3 - U3) < 3e-5


@figure("p4-03-interval-by-a-cut", size=(WIDE, 2.5), kind="graph",
        alt="A bowl: the smallest Q against k from 0.0911 to 0.0935, with the floor at 1.50 near 0.0923. A level line at 1.62 cuts the bowl, and the "
            "two crossings lie at 0.0920 and 0.0926.")
def bowl(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0.0910, 0.0936), (1.4, 2.4), (1.2, 0.95, 8.9, 5.5))
    f.axes("k", "Q", "1/min", "\\mathrm{mmHg}^2", xticks=(0.0915, 0.0920, 0.0925, 0.0930), yticks=(1.5, 2.0), over=0.2,
           xticklabels=("0.0915", "0.0920", "0.0925", "0.0930"), yticklabels=("1.5", "2.0"))
    ks = np.linspace(A, B, 40)
    c.path([tuple(f(k, floor(k))) for k in ks], closed=True, color=None, fill=tint(FORWARD, 0.55), layer=FILL)
    lo, hi = (min(k for k in np.arange(0.0910, 0.0936, 0.00001) if floor(k) < 2.38), max(k for k in np.arange(0.0910, 0.0936, 0.00001) if floor(k) < 2.38))
    f.curve(floor, lo, hi, color=HIDDEN)
    c.segment(f(0.0913, CUT), f(0.0934, CUT), color=FORWARD, width=1.0)
    for k in (A, B):
        c.helper(f(k, 1.4), f(k, CUT))
    c.label(f(0.0934, CUT), "1.62", pos="above", gap=3, color=FORWARD)
    c.label(f(K3, NOTE3.Q), "1.50", pos="below", gap=4, color=HIDDEN)
    c.text(f(K3, 1.78), "the cut", pos="center", color=FORWARD)
