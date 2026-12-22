"""F2, Chapter 6, fig:bat-bath-or-bare. The temperature from the heater through the glass into a stirred liquid of 60 °C, for the same 100 W: on a plate and in a bath.

The glass is 2.0 mm thick with 1.2 W/(m K). A plate touches 50 cm2 of it, a bath 150 cm2. The layer of liquid at the wall passes 1000 W/(m2 K) when it is stirred;
this last number is chosen for the drawing. The moving twin is interactive/bath-or-bare."""

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure

LIQUID, GLASS, FILM = 60.0, 1.2 / 0.0020, 1000.0


def faces(power, area, film=FILM):
    """The temperature of the inner and of the outer face of the glass."""
    inside = LIQUID + power / (film * area)
    return inside, inside + power / (GLASS * area)


PLATE, BATH = faces(100, 0.0050), faces(100, 0.0150)
assert [round(v) for v in PLATE + BATH] == [80, 113, 67, 78]


@figure("f2-06-bath-or-bare", size=(FULL, 2.7), panels=2, kind="graph",
        alt="Two graphs of temperature against the way through the glass into the liquid, for the same 100 watts. On the plate the outer face of the glass is at 113 °C and the inner one at 80 °C, and the liquid is at 60 °C. "
            "In the bath the outer face is at 78 °C and the inner one at 67 °C, and the liquid is at 60 °C as before.")
def profiles(a, b):
    for c, (inner, outer), cap, colour in ((a, PLATE, "on a plate", HOT), (b, BATH, "in a bath", COLD)):
        c.view(-1.6, 9.4, -0.4, 7.2)
        c.caption = cap

        def y(t):
            return (t - 40) / 80 * 6.4
        c.path([(2.5, 0), (4.4, 0), (4.4, 6.6), (2.5, 6.6)], closed=True, color=None, fill="#E1E5E8")
        c.path([(4.4, 0), (9.0, 0), (9.0, 6.6), (4.4, 6.6)], closed=True, color=None, fill=tint(COLD, 0.85))
        for t in (40, 60, 80, 100, 120):
            c.segment((0, y(t)), (-0.15, y(t)), width=0.8)
            c.text((-0.3, y(t)), f"{t}", pos="left", gap=0, size="small")
        c.segment((0, 0), (0, 6.6), width=1.0)
        c.segment((0, 0), (9.0, 0), width=1.0)
        c.path([(2.5, y(outer)), (4.4, y(inner))], color=colour, width=2.2)
        c.path([(4.4 + 1.3 * k / 20, y(LIQUID + (inner - LIQUID) * (1 - k / 20) ** 2)) for k in range(21)] + [(9.0, y(LIQUID))], color=colour, width=2.2)
        for x, t, pos in ((2.5, outer, "left"), (4.4, inner, "right")):
            c.circle((x, y(t)), 0.14, fill=colour, color=None)
            c.text((x + (0.25 if pos == "right" else -0.25), y(t) + 0.3), f"{t:.0f} °C", pos=pos, gap=0, size="small", color=colour)
        c.text((3.45, 0.4), "glass", gap=0, size="small")
        c.text((6.9, 0.4), "liquid", gap=0, size="small")
        c.text((7.6, y(60) + 0.4), "60 °C", gap=0, size="small", color=colour)
    a.text((-1.5, 6.95), "°C", pos="right", gap=0, size="small")
