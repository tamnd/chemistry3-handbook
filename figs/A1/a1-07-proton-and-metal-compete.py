"""A1, Chapter 7, fig:edt-compete. Twenty claws at pH 5 and at pH 10, first without calcium and then with as much calcium as EDTA."""

from _a1_07 import CA, EDGE, INK, STRUT, box, free, logk, metal, page, ring
from _a1_numbers import PKA_EDTA, shares

from chb.figlib import FULL, figure

COLOURS = "real"
N, C0 = 20, 0.002
FORMS = {p: [round(N * s) for s in shares(PKA_EDTA, p)[-3:]] for p in (5, 10)}      # two protons, one proton, none
OPEN = {p: round(N * free(C0, C0, logk("Ca", p)) / C0) for p in (5, 10)}
assert FORMS == {5: [19, 1, 0], 10: [0, 13, 7]} and OPEN == {5: 3, 10: 0}


def crowd(c, x0, y0, items):
    for i, draw in enumerate(items):
        draw(c, x0 + 0.58 * (i % 10), y0 - 0.66 * (i // 10))


@figure("a1-07-proton-and-metal-compete", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Two panels with twenty claws each. At pH 5, 19 of the free claws hold two protons and one holds one. With calcium 17 claws are closed, and 3 claws and 3 calcium ions stay free. "
            "At pH 10, 13 claws hold one proton and 7 have none. With calcium all 20 are closed.")
def compete(c):
    page(c, FULL, 2.55)
    for k, ph in enumerate((5, 10)):
        x0 = 0.1 + 6.78 * k
        box(c, x0, 0.88, x0 + 6.45, 5.75, f"pH {ph}", fill="#FBFCFE")
        two, one, _ = FORMS[ph]
        c.text((x0 + 0.2, 5.38), STRUT + "without calcium", pos="right", gap=0, color="mutedtext")
        crowd(c, x0 + 0.62, 4.75, [(lambda c, x, y, h=2 if i < two else 1 if i < two + one else 0: ring(c, x, y, 0.23, protons=h)) for i in range(N)])
        c.segment((x0 + 0.2, 3.62), (x0 + 6.25, 3.62), color=EDGE, width=0.7)
        c.text((x0 + 0.2, 3.27), STRUT + "with as much calcium", pos="right", gap=0, color="mutedtext")
        m = OPEN[ph]
        crowd(c, x0 + 0.62, 2.65, [(lambda c, x, y, h="Ca" if i < N - m else None: ring(c, x, y, 0.23, holds=h, protons=0 if h else 2)) for i in range(N)])
        for i in range(m):
            metal(c, x0 + 0.62 + 0.58 * (7 + i), 1.33, "Ca", 0.12)
    y = 0.22
    for x, words, d in ((0.45, "free claw", 0), (3.35, "proton on it", 1), (6.75, "calcium", 2), (9.5, "calcium in a claw", 3)):
        if d == 0:
            ring(c, x, y, 0.2)
        elif d == 1:
            c.circle((x, y), 0.055, n=12, fill=INK, color=INK, width=0.4)
        elif d == 2:
            metal(c, x, y, "Ca", 0.12)
        else:
            ring(c, x, y, 0.2, holds="Ca")
        c.text((x + 0.3, y), STRUT + words, pos="right", gap=0, color="mutedtext")
