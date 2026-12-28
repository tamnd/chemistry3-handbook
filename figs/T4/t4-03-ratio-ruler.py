"""T4, Chapter 3, Section 1. A ruler of hydrogen to carbon monoxide: what gives a gas, and what a product needs."""

from _t4_03 import FULL, GONE, MASS, REFORM, SHIFT, arrow, figure, page, tint, words

H = 2.75


@figure("t4-03-ratio-ruler", size=(FULL, H), kind="drawing",
        alt="A ruler from 0 to 4 for the moles of hydrogen for one mole of carbon monoxide. Above stand the needs: aldehydes 1, methanol 2, long chains a little above 2, methane 3, and an arrow to the right for ammonia, which wants hydrogen without carbon monoxide. Below stand the sources: carbon with steam 1, methane with carbon dioxide 1, methane with oxygen 2, methane with steam 3. The shift moves a gas to the right.")
def way(c):
    page(c, FULL, H)
    x0, step, y = 1.6, 2.35, 3.3

    def X(v):
        return x0 + step * v

    c.path([(X(0) - 0.3, y - 0.3), (X(4) + 0.4, y - 0.3), (X(4) + 0.4, y + 0.3), (X(0) - 0.3, y + 0.3)], closed=True, width=1.0, fill=tint("#F59F00", 0.8))
    for i in range(41):
        c.segment((X(i / 10), y + 0.3), (X(i / 10), y + (0.05 if i % 10 == 0 else 0.15 if i % 5 == 0 else 0.21)), width=0.7)
    for i in range(5):
        words(c, X(i), y - 0.12, str(i))
    words(c, 0.15, 6.3, "what the product needs", pos="right", colour=SHIFT)
    for v, name, up in ((1, "aldehydes", 0), (2.1, "long chains", 0.75), (3, "methane", 0)):
        c.segment((X(v), y + 0.32), (X(v), y + 0.85 + up), color=SHIFT, width=1.0)
        words(c, X(v), y + 1.08 + up, name, colour=SHIFT)
    c.segment((X(2), y + 0.32), (X(2), y + 0.85), color=SHIFT, width=1.0)
    words(c, X(2) + 0.1, y + 1.08, "methanol", pos="left", colour=SHIFT)
    arrow(c, [(X(3.75), y + 1.08), (X(4.35), y + 1.08)], colour=SHIFT)
    words(c, X(4.0), y + 1.5, "ammonia: no CO", colour=SHIFT)
    words(c, 0.15, 0.35, "what a reaction gives", pos="right", colour=REFORM)
    for v, name in ((1, ["C + H₂O", "CH₄ + CO₂"]), (2, ["CH₄ + ½ O₂"]), (3, ["CH₄ + H₂O"])):
        c.segment((X(v), y - 0.32), (X(v), y - 0.75), color=REFORM, width=1.0)
        words(c, X(v), y - 1.0 - 0.2 * (len(name) - 1), name, colour=REFORM)
    arrow(c, [(X(1.6), 0.95), (X(2.9), 0.95)], colour=GONE)
    words(c, X(3.0), 0.95, "the shift moves a gas this way", pos="right", colour=GONE)
    words(c, X(0) - 0.3, y - 0.65, "H₂ : CO", pos="right", colour=MASS)
