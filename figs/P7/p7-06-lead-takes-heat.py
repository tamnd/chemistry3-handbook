"""P7, Chapter 6, fig:ent-lead-takes-heat. Chemistry and room pay, the wire gets both."""

from _p7 import STRUT, page
from _p7_06 import CELLS, T

from chb.figlib import FULL, figure, tint

L = CELLS["lead"]
ROOM_GIVES = T * L.s / 1000
assert [round(v, 1) for v in (-L.h, ROOM_GIVES, -L.g)] == [359.4, 11.9, 371.4]
K = 3.3 / 371.4


@figure("p7-06-lead-takes-heat", size=(FULL, 2.4), kind="drawing",
        alt="A broad band of 359.4 kilojoules comes from the chemistry on the left. A thin band of 11.9 kilojoules of heat comes from the room below. In the cell they join, and one band of 371.4 "
            "kilojoules of work leaves to the right, into the wire.")
def account(c):
    page(c, FULL, 2.4)
    top, thin = 4.9, K * ROOM_GIVES
    low = top + K * L.h
    c.path([(3.4, top), (8.2, top), (8.2, low - thin), (6.6, low - thin), (6.6, low), (3.4, low)], closed=True, color=None, fill=tint("ink", 0.75))
    c.path([(5.0, 0.65), (6.6, low - thin), (8.2, low - thin), (8.2, low), (6.6, low), (5.0, 0.65 + thin)], closed=True, color="accent", width=0.5, fill="accent")
    c.path([(8.2, top), (9.3, top), (9.3, top + 0.3), (10.1, (top + low - thin) / 2), (9.3, low - thin - 0.3), (9.3, low - thin), (8.2, low - thin)], closed=True, color=None, fill=tint("ink", 0.55))
    c.text((1.7, 3.6), STRUT + "the chemistry")
    c.text((1.7, 3.1), STRUT + "359.4 kJ")
    c.text((4.85, 0.7), STRUT + "heat from the room: 11.9 kJ", pos="left", gap=0, color="accent")
    c.text((11.8, 3.6), STRUT + "the wire: work")
    c.text((11.8, 3.1), STRUT + "371.4 kJ")
    c.text((6.4, 3.4), STRUT + "lead cell")
