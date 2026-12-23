"""O1, Chapter 12, fig:rad-problem-ozone. Problem: the wheel of a chlorine atom and ozone, with one gap."""

from _o1_12 import CL, IN, arc, page, tint, words

from chb.figlib import FULL, figure

H = 2.5
P, R = (7.6, 2.95), 1.5


@figure("o1-12-problem-chain-of-an-old-refrigerant", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left, a molecule CF2Cl2 and ultraviolet light give a chlorine atom, which goes to the top of a wheel. On the right side of the wheel "
            "ozone goes in and oxygen comes out. At the bottom is a radical with a question mark. On the left side a single oxygen atom goes in "
            "and oxygen comes out.")
def ozone_wheel(c):
    page(c, FULL, H)
    arc(c, P, R, 66, -62, "accent", 2.0)
    arc(c, P, R, -114, -242, "accent", 2.0)
    c.rounded_rect(P[0] - 0.62, P[1] + R - 0.36, P[0] + 0.62, P[1] + R + 0.36, 0.12, fill=tint(CL, 0.78), color=CL, width=0.9)
    c.label((P[0], P[1] + R), r"\mathrm{Cl}\,{\bullet}", pos="center")
    c.rounded_rect(P[0] - 0.72, P[1] - R - 0.36, P[0] + 0.72, P[1] - R + 0.36, 0.12, fill=tint(IN, 0.82), color=IN, width=0.9)
    c.label((P[0], P[1] - R), r"\mathrm{?}\,{\bullet}", pos="center")
    words(c, P[0], P[1], "one turn")
    for s, into in ((1, "O_3"), (-1, "O")):
        x = P[0] + s * R
        for k, what in ((1, into if s == 1 else "O_2"), (-1, "O_2" if s == 1 else into)):
            y = P[1] + 0.75 * k
            a, b = (x + s * 1.0, y), (x + s * 0.12, P[1] + 0.42 * k)
            c.path([a, b] if k * s == 1 else [b, a], color="muted", width=0.9, arrow="->")
            c.label((x + s * 1.05, y), r"\mathrm{%s}" % what, pos="right" if s == 1 else "left")
    # the start
    y = P[1] + R
    c.label((1.0, y), r"\mathrm{CF_2Cl_2}", pos="right", gap=0)
    c.path([(2.75, y), (P[0] - 0.8, y)], color="ink", width=0.9, arrow="->")
    words(c, 4.7, y + 0.33, "ultraviolet light", "#7C3AED")
    c.label((3.6, y - 0.62), r"\mathrm{CF_2Cl}\,{\bullet}", pos="center", color="mutedtext")
    c.path([(3.0, y - 0.08), (3.3, y - 0.36)], color="muted", width=0.8, arrow="->")
    words(c, 0.4, 0.5, "in the stratosphere", "mutedtext", pos="right")
