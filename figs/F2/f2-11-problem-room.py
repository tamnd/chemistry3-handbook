"""F2, Chapter 11, fig:air-problem-cellar. A cellar from the side with a vessel of liquid nitrogen, for exr:air-cellar: 5 m long and 2.4 m high, drawn to scale."""

from _f2_11 import GLASS, HOT, NITROGEN, STEEL, tint

from chb.figlib import WIDE, figure

M = 1.72        # units of the view for one metre
X, Y = 1.35, 0.85
ROOM = (5.0, 3.0, 2.4)
assert abs(ROOM[0] * ROOM[1] * ROOM[2] - 36.0) < 1e-9


@figure("f2-11-problem-room", size=(WIDE, 2.35), kind="drawing",
        alt="A cellar from the side, 5 metres long and 2.4 metres high, under the ground. A closed door is in the right wall. A vessel with 25 litres of liquid nitrogen stands on the floor at the left. A meter for oxygen hangs on the wall near the ceiling. A shelf with boxes stands in the middle. There is no window.")
def cellar(c):
    c.view(0, 10.74, 0, 5.94)

    def p(u, v):
        return X + M * u, Y + M * v
    c.polygon([p(-0.3, -0.25), p(5.9, -0.25), p(5.9, 0.0), p(5.0, 0.0), p(5.0, 2.4), p(5.12, 2.4), p(5.12, 2.6), p(-0.3, 2.6)], fill="#D9CDBB", color=None)
    c.polygon([p(0, 0), p(5, 0), p(5, 2.4), p(0, 2.4)], fill="white", color="ink", width=1.6)
    # the door in the right wall
    c.polygon([p(4.95, 0.0), p(5.07, 0.0), p(5.07, 2.0), p(4.95, 2.0)], fill=tint("#8A5A2B", 0.2), color="ink", width=0.9)
    c.text(p(4.85, 1.05), "door", pos="left", gap=0)
    # the vessel
    x, y = p(0.75, 0)
    w, h = 0.42, 1.2
    c.path([(x - w, y + 0.1), (x + w, y + 0.1), (x + w, y + h - 0.25), (x + 0.16, y + h), (x + 0.16, y + h + 0.2), (x - 0.16, y + h + 0.2), (x - 0.16, y + h), (x - w, y + h - 0.25)], closed=True, fill=tint(STEEL, 0.55), color="ink", width=1.0)
    for u in (-0.3, 0.3):
        c.circle((x + u, y + 0.07), 0.07, fill="ink", color=None)
    c.text((x + 0.62, y + 0.72), "25 L of liquid nitrogen", pos="right", gap=0, color=NITROGEN)
    # the shelf
    a, b = p(3.1, 0), p(4.2, 1.55)
    for u in (a[0], b[0]):
        c.segment((u, a[1]), (u, b[1]), color=STEEL, width=1.6)
    for v in (0.95, 1.5):
        c.segment((a[0], Y + M * v), (b[0], Y + M * v), color=STEEL, width=1.6)
        for k in (0.15, 0.95):
            c.polygon([(a[0] + k, Y + M * v + 0.02), (a[0] + k + 0.6, Y + M * v + 0.02), (a[0] + k + 0.6, Y + M * v + 0.42), (a[0] + k, Y + M * v + 0.42)], fill=tint("#8A5A2B", 0.6), color="ink", width=0.6)
    # the meter
    q = p(0.55, 2.12)
    c.rounded_rect(q[0] - 0.3, q[1] - 0.24, q[0] + 0.3, q[1] + 0.24, 0.06, fill=tint(GLASS, 0.6), color="ink", width=0.9)
    c.circle((q[0] + 0.16, q[1] + 0.09), 0.05, fill=HOT, color=None)
    c.text((q[0] + 0.45, q[1]), "meter for oxygen", pos="right", gap=0)
    # the sizes
    c.segment((X, 0.2), (X + 5 * M, 0.2), color="mutedtext", width=0.8, arrow="<->")
    c.polygon([(X + 2.5 * M - 0.5, 0.02), (X + 2.5 * M + 0.5, 0.02), (X + 2.5 * M + 0.5, 0.38), (X + 2.5 * M - 0.5, 0.38)], fill="white", color=None)
    c.text((X + 2.5 * M, 0.2), r"\strut 5\,m", gap=0, color="mutedtext")
    c.segment((0.55, Y), (0.55, Y + 2.4 * M), color="mutedtext", width=0.8, arrow="<->")
    c.polygon([(0.0, Y + 1.2 * M - 0.22), (0.8, Y + 1.2 * M - 0.22), (0.8, Y + 1.2 * M + 0.22), (0.0, Y + 1.2 * M + 0.22)], fill="white", color=None)
    c.text((0.0, Y + 1.2 * M), r"\strut 2.4\,m", pos="right", gap=0, color="mutedtext")
