"""O1, Chapter 1, fig:car-burns-or-lasts. Four sentences about a bottle of oil, for a check question. The figure does not tell which one is wrong."""

from _o1_01 import GREY, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
SAY = (("a", ("Oil gives much heat when it burns,", "for its valley lies low."), 0.1, 3.3), ("b", ("Oil lasts in the bottle,", "for its hill is high."), 7.75, 3.3),
       ("c", ("Oil gives so much heat that", "it cannot last for long."), 0.1, 0.75), ("d", ("A lit wick helps a little oil", "over the hill, and then more."), 7.75, 0.75))


@figure("o1-01-check-burns-or-lasts", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A bottle of oil and four sentences. a: Oil gives much heat when it burns, for its valley lies low. b: Oil lasts in the bottle, for its hill is high. "
            "c: Oil gives so much heat that it cannot last for long. d: A lit wick helps a little oil over the hill, and then more.")
def say(c):
    page(c, FULL, 2.0)
    x, y = 6.73, 1.0
    c.rounded_rect(x - 0.5, y, x + 0.5, y + 1.9, 0.14, fill="#DCC24A", color="ink", width=1.0)
    c.polygon([(x - 0.18, y + 1.9), (x + 0.18, y + 1.9), (x + 0.15, y + 2.7), (x - 0.15, y + 2.7)], fill="#F2E7B0", color="ink", width=1.0)
    c.polygon([(x - 0.18, y + 2.7), (x + 0.18, y + 2.7), (x + 0.18, y + 2.98), (x - 0.18, y + 2.98)], fill="#A16207", color="ink", width=0.8)
    c.polygon([(x - 0.46, y + 0.45), (x + 0.46, y + 0.45), (x + 0.46, y + 1.2), (x - 0.46, y + 1.2)], fill="white", color="ink", width=0.7)
    c.text((x, y + 0.82), STRUT + "OIL")
    for mark, lines, u, v in SAY:
        w, h = 5.6, 1.35
        c.rounded_rect(u, v, u + w, v + h, 0.16, fill="white", color=GREY, width=0.9)
        right = u > x
        m = (u if right else u + w, v + h / 2)
        tip = (x + 0.75, y + 1.7) if right else (x - 0.75, y + 1.7)
        c.polygon([(m[0], m[1] + 0.15), (m[0] + (0.02 if right else -0.02), m[1] - 0.15), (m[0] + 0.4 * (tip[0] - m[0]), m[1] + 0.2 * (tip[1] - m[1]))], fill="white", color=GREY, width=0.9)
        c.text((u + 0.32, v + h / 2), STRUT + rf"\textbf{{{mark}}}", color=GREY)
        for k, t in enumerate(lines):
            c.text((u + 0.62, v + h / 2 + 0.23 - 0.46 * k), STRUT + t, pos="right", gap=0)
