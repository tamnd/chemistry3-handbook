"""P5, Chapter 4, fig:shk-never. The lowest state of hydrogen chloride: the molecule, its cloud of lengths, its rung."""

from _p5_04 import (
    BACK,
    FULL,
    GREY,
    SHAKE,
    Frame,
    across,
    atom,
    figure,
    math,
    page,
    rung,
    say,
    says,
    tint,
    valley,
)

H = 2.35
SPREAD = 7.6


@figure("p5-04-never-at-rest", size=(FULL, H), kind="three-views",
        alt="Three views. Left, a chlorine atom and three pale and dark places of the hydrogen atom beside it. Middle, a bell curve of the lengths with its middle at 127 picometres and a width of 15. Right, a valley with its lowest rung above the bottom.")
def draw(c):
    page(c, FULL, H)
    h = valley("HCl")
    k = 0.0145                                # cm of the page for 1 pm
    x0, y = 0.75, 3.1
    for r in (127.5 - 15, 127.5 + 15, 127.5):
        x = x0 + k * r * 1.25
        c.circle((x, y), 0.3, color=GREY if r != 127.5 else "ink", width=0.8, fill=tint(GREY, 0.95 if r != 127.5 else 0.8), dash="dotted" if r != 127.5 else "solid")
    c.text((x0 + k * 127.5 * 1.25, y), "H", size="small")
    c.segment((x0, y), (x0 + k * 1.25 * 127.5 - 0.3, y), color=GREY, width=2.0, layer=BACK)
    atom(c, x0, y, "Cl", 0.45)
    c.arrow((x0 + k * 1.25 * 127.5 - 0.5, y - 0.75), (x0 + k * 1.25 * 127.5 + 0.5, y - 0.75), color=SHAKE, width=1.2, both=True)
    say(c, 1.9, 5.4, "the molecule", pos="center", size="normalsize")
    f = Frame(c, (100, 155), (0, 1.15), (4.5, 1.35, 8.5, 4.5))
    bell = lambda r: math.exp(-((r - 127.5) ** 2) / (2 * SPREAD ** 2))
    pts = [f(100 + 0.5 * j, bell(100 + 0.5 * j)) for j in range(111)]
    c.path([f(100, 0), *pts, f(155, 0)], closed=True, color=SHAKE, width=0, fill=tint(SHAKE, 0.75), layer=BACK)
    c.path(pts, color=SHAKE, width=1.5)
    across(c, f, (100, 120, 140), "length, pm")
    c.segment(f(127.5, 0), f(127.5, 1), color=GREY, width=0.8, dash="dashed")
    s = math.exp(-0.5)
    c.arrow(f(127.5, s), f(127.5 + SPREAD, s), width=1.0, both=True)
    say(c, *(f(127.5 + SPREAD, s) + (0.1, 0)), "7.7 pm", size="small")
    say(c, 6.5, 5.4, "the cloud of its lengths", pos="center", size="normalsize")
    g = Frame(c, (100, 170), (0, 9000), (9.4, 1.35, 13.2, 4.7))
    c.path([p for p in (g(r, h(r)) for r in [105.4 + 0.5 * j for j in range(108)]) if p[1] < 4.75], width=1.4)
    across(c, g, (100, 130, 160), "length, pm")
    e = rung(h.w, h.x, 0)
    a, b = h.walls(e)
    c.segment(g(a, e), g(b, e), color=SHAKE, width=1.8)
    c.arrow(g(127.5, 0), g(127.5, e), color=SHAKE, width=1.0)
    say(c, *(g(b, e) + (0.12, 0)), "half a step", color=SHAKE)
    say(c, 11.4, 5.4, "its place in the valley", pos="center", size="normalsize")
    says(c, 13.3, 0.22, "calculated, the bell for a perfect spring")
