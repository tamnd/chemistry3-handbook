"""P4, Chapter 2, fig:fad-error-bends-so-first. The orders 1/2, 1 and 2, each with its first three half-lives below."""

from _p4_02 import FULL, NAME, frame, left, page, tint, when

from chb.figlib import figure


@figure("p4-02-error-bends-so-first", size=(FULL, 2.6), kind="graph",
        alt="Three falling curves that look alike at first sight. Below each lies a bar of three pieces, its first three half-lives. For the order one half "
            "the pieces get shorter, 1, 0.71 and 0.5. For the order one they are equal. For the order two they are 1, 2 and 4.")
def bends(c):
    page(c, FULL, 2.6)
    for i, n in enumerate((0.5, 1, 2)):
        x0 = 0.75 + 4.45 * i
        last = when(n, 0.125)
        f = frame(c, (0, last), (0, 1), (x0, 1.9, x0 + 3.5, 5.0))
        f.axes("t" if i == 2 else "", "c", xticks=(), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.2)
        f.curve(lambda t, n=n: left(n, t), 0, last, color="ink", width=1.6)
        ts = [when(n, 0.5 ** k) for k in range(4)]
        for k in range(3):
            a, b = f(ts[k], 0)[0], f(ts[k + 1], 0)[0]
            c.path([(a, 0.75), (b, 0.75), (b, 1.2), (a, 1.2)], closed=True, color="ink", width=0.7, fill=tint("accent", 0.35 + 0.25 * k))
            c.text(((a + b) / 2, 0.42), f"{ts[k + 1] - ts[k]:.2f}".rstrip("0").rstrip("."), pos="center", tick=True)
            c.helper(f(ts[k + 1], 0.5 ** (k + 1)), (b, 1.2))
            c.point(f(ts[k + 1], 0.5 ** (k + 1)), color="ink", r=1.8)
        c.label((x0 + 1.9, 5.95), "\\text{order }" + NAME[n], pos="center")
