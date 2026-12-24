"""T1, Chapter 9, check question of Section 1. Three reactions with the height before and after. The heights are from the tables of NIST and P2, Chapter 3."""

from _t1_09 import FULL, GREY, figure, level, page, panel, words

H = 2.6


@figure("t1-09-check-sign", size=(FULL, H), kind="energy-profile",
        alt="Three boxes with the height before and after a reaction at 25 degrees Celsius, in kilojoules. A: nitrogen and hydrogen at 0 become two moles of ammonia at minus 92. B: calcium carbonate at minus 1207 becomes calcium oxide and carbon dioxide at minus 1029. C: two moles of carbon monoxide and one of oxygen at minus 221 become carbon dioxide at minus 787.")
def way(c):
    page(c, FULL, H)
    sets = (("A", "N₂ + 3 H₂", "2 NH₃", 0.0, -91.8), ("B", "CaCO₃", "CaO + CO₂", -1206.9, -1028.6), ("C", "2 CO + O₂", "2 CO₂", -221.1, -787.0))
    for k, (name, left, right, a, b) in enumerate(sets):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 6.45, name)
        top = 4.75
        step = 3.0 * abs(b - a) / 566.0 + 0.35
        ya, yb = (top, top - step) if a > b else (top - step, top)
        level(c, x + 0.3, x + 1.95, ya)
        level(c, x + 2.3, x + 3.95, yb)
        c.segment((x + 1.98, ya), (x + 2.27, yb), color=GREY, width=0.8, dash="dashed")
        for u, yy, t, v, up in ((x + 1.12, ya, left, a, a > b), (x + 3.12, yb, right, b, b > a)):
            words(c, u, yy + 0.3, t)
            words(c, u, yy - 0.3, f"{v:.0f}".replace("-", "−"), colour=GREY)
        words(c, x + 2.12, 0.5, "heights in kJ", colour="mutedtext")
