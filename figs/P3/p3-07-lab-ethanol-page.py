"""P3, Chapter 7, fig:pot-lab-ethanol-page. One row of the table of 1913 and what follows from it."""

from _p3 import page
from _p3_07 import ALCOHOL, N_A, N_B, RHO, STOCK, VM, WATER, X, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROW = 50
assert RHO[ROW] == 0.91384
assert (round(N_A[ROW], 3), round(N_B[ROW], 3), round(X[ROW], 4), round(100 / RHO[ROW], 2), round(VM[ROW], 3)) == (2.775, 1.085, 0.2811, 109.43, 28.343)


@figure("p3-07-lab-ethanol-page", size=(FULL, 2.8), kind="drawing",
        alt="A strip of the table with the row 50 percent, 0.91384 g/mL. Arrows lead to what is computed from it: for 100 g of mixture "
            "2.775 mol of water, 1.085 mol of alcohol, 109.43 cubic centimetres. From these follow the mole fraction 0.2811 and 28.343 cubic centimetres for one mole of mixture.")
def one_row(c):
    page(c, FULL, 2.8)

    def box(x0, y0, x1, y1, rows, colour, fill="white"):
        c.rounded_rect(x0, y0, x1, y1, 0.1, color=colour, width=1.0, fill=fill)
        for k, t in enumerate(rows):
            y = (y0 + y1) / 2 + 0.24 * (len(rows) - 1) - 0.48 * k
            words(c, ((x0 + x1) / 2, y), t, color="ink" if k else "mutedtext" if len(rows) > 1 else "ink", size="footnotesize" if not k and len(rows) > 1 else None)

    words(c, (1.75, 6.75), "printed in 1913")
    words(c, (6.75, 6.75), "in 100 g of mixture")
    words(c, (11.55, 6.75), "in one mole")
    for k, r in enumerate((48, 49, 50, 51, 52)):
        y = 5.5 - 0.72 * k
        c.rounded_rect(0.2, y - 0.33, 3.3, y + 0.33, 0.04, color="ink" if r == ROW else "muted", width=1.1 if r == ROW else 0.5, fill="#FFF7D6" if r == ROW else "white")
        words(c, (0.95, y), f"{r} \\%", color="ink" if r == ROW else "mutedtext")
        words(c, (2.35, y), f"{RHO[r]:.5f}", color="ink" if r == ROW else "mutedtext")
    words(c, (1.75, 1.95), "by weight, and g/mL", size="footnotesize", color="mutedtext")
    y3 = 5.5 - 1.44
    for y, rows, colour in ((5.45, ("water", f"{N_A[ROW]:.3f} mol"), WATER), (y3, ("alcohol", f"{N_B[ROW]:.3f} mol"), ALCOHOL), (2.67, ("volume", f"{100 / RHO[ROW]:.2f} cm³"), STOCK)):
        box(5.5, y - 0.55, 8.0, y + 0.55, rows, colour, tint(colour, 0.9))
        c.arrow((3.4, y3), (5.4, y), color="muted", width=1.0)
        c.arrow((8.1, y), (10.15, 4.75 if y > 4 else 3.35), color="muted", width=1.0)
    c.arrow((8.1, 5.45), (10.15, 3.55), color="muted", width=1.0)
    c.arrow((8.1, y3), (10.15, 3.45), color="muted", width=1.0)
    box(10.25, 4.3, 12.95, 5.45, ("mole fraction", f"{X[ROW]:.4f}"), "ink")
    box(10.25, 2.75, 12.95, 3.9, ("volume", f"{VM[ROW]:.3f} cm³"), "ink")
