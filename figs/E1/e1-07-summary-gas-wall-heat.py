"""E1, Chapter 7, fig:bak-summary-gas-wall-heat. The three things that lift a dough, what each does, and what happens without it."""

from _e1_07 import CRUST, DOUGH, page, slice_of_cake

from chb.figlib import BACK, FULL, figure, tint

H = 3.0
BOXES = ((0.1, "gas", ("acid and baking soda", "or yeast and sugar", "or beaten air"), "without it: flat"),
         (4.7, "wall", ("gluten stretches,", "starch and protein", "get stiff in the heat"), "without it: it falls"),
         (9.3, "heat", ("gas needs more room,", "steam fills the bubbles,", "the wall sets"), "without it: raw"))


@figure("e1-07-summary-gas-wall-heat", size=(FULL, H), kind="map",
        alt="Three boxes. Gas: from an acid and baking soda, from yeast and sugar, or beaten air; without it the dough stays flat. Wall: gluten stretches, starch and protein "
            "get stiff; without it the cake falls. Heat: the gas needs more room, steam fills the bubbles, the wall sets; without it the dough is raw. All three point to a "
            "high cake.")
def summary_gas_wall_heat(c):
    page(c, FULL, H)
    for x, name, words, lost in BOXES:
        c.path([(x, 3.5), (x + 4.05, 3.5), (x + 4.05, 7.5), (x, 7.5)], closed=True, color="muted", width=0.9, fill=tint(DOUGH, 0.9), layer=BACK)
        c.text((x + 0.25, 7.0), name, pos="right", gap=0, color="#BE123C")
        for k, line in enumerate(words):
            c.text((x + 0.25, 6.3 - 0.55 * k), line, pos="right", gap=0)
        c.text((x + 0.25, 3.95), lost, pos="right", gap=0, color="mutedtext")
    slice_of_cake(c, 4.7, 0.2, 4.05, 2.3, DOUGH, 0.62, CRUST, 2.2, n=70, seed=9)
    c.path([(6.72, 3.4), (6.72, 2.65)], color="muted", width=1.2, arrow="->")
    c.path([(2.1, 3.4), (2.1, 1.3), (4.5, 1.3)], color="muted", width=1.2, arrow="->")
    c.path([(11.3, 3.4), (11.3, 1.3), (8.95, 1.3)], color="muted", width=1.2, arrow="->")
