"""E1, Chapter 7, fig:bak-old-tin-test. Gas from a baking powder before and after storage (lubasch2018, Tables 5 and 6)."""

from _e1_07 import page

from chb.figlib import FILL, WIDE, figure, tint

H = 2.38
FRESH, STORE, DAMP30, DAMP90 = 15.96, 15.43, 12.84, 10.19             # g of CO2 from 100 g of powder
assert round(100 * STORE / FRESH) == 97 and round(100 * DAMP90 / FRESH) == 64 and round(100 * DAMP30 / FRESH) == 80


@figure("e1-07-old-tin-test", size=(WIDE, H), kind="graph",
        alt="Four bars: 16.0 g of carbon dioxide from the fresh powder, 15.4 g after 90 days in the store, 12.8 g after 30 days and 10.2 g after 90 days at 40 degrees "
            "in damp air.")
def old_tin_test(c):
    page(c, WIDE, H, 0.15)
    x0, k = 4.6, 0.32
    for y, name, more, v, colour in ((5.5, "fresh", "", FRESH, "muted"), (4.15, "90 days", "in the store", STORE, "muted"), (2.8, "30 days", "40 °C, damp", DAMP30, "accent"),
                                     (1.45, "90 days", "40 °C, damp", DAMP90, "accent")):
        c.path([(x0, y - 0.4), (x0 + k * v, y - 0.4), (x0 + k * v, y + 0.4), (x0, y + 0.4)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.8), layer=FILL)
        c.text((x0, y + (0.24 if more else 0)), name, pos="left", gap=5)
        if more:
            c.text((x0, y - 0.24), more, pos="left", gap=5, color="mutedtext")
        c.text((x0 + k * v, y), f"{v:.1f} g", pos="right", gap=4)
    c.segment((x0, 0.8), (x0, 6.1), width=1.0)
    c.text((x0 + 2.6, 0.35), "carbon dioxide from 100 g", color="mutedtext")
