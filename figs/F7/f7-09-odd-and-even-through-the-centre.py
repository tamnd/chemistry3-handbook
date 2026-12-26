"""F7, Chapter 9, fig:see-odd-even. Two points opposite each other through the centre, on x, on x squared and on xy."""

from _f7 import INVERSION, page
from _f7_09 import sign, tiles

from chb.figlib import FULL, figure

THREE = (("x", lambda x, y: x, "x \\to -x", "sign", "u"), ("x^2", lambda x, y: x * x, "x^2 \\to x^2", "stays", "g"), ("xy", lambda x, y: x * y, "xy \\to xy", "stays", "g"))


@figure("f7-09-odd-and-even-through-the-centre", size=(FULL, 2.6), kind="drawing",
        alt="Three squares with patterns and two points opposite each other through the centre. For x one point lies on plus and the other one on minus: the letter u. For x squared both lie on plus: g. For x y both lie on plus: g.")
def through(c):
    page(c, FULL, 2.6)
    for k, (name, f, words, how, letter) in enumerate(THREE):
        x, y, p = 2.3 + 4.43 * k, 3.85, (0.62, 0.5)
        tiles(c, (x, y), f, 1.4, 14)
        q = [(x + s * 1.4 * p[0], y + s * 1.4 * p[1]) for s in (1, -1)]
        c.segment(q[1], q[0], color=INVERSION, width=1.6, dash="dotted")
        c.circle((x, y), 0.09, color=INVERSION, fill="white", width=1.6)
        for s, at in zip((1, -1), q, strict=True):
            c.circle(at, 0.24, color="ink", fill="white", width=1.0)
            sign(c, at, f(s * p[0], s * p[1]) > 0, 0.12)
        assert (f(*p) * f(-p[0], -p[1]) < 0) == (letter == "u")
        c.label((x, 5.75), name, pos="center")
        c.label((x, 1.85), words, pos="center")
        c.text((x, 1.15), "changes its sign" if how == "sign" else "stays as it was", size="small")
        c.text((x, 0.5), letter, color=INVERSION)
