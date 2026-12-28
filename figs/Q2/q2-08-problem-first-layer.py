"""Q2, Chapter 8, fig:sur-problem-first-layer. The layer around a chloride ion and one water molecule, on one scale."""
from _q2_08 import FULL, INK, MINUS, SEA, el, figure, lines, math, page, tint


@figure("q2-08-problem-first-layer", size=(FULL, 2.7), kind="drawing",
        alt="Left, a chloride ion with a radius of 181 pm inside a blue ring that ends at 362 pm. Right, one water molecule on the same scale: a red ball of 152 pm with two hydrogen balls of 120 pm that stick out of it. It is about as large as the ring is wide. A bar shows 200 pm.")
def chart(c):
    page(c, FULL, 2.7)
    k = 3.2 / 362
    p = (3.6, 3.42)
    c.circle(p, 362 * k, color=SEA, fill=tint(SEA, 0.75), width=1.1)
    c.circle(p, 181 * k, color=MINUS, fill=tint(MINUS, 0.65), width=1.1)
    c.text(p, r"$\mathrm{Cl}^-$", pos="center", gap=0, halo=False)
    for r, a in ((181, 35), (362, -25)):
        q = (p[0] + r * k * math.cos(math.radians(a)), p[1] + r * k * math.sin(math.radians(a)))
        c.segment(q, (7.2, q[1]), color="muted", width=0.7)
        lines(c, 7.3, q[1], f"{r} pm", pos="right")
    o = (10.9, 3.7)
    for a in (-90 - 52.25, -90 + 52.25):
        q = (o[0] + 96 * k * math.cos(math.radians(a)), o[1] + 96 * k * math.sin(math.radians(a)))
        c.circle(q, 120 * k, color="#6B7280", fill="white", width=0.9)
    c.circle(o, 152 * k, color=el.colour("O"), fill=tint(el.colour("O"), 0.35), width=0.9)
    lines(c, 10.9, 5.75, "one water molecule")
    x = 10.9 - 100 * k
    c.path([(x, 1.15), (x, 0.95), (x + 200 * k, 0.95), (x + 200 * k, 1.15)], color=INK, width=1.0)
    lines(c, 10.9, 0.55, "200 pm")
