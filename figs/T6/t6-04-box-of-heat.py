"""T6, Chapter 4, section 1. The heat balance around a vessel with a flow."""

# names
import math

from _t6 import A, BACK, GREY, LINE, MADE, MARK, REMOVED, box_line, dot, page, tint, words
from _t6_04 import cool

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-04-box-of-heat", size=(FULL, H), kind="drawing",
        alt="A dotted line around a vessel. A grey stream comes in with the temperature T zero and leaves with the temperature T. Inside, a red plain arrow is the heat that the reaction makes. A wavy arrow goes through the wall: heat that somebody brings, or takes away when Q is negative.")
def way(c):
    page(c, FULL, H)
    box_line(c, 3.7, 1.7, 9.7, 5.7)
    c.rounded_rect(4.3, 2.3, 9.1, 5.0, 0.25, color=GREY, width=1.8, fill=tint(GREY, 0.93), layer=BACK)
    c.arrow((1.0, 3.6), (4.2, 3.6), color=LINE, width=3.0)
    c.arrow((9.2, 3.6), (12.4, 3.6), color=LINE, width=3.0)
    words(c, 1.95, 4.35, ["comes in", "with $T_0$"])
    words(c, 11.3, 4.35, ["leaves", "with $T$"])
    c.circle((5.5, 3.65), 0.16, fill=MADE, color=MADE, width=0.5, layer=MARK)
    for a in range(0, 360, 60):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.arrow((5.5 + 0.26 * u, 3.65 + 0.26 * v), (5.5 + 0.75 * u, 3.65 + 0.75 * v), color=MADE, width=1.6)
    words(c, 7.65, 3.65, ["heat made:", r"$\dot n_\mathrm{A} X (-\Delta H)$"], colour=MADE, line=0.55)
    cool(c, (6.7, 0.75), (6.7, 2.2), width=2.0)
    words(c, 7.15, 0.95, r"through the wall: $\dot Q$", pos="right", colour=REMOVED)
    words(c, 7.15, 0.45, "(into the vessel is positive)", pos="right", colour="mutedtext")
    words(c, 6.7, 6.2, "warm up the stream: $\\dot n_\\mathrm{A} C_\\mathrm{A} (T - T_0)$")
