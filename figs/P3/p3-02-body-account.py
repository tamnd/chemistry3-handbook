"""P3, Chapter 2, fig:acc-body. One floor for a person of 60 kg; a quarter for the lifting is an assumption."""

from _p3 import GREY, STRUT, page
from _p3_border import balance, border, crossing

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.35
LIFT = 60 * 9.81 * 3.0 / 1000
STOCK_KJ = -4 * LIFT
assert round(LIFT, 2) == 1.77 and round(STOCK_KJ, 1) == -7.1 and round(3 * LIFT, 1) == 5.3
balance([-LIFT, -3 * LIFT], STOCK_KJ, tolerance=0.01)


@figure("p3-02-body-account", size=(W, H), kind="drawing",
        alt="A dashed border around a person. Work of minus 1.77 kilojoules goes out, for a height of 3.0 metres. Heat of minus 5.3 kilojoules goes out into the air. The stock of the body falls by 7.1 kilojoules. "
            "On the right a person of 60 kilograms stands on a stair.")
def body(c):
    page(c, W, H)
    s = border(c, 5.6, 2.7, 3.4, 3.4, name="the body")
    ph.person(c, (5.6, 1.95), h=2.1, arm=-60)
    c.text((5.6, 1.45), r"$\Delta U = -7.1$ kJ")
    crossing(c, s, "left", "heat", -3 * LIFT, unit="kJ", digits=1, length=2.5, full=7.1)
    crossing(c, s, "right", "work", -LIFT, unit="kJ", digits=2, length=2.5, full=7.1)
    c.text((1.9, 1.9), STRUT + "into the air", color="mutedtext")
    c.path([(10.3, 1.0), (10.3, 1.5), (10.75, 1.5), (10.75, 2.0), (11.2, 2.0), (11.2, 2.5), (11.65, 2.5), (11.65, 3.0), (12.1, 3.0), (12.1, 3.5), (12.55, 3.5), (12.55, 4.0), (13.2, 4.0)], color="ink", width=1.3)
    c.segment((9.9, 1.0), (13.2, 1.0), color="ink", width=1.3)
    c.arrow((13.05, 2.5), (13.05, 3.95), color=GREY, width=0.9)
    c.arrow((13.05, 2.5), (13.05, 1.05), color=GREY, width=0.9)
    c.text((12.95, 1.6), STRUT + "3.0 m", pos="left", gap=0)
    ph.person(c, (12.85, 4.0), h=1.5, arm=-60)
    c.text((11.4, 0.55), STRUT + "60 kg, one floor", color="mutedtext")
