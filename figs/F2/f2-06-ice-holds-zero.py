"""F2, Chapter 6, fig:bat-ice-holds-zero. The bowl of ex:bat-how-long: 500 g of ice with 1000 g of water, and 1500 g of cold water. 20 W come in, until a bath is as warm as the room."""

from _f2_06 import COLD, CP, HOT, MELT, frame

from chb.figlib import FULL, figure

POWER, ROOM = 20.0, 20.0
END = 500 * MELT / POWER / 3600                    # hours until the last ice is gone
RATE = POWER * 3600 / (1500 * CP)                  # kelvins in an hour, for 1500 g of water
assert round(END, 1) == 2.3 and round(END * RATE) == 27


@figure("f2-06-ice-holds-zero", size=(FULL * 0.9, 2.6), kind="graph",
        alt="Temperature against time for two baths. The line for ice with water stays at 0 °C for 2.3 hours, until the last ice is gone, and only then goes up. "
            "The line for cold water without ice goes up from the first minute and reaches the 20 °C of the room after 1.7 hours.")
def zero(c):
    q = frame(c, (0, 5), (0, 25), (0, 1, 2, 3, 4, 5), (0, 10, 20), "hours", "°C", size=(14.4, 6.8), at=(1.2, 1.4))
    full = ROOM / RATE
    c.segment(q(0, ROOM), q(5, ROOM), width=0.8, dash="dashed", color="muted")
    c.text(q(0.55, ROOM + 2.0), "the room", gap=0, size="small", color="muted")
    c.path([q(0, 0), q(full, ROOM), q(5, ROOM)], color=HOT, width=2.0)
    c.path([q(0, 0), q(END, 0), q(END + full, ROOM), q(5, ROOM)], color=COLD, width=2.4)
    c.text(q(1.0, 14.5), "cold water", gap=0, size="small", color=HOT, pos="left")
    c.text(q(3.55, 10.5), "ice with water", gap=0, size="small", color=COLD, pos="right")
    c.path([q(END, 6.6), q(END, 0.9)], arrow="->", width=1.0)
    c.text(q(END, 8.0), "last ice gone", gap=0, size="small")
