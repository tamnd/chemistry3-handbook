from _p8_03 import EDGE, GRAIN, GREY, MAIN, MARK, METAL, PULL, STRUT, WATER, ball, body, cap, cos, dot, floor, page, sin

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-three-views-rim", size=(FULL, 2.3), kind="three-views",
        alt="Three pictures side by side. Left, a drop on a floor with a small frame round its rim. Middle, the frame enlarged: rows of "
            "round water molecules end in a wedge on a row of grey atoms of the solid, with air above. Right, three arrows from one "
            "point: gamma s g to the left, gamma s l to the right, gamma up and to the right at the angle theta c.")
def three_views(c):
    page(c, FULL, 2.3)
    for x, words in ((2.0, "what you see"), (6.7, "what you think of"), (11.3, "what you write")):
        c.text((x, 0.35), STRUT + words)
    y, th = 2.5, 60
    floor(c, 0.25, 3.8, y)
    body(c, cap(2.15, y, 2.5, th), width=1.4)
    c.rounded_rect(0.68, y - 0.22, 1.12, y + 0.22, 0.02, color="ink", width=0.7, layer=MARK)
    c.segment((1.12, y + 0.22), (4.75, 5.2), color="muted", width=0.4)
    c.segment((1.12, y - 0.22), (4.75, 1.2), color="muted", width=0.4)
    c.rounded_rect(4.75, 1.2, 8.65, 5.2, 0.05, color="ink", width=0.7)
    s = 0.5
    for j in range(2):
        for i in range(8):
            if 4.95 + s * i + 0.25 * j < 8.2:
                ball(c, 5.03 + s * i + 0.22 * j, 1.47 + 0.44 * j, 0.215, GRAIN, 0.45, edge=METAL, layer=MAIN)
    for j in range(6):
        for i in range(8):
            x, z = 6.05 + s * i + 0.25 * j, 2.36 + s * 0.866 * j
            if x < 8.42 and z < 5.0:
                ball(c, x, z, 0.215, WATER, 0.3 if i == 0 else 0.78, edge=EDGE, layer=MAIN)
    c.text((5.55, 4.2), STRUT + "air", color=GREY)
    p, q = (11.0, 2.2), 1.9
    c.segment((9.2, p[1]), (13.2, p[1]), color=GREY, width=0.6)
    c.arrow(p, (p[0] - 1.65, p[1]), color=METAL, width=2.0, layer=MARK)
    c.arrow(p, (p[0] + 0.85, p[1]), color=PULL, width=2.0, layer=MARK)
    c.arrow(p, (p[0] + q * cos(th), p[1] + q * sin(th)), color=EDGE, width=2.0, layer=MARK)
    c.arc(p, 0.45, 0, th, color="ink", width=0.9, layer=MARK)
    c.text((p[0] + 0.62, p[1] + 0.36), r"$\theta_\mathrm{c}$", pos="right", gap=0)
    dot(c, p, r=0.09)
    c.text((p[0] - 1.2, p[1] - 0.08), r"$\gamma_\mathrm{sg}$", pos="below", color=METAL)
    c.text((p[0] + 0.7, p[1] - 0.08), r"$\gamma_\mathrm{sl}$", pos="below", color=PULL)
    c.text((p[0] + q * cos(th) + 0.05, p[1] + q * sin(th)), r"$\gamma$", pos="right", color=EDGE)
    c.label((11.0, 4.6), r"\gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}")
    assert abs(1.65 - 0.85 - q * cos(th)) < 0.2
