"""P5, Chapter 4, fig:shk-why-too-deep. The curve of Morse and a valley with the same bottom that flattens sooner."""

from _p5_04 import (
    BACK,
    FULL,
    GREY,
    KJ,
    SHAKE,
    Frame,
    across,
    figure,
    math,
    page,
    places,
    rung,
    say,
    says,
    tint,
    upright,
    valley,
)

H = 2.75
REAL = 427.8 / KJ          # from the lowest rung


@figure("p5-04-why-too-deep", size=(FULL, H), kind="graph",
        alt="Two valleys with the same bottom. In a shaded band at the bottom, up to the fourth step, the two curves lie on each other. Higher up the solid one flattens sooner and ends at 37,200 per centimetre. The dashed one, the curve of Morse, ends at 43,000.")
def draw(c):
    page(c, FULL, H)
    h = valley("HCl")
    rest = rung(h.w, h.x, 0)
    depth = REAL + rest
    a = h.a * math.sqrt(h.depth / depth)
    bend = a * (a - h.a) / 2

    def real(r):
        s = r - h.rest
        return depth * (1 - math.exp(-(a * s + bend * s * s))) ** 2 if s > 0 else h(r)

    f = Frame(c, (80, 380), (0, 47000), (1.7, 1.2, 12.9, 6.0))
    across(c, f, (100, 150, 200, 250, 300, 350), "length of the bond, pm")
    upright(c, f, (0, 10000, 20000, 30000, 40000), "energy, cm⁻¹", form="{:,}")
    top = rest + places("HCl")[3]
    c.polygon([f(80, 0), f(380, 0), f(380, top), f(80, top)], color="light", width=0, fill=tint(GREY, 0.85), layer=BACK)
    say(c, *f(262, top / 2), "four measured steps", color=GREY)
    left = h.rest - math.log(1 + math.sqrt(46500 / h.depth)) / h.a
    f.curve(h, left, 380, color=SHAKE, width=1.4, dash="dashed")
    f.curve(real, left, 380, color="ink", width=1.6)
    worst = max(abs(real(100 + 0.2 * k) - h(100 + 0.2 * k)) for k in range(int((h.walls(top)[1] - 100) / 0.2)))
    assert worst < 420, worst
    say(c, *(f(330, h.depth) + (0, 0.28)), "curve of Morse: 42,990", pos="center", color=SHAKE)
    say(c, *(f(330, depth) - (0, 0.55)), "end from heats: 37,240", pos="center")
    says(c, 6.4, 0.25, "calculated, the solid curve drawn")
