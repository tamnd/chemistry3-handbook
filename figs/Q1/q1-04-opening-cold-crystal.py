"""Q1, Chapter 4, fig:vib-opening-cold-crystal. A frozen drop of hydrogen beside a thermometer, and under the lens molecules whose lengths are drawn by chance from the cloud of the lowest state."""

from _q1_04 import BACK, FILL, FULL, GREY, INK, SQUARE, WALL, atom, math, np, page, psi, spread, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 3.1


@figure("q1-04-opening-cold-crystal", size=(FULL, H), kind="drawing",
        alt="Left, a small glass with a white frozen drop of hydrogen and a thermometer whose thread is at the lowest mark. Right, under a lens, seven hydrogen molecules with their atoms at seven different distances. "
            "Below them a cloud on a scale from 50 to 100 picometres, thickest at 75.")
def cold(c):
    page(c, FULL, H)
    # the glass with the drop and the thermometer
    c.path([(0.5, 0.95), (4.4, 0.95)], color=WALL, width=1.0)
    c.path([(1.0, 4.6), (1.0, 1.35), (1.3, 1.0), (2.9, 1.0), (3.2, 1.35), (3.2, 4.6)], color=GREY, width=1.2)
    drop = [(2.1 + 0.95 * math.cos(t), 1.12 + 0.75 * max(0.0, math.sin(t)) ** 0.8) for t in np.linspace(0, math.pi, 60)]
    c.path(drop, closed=True, color="#9AA7B8", fill="#EEF3F8", width=0.8)
    c.path([(1.6, 1.42), (1.85, 1.62), (2.1, 1.68)], color="white", width=1.6)
    for k in range(9):
        c.circle((1.35 + 0.19 * k, 1.05 + 0.03 * (k % 3)), 0.05, n=16, color=None, fill="#CBD5E1", layer=FILL)
    x = 3.85
    c.rounded_rect(x - 0.13, 1.45, x + 0.13, 6.3, 0.13, color=INK, fill="white", width=0.8)
    c.circle((x, 1.35), 0.24, n=50, color=INK, fill="#C62828", width=0.8)
    c.path([(x, 1.4), (x, 1.75)], color="#C62828", width=2.6)
    for k in range(9):
        c.segment((x + 0.13, 1.75 + 0.5 * k), (x + 0.3, 1.75 + 0.5 * k), color=INK, width=0.5)
    text(c, x + 0.35, 1.78, "1 K", INK, "right", gap=1)
    text(c, 2.1, 0.5, "a drop that is frozen", INK)
    # the lens
    r, cx, cy = 2.3, 8.9, 5.35
    c.circle((cx, cy), r, n=140, color=INK, fill="#F4F7FB", width=1.0, layer=BACK)
    for p, q in (((2.75, 1.7), (7.1, 3.9)), ((2.5, 1.85), (7.2, 6.95))):
        c.segment(p, q, color=GREY, width=0.5, dash="dashed", layer=BACK)
    s = spread("H2")
    draws = np.random.default_rng(70).normal(74.9, s, 7)
    turns = (12, 74, 140, 40, 100, 165, 55)
    spots = ((-1.15, 1.1), (0.35, 1.35), (1.45, 0.5), (-0.05, 0.1), (-1.5, -0.35), (0.95, -1.05), (-0.45, -1.35))
    for d, t, (u, v) in zip(draws, turns, spots):
        a = math.radians(t)
        h = 0.0052 * d
        p, q = (cx + u - h * math.cos(a), cy + v - h * math.sin(a)), (cx + u + h * math.cos(a), cy + v + h * math.sin(a))
        c.segment(p, q, color=INK, width=2.0)
        for z in (p, q):
            atom(c, *z, 0.22, "H")
    text(c, 11.35, 6.9, "molecules", INK, "right", gap=0)
    text(c, 11.35, 6.5, "of hydrogen", INK, "right", gap=0)
    # the scale of the lengths
    y0, x0, k = 1.15, 5.7, 0.13
    f = lambda pm: x0 + k * (pm - 45)
    c.path([(f(47), y0), (f(103), y0)], color=INK, width=0.6, arrow="->")
    for t in (50, 75, 100):
        c.tick((f(t), y0), (0, 1))
        text(c, f(t), y0, str(t), INK, "below", gap=4)
    text(c, f(103), y0, "pm", INK, "right", gap=3)
    pts = [(f(u), y0 + 1.25 * float(psi(0, (u - 74.9) / (s * math.sqrt(2)))) ** 2 / 0.5642) for u in np.linspace(47, 102, 160)]
    c.path([(f(47), y0), *pts, (f(102), y0)], closed=True, color=None, fill=tint(SQUARE, 0.8), layer=FILL)
    c.path(pts, color=SQUARE, width=1.4)
    for d in draws:
        c.circle((f(d), y0 + 0.13), 0.075, n=24, color=INK, fill="white", width=0.7)
