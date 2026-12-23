"""P4, Chapter 2, fig:fad-ratio-against-order. The order from the ratio of two half-lives, with the band of an error of 3 percent."""

import math

from _p4_02 import FILL, USED, WIDE, frame, np, page, tint

from chb.figlib import figure

U = math.sqrt(2) * 0.03


@figure("p4-02-ratio-against-order", size=(WIDE, 2.5), kind="graph",
        alt="The order against the second half-life over the first, from 0.5 to 4. The curve rises from 0 at a ratio of 0.5 to 1 at 1, 1.5 at 1.41, "
            "2 at 2 and 3 at 4. A narrow band around it shows the error, about 0.06 in the order. Dots mark the orders 1, three halves and 2.")
def ratio(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 4), (0, 3), (1.1, 0.95, 8.6, 5.6))
    f.axes("t_\\mathrm{second}/t_\\mathrm{first}", "n", xticks=range(5), yticks=range(4), over=0.25)
    n = lambda r: 1 + math.log2(r)                     # noqa: E731
    xs = np.linspace(0.5, 4, 90)
    c.path([f(x, n(x) + U / math.log(2)) for x in xs] + [f(x, n(x) - U / math.log(2)) for x in xs[::-1] if n(x) > U / math.log(2)] + [f(0.52, 0)],
           closed=True, color=None, fill=tint(USED, 0.75), layer=FILL)
    f.curve(n, 0.5, 4, color=USED, width=1.4)
    for r, words, pos in ((1, "1", "above left"), (2 ** 0.5, r"\tfrac{3}{2}", "above left"), (2, "2", "above left")):
        c.point(f(r, n(r)), color=USED, r=2.4)
        c.label(f(r, n(r)), words, pos=pos, gap=5)
