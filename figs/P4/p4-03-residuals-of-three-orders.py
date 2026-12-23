"""P4, Chapter 3, fig:hon-residuals-of-three-orders. Three laws through run 26 and what each leaves over."""

from _p4_03 import BACK, C26, FORMED, FORWARD, FULL, T26, dots, frame, law, left_over, np, page

from chb.figlib import figure

FITS = {n: law(n, T26, C26) for n in (0, 1, 2)}
assert [round(float(abs(FITS[n].r).max()), 1) for n in (0, 1, 2)] == [32.0, 0.8, 28.0]
assert [round(float(abs(FITS[n].r).mean()), 2) for n in (0, 1, 2)] == [14.53, 0.35, 13.48]


@figure("p4-03-residuals-of-three-orders", size=(FULL, 3.1), kind="graph",
        alt="Three columns for order 0, 1 and 2. Above, the 16 dots of run 26 with the best curve of the order: a straight line that ends at zero, an "
            "exponential through all dots, and a curve that is too steep first and too flat later. Below, the residuals on one scale from minus 35 "
            "to plus 35 mmHg: a bow of plus, minus, plus for order 0, a flat row for order 1, a bow of minus, plus, minus for order 2.")
def orders(c):
    page(c, FULL, 3.1)
    for i, (n, colour) in enumerate(((0, BACK), (1, FORWARD), (2, FORMED))):
        x = 1.05 + 4.25 * i
        f = frame(c, (0, 40), (0, 350), (x, 3.75, x + 3.3, 6.95))
        f.axes("", "c" if i == 0 else "", "", "mmHg" if i == 0 else "", xticks=(0, 20, 40), yticks=(0, 100, 200, 300), over=0.15,
               xticklabels=("", "", ""), yticklabels=None if i == 0 else [""] * 4)
        f.curve(FITS[n].f, next(t for t in np.linspace(0, 5, 101) if FITS[n].f(t) < 345), 39, color=colour)
        dots(c, f, T26, C26, r=1.4)
        c.text((x + 2.3, 6.65), f"order {n}", pos="center", color=colour)
        g = frame(c, (0, 40), (-35, 35), (x, 0.9, x + 3.3, 3.3))
        g.axes("t" if i == 2 else "", "", "min" if i == 2 else "", "", xticks=(0, 20, 40), yticks=(-30, 0, 30), over=0.15,
               yticklabels=None if i == 0 else [""] * 3)
        left_over(c, g, T26, FITS[n].r, color=colour, r=1.4)
