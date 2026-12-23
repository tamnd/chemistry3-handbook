"""O1, Chapter 7, fig:hil-far-and-fast. Four profiles for the four combinations of far or near with fast or slow."""

from _o1_07 import GREY, HILL, STRUT, half, page, way, words

from chb.figlib import FULL, figure

assert words(half(43)) == "3.8 µs"
ROWS = (("far and slow", "butane and oxygen", "2877.5 kJ/mol down", (0, 1.6, -1.3)),
        ("far and fast", r"$\mathrm{H_3O^+}$ and $\mathrm{OH^-}$ in water", "79.9 kJ/mol down", (0, 0.35, -1.3)),
        ("near and slow", "(\\textit{Z})- to (\\textit{E})-but-2-ene", "3.1 kJ/mol down", (0, 1.6, -0.12)),
        ("near and fast", "a ring from chair to chair", "0 kJ/mol", (0, 0.6, 0.3, 0.6, 0.0)))


@figure("o1-07-far-and-fast", size=(FULL, 3.5), kind="energy-profile",
        alt="Four small profiles. Far and slow: butane and oxygen, a high hill and a deep drop. Far and fast: H3O plus and OH minus, a tiny hill and a deep drop. Near "
            "and slow: the two but-2-enes, a high hill and almost no drop. Near and fast: the flip of a ring, two low passes with a small valley between them, and no drop.")
def four(c):
    page(c, FULL, 3.5)
    for n, (name, who, drop, hs) in enumerate(ROWS):
        x, y = 0.15 + 6.75 * (n % 2), 4.55 - 4.45 * (n // 2)
        c.rounded_rect(x, y, x + 6.45, y + 4.25, 0.1, color="light", width=0.8)
        base = y + (1.75 if n < 2 else 1.25)
        way(c, (x + 0.7, x + 1.8, x + 2.9) if len(hs) == 3 else (x + 0.7, x + 1.4, x + 1.8, x + 2.2, x + 2.9), [base + h for h in hs], half=0.4 if len(hs) == 3 else 0.3, colour=HILL)
        c.text((x + 0.2, y + 3.9), STRUT + name, pos="right", gap=0, color=HILL)
        c.text((x + 6.25, y + 3.9), STRUT + who, pos="left", gap=0)
        c.text((x + 3.45, base + 0.55), STRUT + drop, pos="right", gap=0, color=GREY)
