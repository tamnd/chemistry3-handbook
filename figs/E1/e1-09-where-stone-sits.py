"""E1, Chapter 9, fig:scl-where. The heater of a washing machine, and three more places."""

from _e1 import page
from _e1_09 import crust, kettle

from chb.figlib import FULL, figure, photo


@figure("e1-09-where-stone-sits", size=(FULL, 2.6), kind="photograph",
        alt="Left a photograph: a bent metal heater from a washing machine with a pale rough coat. Right three drawings: a kettle with a crust "
            "on its floor, a shower head with pale plugs in its holes, and a steam iron with a pale spot in its hole.")
def where(c):
    page(c, FULL, 2.6)
    photo.show(c, photo.read("photos/washing-machine-heater"), 7.2, (0, 6.45), credit=False)
    c.text((0, 0.7), "Photograph: Dmitry G, CC BY-SA 3.0,", pos="right", gap=0)
    c.text((0, 0.25), "with labels CC BY-SA 3.0", pos="right", gap=0)
    kettle(c, 8.75, 4.0, 0.8, layer=0.22)
    c.segment((10.5, 4.15), (11.95, 4.6), color="muted", width=0.7)
    c.text((11.95, 4.75), "kettle", pos="right", gap=0)
    c.path([(8.3, 3.1), (8.9, 3.3), (9.5, 2.75)], color="ink", width=2.4)
    c.path([(9.0, 2.75), (10.0, 2.75), (10.45, 2.3), (8.55, 2.3)], closed=True, color="ink", width=1.2)
    for k in range(7):
        x = 8.75 + 0.25 * k
        if k in (1, 4):
            crust(c, x - 0.1, x + 0.1, 2.13, 0.17, k)
        else:
            c.segment((x, 2.2), (x + 0.03 * (k - 3), 1.75), color="#0284C7", width=0.8)
    c.text((11.95, 2.5), "shower", pos="right", gap=0)
    c.path([(8.3, 0.35), (11.0, 0.35), (10.6, 0.85), (9.0, 1.0), (8.5, 0.7)], closed=True, color="ink", width=1.2)
    c.path([(9.1, 1.0), (9.3, 1.45), (10.5, 1.4), (10.4, 0.9)], color="ink", width=2.2)
    crust(c, 9.1, 9.5, 0.17, 0.16, 2)
    c.text((11.95, 0.7), "iron", pos="right", gap=0)
