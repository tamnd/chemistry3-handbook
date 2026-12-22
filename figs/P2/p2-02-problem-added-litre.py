"""P2, Chapter 2, fig:sol-exr-added-litre. For a problem: what the friend did with the stock and a litre of water."""

from _p2_02 import CLEAR, SUGAR, glass, tint

from chb.figlib import FULL, figure

STOCK, SHARE = 0.50, 0.100          # mol/L, L
assert abs(STOCK * SHARE / 1.0 - 0.050) < 1e-12 and round(STOCK * SHARE / 1.1, 4) == 0.0455


@figure("p2-02-problem-added-litre", size=(FULL, 1.95), kind="drawing",
        alt="At the left a small cup with 100 mL of the stock, 0.50 mol per litre. In the middle a jug that is full to its "
            "mark at one litre, with water. An arrow leads to a large jar with both of them, and a label that says 0.050 "
            "mol per litre with a question mark.")
def added_litre(c):
    glass(c, 0.8, 0, 1.9, 1.5, 0.75, fill=tint(SUGAR, 0.45))
    c.text((1.75, -0.7), "100 mL of stock")
    c.text((1.75, 2.4), "0.50 mol/L")
    c.text((5.2, 1.2), "+")
    glass(c, 7.4, 0, 3.6, 4.6, 0.8, fill=CLEAR)
    c.segment((7.4, 3.68), (8.1, 3.68), width=1.0)
    c.text((8.3, 4.1), "1 L", pos="right", gap=0)
    c.text((9.2, -0.7), "1 L of water")
    c.arrow((12.4, 2.0), (15.2, 2.0), width=1.2)
    glass(c, 16.8, 0, 3.9, 5.2, 0.78, fill=tint(SUGAR, 0.85))
    c.text((18.75, -0.7), "both together")
    c.rounded_rect(17.0, 1.5, 20.5, 2.8, 0.15, color="ink", width=0.6, fill="white")
    c.text((18.75, 2.15), "0.050 mol/L?")
    c.view(-1.0, 25.0, -1.2, 5.6)
