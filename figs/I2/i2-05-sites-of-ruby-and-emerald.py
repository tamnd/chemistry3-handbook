"""I2, Chapter 5, fig:hue-sites. The place of chromium in ruby and in emerald, from COD 1000017 and 1539823."""

import math

from _i2_04 import centre, seen, word
from _i2_05 import page, tint
from chb.figlib import FULL, figure

COLOURS = "real"
RUBY = ((-92.2, -137.4, 83.8), (165.1, -11.1, 83.8), (-72.9, 148.6, 83.8), (-145.8, 0, -132.8), (72.9, -126.3, -132.8), (72.9, 126.3, -132.8))
RUBY_AL = ((0, 0, -265.5), (-238, -137.4, -49), (238, -137.4, -49), (0, 274.9, -49))
EMERALD = ((69.1, 151.4, 96.6), (-165.7, -15.8, 96.6), (96.5, -135.5, 96.6), (-96.5, -135.5, -96.6), (-69.1, 151.4, -96.6), (165.7, -15.8, -96.6))
EMERALD_BE = ((0, 266.9, 0), (-231.2, -133.5, 0), (231.2, -133.5, 0))


HUE = {"O": "#C2410C", "Al": "#64748B", "Be": "#4D7C0F"}


def site(c, o, atoms, turn, tilt, scale=0.0098, r=0.28, rm=0.34):
    """Chromium and what stands round it, from the back to the front. Only the oxygen atoms have a stick; a broken line goes to the other metals."""
    rows = sorted(((seen(p, turn, tilt), name) for name, p in atoms), key=lambda q: q[0][2])
    drawn = False
    for (x, y, z), name in rows:
        if z >= 0 and not drawn:
            centre(c, o, "Cr", rm)
            drawn = True
        at = (o[0] + scale * x * (1 + z / 2400), o[1] + scale * y * (1 + z / 2400))
        far, size = math.dist(o, at), r * (1 + z / 1000)
        a, b = rm if z < 0 else 0.6 * rm, far - size
        if b > a:
            ends = [tuple(o[i] + (at[i] - o[i]) * d / far for i in (0, 1)) for d in (a, b)]
            c.segment(*ends, color="ink" if name == "O" else "muted", width=2.4 if name == "O" else 1.2, dash="solid" if name == "O" else "dashed")
        c.circle(at, size, fill=tint(HUE[name], 0.62 if z > -20 else 0.82), color=HUE[name], width=1.1)
        c.label(at, word(name), pos="center", size="footnotesize", tick=True, gap=0)


@figure("i2-05-sites-of-ruby-and-emerald", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="Two models from crystal structures, seen from the side and a little from above. Left, ruby: chromium with six oxygen atoms, three nearer above and three further away below, and the nearest "
            "aluminium straight below them. Right, emerald: chromium with six oxygen atoms at one distance, and three beryllium atoms in the plane round it.")
def sites_of_ruby_and_emerald(c):
    page(c, FULL, 2.9)
    site(c, (3.4, 4.3), [("O", p) for p in RUBY] + [("Al", RUBY_AL[0])], 55, 12)
    site(c, (10.0, 4.3), [("O", p) for p in EMERALD] + [("Be", p) for p in EMERALD_BE], 20, 20)
    c.text((3.4, 0.9), r"\strut ruby: O at 185.5 and 197.2 pm", gap=0)
    c.text((3.4, 0.4), r"\strut nearest Al at 265.5 pm", gap=0, color="muted")
    c.text((10.0, 0.9), r"\strut emerald: O at 192.4 pm", gap=0)
    c.text((10.0, 0.4), r"\strut three Be at 266.9 pm", gap=0, color="muted")
    assert abs(math.hypot(*RUBY[0]) - 185.5) < 0.2 and abs(math.hypot(*RUBY[3]) - 197.2) < 0.2
    assert all(abs(math.hypot(*p) - 192.4) < 0.4 for p in EMERALD)
