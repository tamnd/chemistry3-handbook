"""Q1, Chapter 8, fig:hli-opening-balloon-and-page. A balloon under the ceiling, and a page of formulas that breaks off."""

from _q1_08 import GREY, INK, NEAR, NIGHT, math, np, page, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 3.2
RUBBER, WOOD, PAPER, PEN = "#C2413B", "#D8B98C", "#FFFEF8", "#1E3A8A"


@figure("q1-08-opening-balloon-and-page", size=(NEAR, H), kind="drawing",
        alt="A red balloon touches the ceiling of a room, and its string hangs down over a wooden table. On the table lies a page with formulas: a pull, another pull, a push. "
            "The third line begins with the letter psi and an equals sign, and then the pen line stops. A pencil lies beside the page.")
def opening(c):
    page(c, NEAR, H)
    x1, y1 = 2.54 * NEAR, 2.54 * H
    c.path([(0, 4.7), (x1, 4.7), (x1, 7.75), (0, 7.75)], closed=True, color=None, fill="#EEF2F6", layer=0)
    c.path([(0, 7.75), (x1, 7.75), (x1, y1), (0, y1)], closed=True, color=None, fill="#CBD5E1", layer=0)
    c.segment((0, 7.75), (x1, 7.75), color=GREY, width=0.8)
    c.path([(0, 0), (x1, 0), (x1, 4.7), (0, 4.7)], closed=True, color=None, fill=WOOD, layer=0)
    c.segment((0, 4.7), (x1, 4.7), color="#A98350", width=1.4)
    for y, a in ((0.9, 0.05), (2.0, -0.06), (3.0, 0.04), (3.9, -0.03)):
        c.path([(x, y + a * math.sin(0.9 * x)) for x in np.linspace(0, x1, 60)], color=tint("#A98350", 0.35), width=0.5)
    # the balloon
    bx, by, r = 2.35, 6.2, 1.45
    out = [(bx + r * math.sin(t) * (1 - 0.10 * math.cos(t) * (math.cos(t) < 0) * -1), by + (1.06 if math.cos(t) > 0 else 1.28) * r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 160)]
    foot = by - 1.28 * r
    c.path(out, closed=True, color="#8F2A25", fill=RUBBER, width=0.9)
    c.path([(bx, foot + 0.02), (bx - 0.16, foot - 0.2), (bx + 0.16, foot - 0.2)], closed=True, color="#8F2A25", fill=RUBBER, width=0.8)
    c.path([(bx - 0.85 + 0.16 * math.cos(t), by + 0.55 + 0.42 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], closed=True, color=None, fill=tint(RUBBER, 0.6))
    c.path([(bx + 0.16 * math.sin(2.1 * s) * s / 2, foot - 0.2 - 0.62 * s) for s in np.linspace(0, 5.0, 80)], color=INK, width=0.9)
    # the page
    a, b, lo, hi = 5.0, 12.2, 0.4, 4.35
    c.path([(a + 0.09, lo - 0.09), (b + 0.09, lo - 0.09), (b + 0.09, hi - 0.09), (a + 0.09, hi - 0.09)], closed=True, color=None, fill="#B79A6C")
    c.path([(a, lo), (b, lo), (b, hi), (a, hi)], closed=True, color=GREY, fill=PAPER, width=0.6)
    text(c, a + 0.35, 3.65, r"$E\Psi = -\frac12\nabla_1^2\Psi - \frac12\nabla_2^2\Psi$", PEN, "right", gap=0)
    text(c, a + 1.05, 2.65, r"$-\frac{2}{r_1}\Psi - \frac{2}{r_2}\Psi + \frac{1}{r_{12}}\Psi$", PEN, "right", gap=0)
    text(c, a + 0.35, 1.5, r"$\Psi =$", PEN, "right", gap=0)
    c.path([(a + 1.35 + 0.42 * s, 1.5 + 0.10 * math.sin(6 * s) * (1 - s)) for s in np.linspace(0, 1, 30)], color=PEN, width=0.9)
    # the pencil
    p, q = np.array([8.3, 0.95]), np.array([11.4, 1.85])
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]]) * 0.12
    tip = p - 0.42 * u
    c.path([p + n, q + n, q - n, p - n], closed=True, color="#8A6A12", fill="#E9B83A", width=0.7)
    c.path([p + n, tip, p - n], closed=True, color="#8A6A12", fill="#F3DFB8", width=0.7)
    c.path([p + n / 3 - 0.28 * u, tip, p - n / 3 - 0.28 * u], closed=True, color=NIGHT, fill=NIGHT, width=0.5)
    c.path([q + n, q + n + 0.25 * u, q - n + 0.25 * u, q - n], closed=True, color="#9F5560", fill="#E19AA4", width=0.7)
