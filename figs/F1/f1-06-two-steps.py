"""F1, Chapter 6, fig:var-two-steps. From one state to another in two steps on the surface of the gas."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, Surface, line, p

from chb.figlib import BACK, WIDE, figure

A, B, C, D = (300, 20), (350, 20), (350, 25), (300, 25)      # the start, the two corners, the end; larger steps than in the text


@figure("f1-06-two-steps", size=(WIDE, 3.0), kind="graph",
        alt="A piece of the sheet of the pressure. From the start A a line climbs with the volume held to the corner B. From B a line "
            "falls with the temperature held to the end C. A second way, dashed, goes first down and then up, and reaches the same end. "
            "Below, on the floor, the two ways are the edges of a rectangle.")
def two_steps(c):
    s = Surface(c, p, (290, 360), (19, 26), (0.85, 1.5), size=(4.6, 4.6, 3.3))
    s.floor((300, 350), (20, 25), "$T$ (K)", "$V$ (L)", xat=290, yat=26)
    ways = ((A, B, HOLD_V, "solid"), (B, C, HOLD_T, "solid"), (A, D, HOLD_T, "dashed"), (D, C, HOLD_V, "dashed"))
    for a, b, color, dash in ways:
        s.curve((a, b), 0.85, color=color, width=0.9, dash=dash, layer=BACK)
    s.mesh(nx=7, ny=7, k=(0.93, 0.72))
    for a, b, color, dash in ways:
        s.curve(line(a, b), color=color, width=2.2 if dash == "solid" else 1.2, dash=dash)
    for q in (A, C):
        c.segment(s.at(*q, 0.85), s.at(*q), color=HOLD_P, width=0.8, dash="dotted")
        c.point(s.at(*q), r=2.4)
    c.text(s.at(*A), "A", pos="right", halo=True)
    c.text(s.at(*B), "B", pos="above", halo=True)
    c.text(s.at(*C), "C", pos="below left", halo=True)
    c.text(s.at(325, 20), r"$+\left(\frac{\partial p}{\partial T}\right)_{\!V}\Delta T$", pos="above right", color=HOLD_V, halo=True, gap=3)
    c.text(s.at(350, 22.5), r"$+\left(\frac{\partial p}{\partial V}\right)_{\!T}\Delta V$", pos="above left", color=HOLD_T, halo=True, gap=3)


assert p(*B) > p(*A) > p(*C) > p(*D)
