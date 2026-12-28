from _p8_04 import EDGE, FULL, GREY, LAYER, MARK, METAL, REPEL, WATER, figure, page, quad, seen, words

from chb.figlib import physics as ph

COLOURS = "real"
A, S = 0.19, 0.72                                            # the marked area in nm², and cm for each nanometre
HIGH = 2.5                                                   # nm: 48 molecules in six rows of eight


@figure("p8-04-push-the-barrier", size=(FULL, 2.7), kind="graph",
        alt="Left, the film pressure of palmitic acid against the area for each molecule. The points of 16 degrees lie on zero down to "
            "0.21 square nanometres, climb steeply to 50 at 0.15, and bend over near 60. The points of 45 degrees begin at 0.33 and climb "
            "slowly. A mark stands at 0.19 and 16. Right, 48 molecules from above in six rows, close together, with a wall beside them.")
def push(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 0.4), (0, 70), box=(1.15, 1.2, 7.1, 6.1))
    f.axes(r"\text{area for each molecule, nm}^2", r"\text{film pressure, mN/m}", xticks=[0, 0.1, 0.2, 0.3, 0.4], yticks=[0, 20, 40, 60])
    for t, colour in ((16, EDGE), (45, REPEL)):
        pts = [(a, p) for q, a, p in LAYER if q == t]
        c.path([f(*p) for p in pts], color=colour, width=1.1)
        for p in pts:
            c.point(f(*p), color=colour, hollow=t == 45, r=2.4)
    x, y = f(0.165, 50)
    words(c, x + 0.15, y, "16 °C", pos="right", colour=EDGE)
    x, y = f(0.25, 12)
    words(c, x + 0.1, y, "45 °C", pos="right", colour=REPEL)
    p = next(p for t, a, p in LAYER if t == 16 and a == A)
    c.circle(f(A, p), 0.17, color="ink", width=1.4, layer=MARK)
    x0, y0, long = 8.3, 2.3, 48 * A / HIGH * S
    quad(c, x0 - 0.08, y0, x0 + 48 * 0.4 / HIGH * S * 0.88, y0 + HIGH * S, WATER, 0.82)
    for j in range(6):
        for i in range(8):
            seen(c, (x0 + (i + 0.25 + 0.5 * (j % 2)) * long / 8, y0 + (j + 0.5) * HIGH * S / 6), 0.2 * S)
    quad(c, x0 + long + 0.02, y0 - 0.15, x0 + long + 0.2, y0 + HIGH * S + 0.15, METAL, 0.3, MARK, METAL, 0.9)
    c.arrow((x0 + long + 1.2, y0 + 0.9), (x0 + long + 0.35, y0 + 0.9), color=GREY, width=1.6)
    words(c, x0 + long + 1.25, y0 + 0.9, "wall", pos="right")
    words(c, x0, y0 + HIGH * S + 0.95, "from above, at the ring:", pos="right")
    words(c, x0, y0 + HIGH * S + 0.5, "16 °C, 0.19 nm², 16 mN/m", pos="right")
    words(c, x0, y0 - 0.5, f"{HIGH:.1f} nm high, {48 * A / HIGH:.1f} nm long", pos="right", colour=GREY)
    assert abs(p - 16.3) < 0.1
