"""P3, Chapter 4, fig:one-check-sum-for-both. Four events with two empty places."""

from _p3_04 import BIG, ENTROPY, GREY, SLOW, STOCK, freezing, page, say, signed, tint

from chb.figlib import BACK, FULL, figure

H = 2.15
ICE, BOX = freezing(-10)
ROWS = (("hot soup gets cold in a room", -97, None, 10, 0), ("ice melts in a room of 0 °C", 22.0, -22.0, None, 1), ("ice melts in a freezer of −10 °C", -ICE, -BOX, -ICE - BOX, 1),
        ("a gas streams into an empty flask", SLOW / 298.15, 0, SLOW / 298.15, 1))
assert ROWS[2][3] < 0 < ROWS[3][3] and round(6010 / 273.15, 1) == 22.0


@figure("p3-04-check-sum-for-both", size=(FULL, H), kind="drawing",
        alt="A table with the entropy of the system, of the room and the sum. Soup gets cold: minus 97, empty, plus 10. Ice melts in a room of 0 degrees: 22.0, minus 22.0, empty. Ice melts in a freezer of minus "
            "10 degrees: 20.6, minus 21.4, minus 0.8. A gas streams into an empty flask: 5.8, 0, 5.8.")
def table(c):
    page(c, FULL, H)
    cols, top, step = (8.6, 10.9, 13.1), 4.05, 1.0
    c.polygon([(11.4, 0.15), (BIG, 0.15), (BIG, 5.35), (11.4, 5.35)], fill=tint(ENTROPY, 0.9), color=None, layer=BACK)
    say(c, 0.2, 4.9, "event", "mutedtext", "right", gap=0)
    for x, t in zip(cols, ("system", "room", "sum"), strict=True):
        say(c, x, 4.9, t, ENTROPY if t == "sum" else "mutedtext", "left", gap=0)
    c.segment((0, 4.55), (BIG, 4.55), color=STOCK, width=0.9)
    for k, (name, *v, d) in enumerate(ROWS):
        y = top - k * step
        say(c, 0.2, y, name, pos="right", gap=0)
        for x, u in zip(cols, v, strict=True):
            if u is None:
                c.rounded_rect(x - 1.25, y - 0.3, x + 0.1, y + 0.3, 0.06, color=STOCK, fill="white", width=1.0)
            else:
                say(c, x, y, f"${signed(u, d)}$" if u else "$0$", pos="left", gap=0)
        if k < 3:
            c.segment((0, y - step / 2), (BIG, y - step / 2), color=GREY, width=0.35)
