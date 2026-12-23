"""Q1, Chapter 3, fig:ope-rules-page. The six rules of the volume with a small picture each; the sixth waits for Chapter 6."""

from _q1_03 import FULL, GREY, INK, KINETIC, MINUS, REAL, SQUARE, TOTAL, cloud, dot, draws, graph, hand, line, math, page, random, square, text, tint, wave

from chb.figlib import FILL, figure

H = 3.55


@figure("q1-03-rules-page", size=(FULL, H), kind="drawing",
        alt="Six cards. 1 State: a cloud with two hills and dots under it. 2 Operator: a wave goes into a box and another wave comes out. 3 Result: a scale with three marks and an arrow on one of them. 4 Share: three bars of "
            "different heights. 5 Time: a clock hand that turns with the clock. 6 Exchange: an empty card with a dashed edge.")
def rules(c):
    page(c, FULL, H)
    names = (("State", SQUARE), ("Operator", MINUS), ("Result", KINETIC), ("Share", REAL), ("Time", TOTAL), ("Exchange", GREY))
    for i, (name, col) in enumerate(names):
        x0, y0 = 0.1 + 4.48 * (i % 3), 4.6 - 4.4 * (i // 3)
        x1, y1 = x0 + 4.28, y0 + 4.2
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, fill="white" if i == 5 else tint(col, 0.96), width=1.1, dash="dashed" if i == 5 else "solid", layer=FILL)
        text(c, x0 + 0.25, y1 - 0.4, f"{i + 1}  {name}", col, "right", gap=0)
        m, b = (x0 + x1) / 2, y0 + 1.15
        if i == 0:
            cloud(c, square(2), x0 + 0.6, x1 - 0.6, b, 0.85)
            rng = random.Random(4)
            for u in draws(square(2), 45, 12):
                dot(c, x0 + 0.6 + (x1 - x0 - 1.2) * u, y0 + 0.75 + 0.28 * rng.random(), 0.035)
            text(c, m, y0 + 0.38, r"$\lvert\psi\rvert^2$: the chance", INK)
        elif i == 1:
            b += 0.75
            for a, g in ((x0 + 0.2, lambda u: math.sin(math.pi * u)), (x1 - 1.35, lambda u: math.cos(math.pi * u))):
                line(c, a, a + 1.15, b)
                wave(c, graph(g, a, a + 1.15, b, 0.6), b)
            c.rounded_rect(m - 0.42, b - 0.42, m + 0.42, b + 0.42, 0.08, color=INK, fill="white", width=1.0)
            text(c, m, b, r"$\hat p$", INK, size="normalsize", gap=0)
            c.arrow((x0 + 1.42, b), (m - 0.45, b), color=INK, width=0.9)
            c.arrow((m + 0.45, b), (x1 - 1.4, b), color=INK, width=0.9)
            text(c, m, y0 + 0.38, "a function from a function", INK)
        elif i == 2:
            c.segment((x0 + 0.4, b), (x1 - 0.4, b), color=INK, width=1.0)
            for k, u in enumerate((0.09, 0.36, 0.81)):
                x = x0 + 0.6 + 3.2 * u
                c.segment((x, b - 0.12), (x, b + 0.12), color=KINETIC, width=1.8)
                if k == 1:
                    c.arrow((x, b + 1.45), (x, b + 0.2), color=KINETIC, width=1.8)
                    text(c, x + 0.15, b + 1.15, "this one", INK, "right", gap=0)
            text(c, m, y0 + 0.38, "one of the eigenvalues", INK)
        elif i == 3:
            for k, h in enumerate((1.7, 0.95, 0.35)):
                x = x0 + 0.75 + 1.05 * k
                c.path([(x, b), (x + 0.65, b), (x + 0.65, b + h), (x, b + h)], closed=True, color=REAL, fill=tint(REAL, 0.6), width=1.0)
            c.segment((x0 + 0.5, b), (x1 - 0.5, b), color=INK, width=0.8)
            text(c, m, y0 + 0.38, r"chance $\lvert c_j\rvert^2$", INK)
        elif i == 4:
            y = b + 0.85
            hand(c, m, y, 0.95, 60, color=INK, width=1.6)
            pts = [(m + 0.62 * math.cos(math.radians(a)), y + 0.62 * math.sin(math.radians(a))) for a in range(50, -45, -5)]
            c.path(pts, color=TOTAL, width=1.2, arrow="->")
            text(c, m, y0 + 0.38, r"$\mathrm{i}\hbar\,\partial\Psi/\partial t = \hat H\Psi$", INK)
        else:
            text(c, m, y0 + 2.0, "free until Chapter 6", GREY)
