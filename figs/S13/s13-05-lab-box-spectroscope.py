"""S13, Chapter 5, fig:fla-lab-box-spectroscope. The box for the home lab: from above without its lid, and its slit wall seen from
inside. The box is 30 cm long and 17 cm wide, drawn to scale; the slit is drawn too wide."""

import math

from _s13 import page

from chb.figlib import FULL, figure

COLOURS = "real"
K = 0.225                   # centimetres of the page for one centimetre of the box
L, W = 30.0, 17.0


def place(nm):
    """Where a wavelength stands on the scale, in cm from the slit, for a film with 500 slits in a millimetre."""
    s = nm / 2000.0
    return L * s / math.sqrt(1 - s * s)


@figure("s13-05-lab-box-spectroscope", size=(FULL, 2.75), kind="apparatus",
        alt="Left, the box from above without its lid, 30 centimetres long and 17 wide. A lamp stands far outside, two metres away. Its light enters through a slit in the short wall and reaches a film in the wall opposite. "
            "Behind the film is a camera. It sees blue at 7 centimetres and red at 10 centimetres beside the slit, on a scale of paper. Right, the wall with the slit, from inside: the slit is an upright gap at the left, and the scale of paper runs above it to the right.")
def box(c):
    page(c, FULL, 2.75)
    x0, y0 = 1.75, 1.7
    X = lambda v: x0 + K * v
    Y = lambda v: y0 + K * v
    c.path([(X(0), Y(0)), (X(L), Y(0)), (X(L), Y(W)), (X(0), Y(W))], closed=True, color="ink", width=1.8, fill="light")
    film = (X(L), Y(3.0))
    c.segment((X(0), Y(3) - 0.07), (X(0), Y(3) + 0.07), color="white", width=3.2)
    c.segment((X(L), Y(3) - 0.13), (X(L), Y(3) + 0.13), color="#7C3AED", width=3.2)
    c.segment((X(0) + 0.07, Y(3)), (X(0) + 0.07, Y(16)), color="white", width=3.4)
    c.arrow((0.55, Y(3)), (X(L) - 0.08, Y(3)), color="ink", width=1.1)
    for nm, ink in ((460, "#2563EB"), (650, "#DC2626")):
        p = (X(0) + 0.07, Y(3 + place(nm)))
        c.path([p, film], color=ink, width=0.9, dash="dashed")
        c.point(p, color=ink, r=2.6)
        c.text((p[0] + 0.62, p[1] + 0.2), "blue" if nm < 500 else "red", gap=0, size="small")
    c.circle((0.42, Y(3)), 0.2, color="ink", fill="#FDE68A", width=0.9)
    c.text((0.75, Y(3) - 0.5), "lamp, 2 m", gap=0, size="small")
    c.text((0.75, Y(3) - 0.86), "away", gap=0, size="small")
    c.path([(X(L) + 0.14, Y(3) - 0.32), (X(L) + 0.4, Y(3) - 0.32), (X(L) + 0.4, Y(3) + 0.32), (X(L) + 0.14, Y(3) + 0.32)], closed=True, color="ink", width=0.9, fill="muted")
    c.text((X(L) - 0.1, Y(3) - 0.5), "film", pos="left", gap=0, size="small")
    c.text((X(L) + 0.72, Y(3) - 0.62), "camera", gap=0, size="small")
    c.arrow((X(9), Y(0) - 0.35), (X(0), Y(0) - 0.35), color="muted", width=0.7)
    c.arrow((X(21), Y(0) - 0.35), (X(L), Y(0) - 0.35), color="muted", width=0.7)
    c.text((X(15), Y(0) - 0.35), "30 cm", gap=0, size="small")
    c.text((X(15), 0.35), "from above", gap=0)
    # the wall with the slit, from inside
    u0, v0, q = 9.75, 2.15, 0.195
    U = lambda v: u0 + q * v
    V = lambda v: v0 + q * v
    c.path([(U(0), V(0)), (U(W), V(0)), (U(W), V(11.8)), (U(0), V(11.8))], closed=True, color="ink", width=1.4, fill="light")
    c.path([(U(2.5), V(3)), (U(3.5), V(3)), (U(3.5), V(5)), (U(2.5), V(5))], closed=True, color="muted", width=0.6, fill="muted")
    c.segment((U(3), V(3)), (U(3), V(5)), color="white", width=1.4)
    c.path([(U(3), V(6)), (U(16), V(6)), (U(16), V(7)), (U(3), V(7))], closed=True, color="ink", width=0.7, fill="white")
    for k in range(14):
        c.segment((U(3 + k), V(6)), (U(3 + k), V(6.5 if k % 5 else 7)), color="ink", width=0.5)
    for k in (0, 5, 10):
        c.text((U(3 + k), V(8.2)), str(k), gap=0, size="footnotesize")
    c.text((U(9.5), V(9.8)), "scale of paper, cm", gap=0, size="small")
    c.text((U(4.4), V(4)), "slit", pos="right", gap=0, size="small")
    c.text((U(8.5), 1.55), "17 cm", gap=0, size="small")
    c.text((U(8.5), 0.35), "the slit wall, from inside", gap=0)
