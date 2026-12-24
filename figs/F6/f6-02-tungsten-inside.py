"""F6, Chapter 2, fig:alc-tungsten. A gold bar with a core of tungsten, and two boxes of the same size and the same mass: 14 atoms of
gold (197 u each) and 15 atoms of tungsten (184 u each)."""

from _f6_02 import FULL, GOLD, INK, TUNGSTEN, card, figure, page, say, tint

U = {"Au": 196.97, "W": 183.84}
CORE = 100.0 / 19.26 - 100.0 / 19.28


@figure("f6-02-tungsten-inside", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left a yellow bar that is cut across. Its skin is gold, its core is grey tungsten. Right two boxes of the same size. The first holds 14 large atoms of gold, the second 15 atoms of tungsten "
            "that sit closer together. Under both stands the same mass, 2760 units.")
def core(c):
    page(c, FULL, 2.45)
    assert abs(14 * U["Au"] - 15 * U["W"]) < 1 and CORE < 0.01
    x, y, w, h, d = 0.4, 2.3, 2.4, 1.6, 1.5
    c.polygon([(x, y + h), (x + d, y + h + 0.8), (x + d + w, y + h + 0.8), (x + w, y + h)], color="#8A6A12", fill=tint(GOLD, 0.45), width=1.0)
    c.polygon([(x + w, y), (x + w + d, y + 0.8), (x + w + d, y + h + 0.8), (x + w, y + h)], color="#8A6A12", fill=tint(GOLD, 0.1), width=1.0)
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="#8A6A12", fill=tint(GOLD, 0.25), width=1.0)
    c.polygon([(x + 0.36, y + 0.24), (x + w - 0.36, y + 0.24), (x + w - 0.36, y + h - 0.24), (x + 0.36, y + h - 0.24)], color=INK,
              fill=tint(TUNGSTEN, 0.2), width=0.8)
    say(c, 2.35, 5.4, "a bar, cut open")
    say(c, 2.35, 1.55, ["outside gold,", "inside tungsten"])
    for x0, el, colour, edge, rows, words in (
            (5.2, "Au", GOLD, "#8A6A12", (5, 4, 5), "gold: 14 atoms, 197 u each"), (9.5, "W", TUNGSTEN, "#334155", (5, 5, 5), "tungsten: 15 atoms, 184 u")):
        card(c, x0, 1.9, x0 + 3.9, 4.8, edge, 0.95, 1.1)
        r = 0.36 if el == "Au" else 0.345
        for k, n in enumerate(rows):
            for i in range(n):
                shift = 0.38 if n == 4 else 0.0
                p = (x0 + 0.43 + shift + 0.76 * i, 4.28 - 0.93 * k)
                c.circle(p, r, color=edge, fill=tint(colour, 0.3 if el == "Au" else 0.55), width=0.8)
                c.text(p, el, size="scriptsize")
        say(c, x0 + 1.95, 5.2, words, size="scriptsize")
        say(c, x0 + 1.95, 1.45, "together about 2760 u")
    say(c, 9.3, 0.75, "the same room and the same mass, so the same density")
