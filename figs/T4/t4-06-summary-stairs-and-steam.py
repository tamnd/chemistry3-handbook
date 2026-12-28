"""T4, Chapter 6, summary. The chapter in six pictures."""

from _t4_06 import COOL, CURVE, ENERGY, FULL, GREY, MASS, STEP, SULFUR, arrow, figure, flame, grains, page, panel, pt, rect, tint, words

H = 3.1


@figure("t4-06-summary-stairs-and-steam", size=(FULL, H), kind="story",
        alt="Six small pictures. Burn: a flame on yellow sulfur. Step: a slanting line up to a falling curve. Cool: a level line back to the left. Step: a second, shorter slanting line. Take away: trioxide goes into strong acid. Sell: a drum of acid and a wavy arrow of heat to a turbine.")
def way(c):
    page(c, FULL, H)
    names = ("1. Burn.", "2. Step up.", "3. Cool.", "4. Step again.", "5. Take it away.", "6. Sell both.")
    w, h = 4.35, 3.7
    for k, name in enumerate(names):
        x, y = 0.1 + (k % 3) * (w + 0.1), 4.0 - (k // 3) * (h + 0.15)
        panel(c, x, y, x + w, y + h, name)
        m = x + w / 2
        if k == 0:
            c.polygon([(m - 1.0, y + 0.5), (m + 1.0, y + 0.5), (m + 0.6, y + 1.05), (m - 0.6, y + 1.05)], fill=tint(SULFUR, 0.2), color="#8F5B00", width=1.0)
            flame(c, m, y + 1.05, 1.1)
        if k in (1, 2, 3):
            def at(u, v, x=x, y=y):
                return x + 0.6 + 3.2 * u, y + 0.45 + 2.5 * v
            c.path([at(0, 1), at(0, 0), at(1, 0)], color=GREY, width=1.0)
            c.path([at(u / 20, 0.97 - 0.62 * (u / 20) ** 2) for u in range(21)], color=CURVE, width=1.8)
            p, q, r, s = (0.06, 0), (0.71, 0.655), (0.13, 0.655), (0.385, 0.88)
            c.segment(at(*p), at(*q), color=STEP if k == 1 else GREY, width=2.4 if k == 1 else 1.2)
            if k > 1:
                c.path([at(*q), at(*r)], color=COOL if k == 2 else GREY, width=2.4 if k == 2 else 1.2, arrow="->")
            if k > 2:
                c.segment(at(*r), at(*s), color=STEP, width=2.4)
        if k == 4:
            rect(c, x + 0.5, y + 0.4, x + w - 0.5, y + 1.3, colour="#8F5B00", fill=tint("#8F5B00", 0.7))
            words(c, m, y + 0.85, "strong acid")
            for u, t in ((-1.0, 10), (0.0, 50), (1.0, 80)):
                pt.molecule(c, (m + u, y + 2.55), "SO3", r=0.2, turn=t)
                c.arrow((m + u, y + 2.1), (m + u, y + 1.4), width=1.2)
        if k == 5:
            rect(c, x + 0.5, y + 0.5, x + 1.6, y + 2.2, colour=MASS, width=1.3, fill=tint(MASS, 0.7))
            for v in (1.05, 1.65):
                c.segment((x + 0.5, y + v), (x + 1.6, y + v), color=MASS, width=0.9)
            words(c, x + 1.05, y + 2.5, "acid", colour=MASS)
            arrow(c, [(x + 2.0, y + 1.35), (x + 3.0, y + 1.35)], "energy")
            c.polygon([(x + 3.15, y + 1.05), (x + 3.15, y + 1.65), (x + 3.95, y + 2.05), (x + 3.95, y + 0.65)], fill=tint(ENERGY, 0.75), color=ENERGY, width=1.2)
            words(c, x + 3.2, y + 2.5, "steam", colour=ENERGY)
