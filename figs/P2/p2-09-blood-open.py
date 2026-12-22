"""P2, Chapter 9, fig:buf-blood-open. The buffer of the blood has a door on each side."""

from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint


def box(c, x0, y0, x1, y1, words, fill):
    """A box with one or two lines of words."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, color="ink", width=0.8)
    for k, w in enumerate(words):
        c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.42 * (len(words) - 1) - 0.84 * k), w)


@figure("p2-09-blood-open", size=(FULL, 2.6), kind="drawing", aspect="auto",
        alt="In the middle a large box, the blood, with two parts: HCO3-, 24 mmol/L, and dissolved CO2, 1.2 mmol/L. From the "
            "muscles at the left an arrow brings lactic acid; it turns HCO3- into CO2. From the CO2 an arrow goes up to the "
            "lungs, in minutes. From the kidneys below an arrow brings HCO3-, in days.")
def blood_open(c):
    c.path([(3.4, 0), (11.6, 0), (11.6, 2.6), (3.4, 2.6)], closed=True, fill=tint("#C4203A", 0.8), color="ink", width=1.0)
    box(c, 3.9, 0.45, 6.8, 2.1, ("$\\mathrm{HCO_3^-}$", "24 mmol/L"), tint(BASE, 0.6))
    box(c, 8.2, 0.45, 11.1, 2.1, ("$\\mathrm{CO_2}$", "1.2 mmol/L"), tint(ACID, 0.6))
    c.arrow((6.95, 1.27), (8.05, 1.27), color="accent", width=1.6)
    c.label((7.5, 1.4), "+\\,\\mathrm{H^+}", pos="above", tick=True, gap=1)
    box(c, -0.6, 0.6, 1.8, 1.95, ("muscles",), "#F4F5F7")
    c.arrow((1.9, 1.27), (3.35, 1.27), width=1.1)
    c.text((2.6, 1.45), "acid", pos="above", gap=1, tick=True)
    box(c, 13.2, 2.1, 15.6, 3.45, ("lungs",), "#F4F5F7")
    c.arrow((11.15, 1.6), (13.1, 2.7), width=1.1)
    c.text((11.7, 2.75), "minutes", pos="above", gap=1, tick=True)
    box(c, 13.2, -1.1, 15.6, 0.25, ("kidneys",), "#F4F5F7")
    c.path([(13.15, -0.7), (5.35, -0.7), (5.35, -0.4)], width=1.1)
    c.arrow((5.35, -0.45), (5.35, 0.42), width=1.1)
    c.text((9.3, -0.75), "days", pos="below", gap=1, tick=True)
    c.text((3.4, 2.7), "blood", pos="above right", gap=1, tick=True)
    c.view(-0.8, 15.8, -1.6, 3.6)
