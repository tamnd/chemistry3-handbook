"""P4, Chapter 2, fig:fad-half-lives-as-steps. Three halvings of the orders 0, 1/2, 1 and 2 as steps, and the curve through them."""

from _p4_02 import COLOUR, FULL, NAME, frame, left, page, when

from chb.figlib import figure


@figure("p4-02-half-lives-as-steps", size=(FULL, 2.2), kind="graph",
        alt="Four stairs that go down from 1 to a half, a quarter and an eighth, for the orders 0, one half, 1 and 2. The lengths of the three steps, "
            "in first half-lives, are 1, 0.5 and 0.25 for order 0; 1, 0.71 and 0.5 for one half; 1, 1 and 1 for one; 1, 2 and 4 for two.")
def stairs(c):
    page(c, FULL, 2.2)
    x0 = 0.8
    for n in (0, 0.5, 1, 2):
        ts = [when(n, 0.5 ** k) for k in range(4)]
        span = 3 if n < 2 else 7
        w = 2.3 if n < 2 else 3.6
        f = frame(c, (0, span), (0, 1), (x0, 0.85, x0 + w, 4.1))
        f.axes("t/t_{1/2}" if n == 2 else "", "", xticks=range(span + 1), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"] if n == 0 else ["", "", ""], over=0.15)
        col = COLOUR[n]
        f.curve(lambda x, n=n: left(n, x), 0, span if n >= 1 else when(n, 0), color=col, width=0.8)
        for k in range(3):
            c.path([f(ts[k], 0.5 ** k), f(ts[k + 1], 0.5 ** k), f(ts[k + 1], 0.5 ** (k + 1))], color=col, width=1.7)
            d = ts[k + 1] - ts[k]
            if n >= 1 or k < 2:
                c.text(f((ts[k] + ts[k + 1]) / 2, 0.5 ** k), f"{d:.2f}".rstrip("0").rstrip("."), pos="above right" if n < 1 and k else "above", gap=2, tick=True, color=col)
        c.label((x0 + w / 2, 5.15), "\\text{order }" + NAME[n], pos="center", color=col)
        x0 += w + 0.68
