"""A1, Chapter 7, fig:edt-magnesium-out. The water of the lower village with enough EDTA, at pH 10 and at pH 12. One ion for 0.1 mmol/L."""

from _a1_07 import EDGE, STRUT, metal, page, ring, rows

from chb.figlib import FULL, figure

CA_N, MG_N = 16, 9
assert CA_N * 0.1 == 1.6 and abs(MG_N * 0.1 - 0.9) < 1e-9
ORDER = [{"C": "Ca", "M": "Mg"}[k] for k in "CMCCMCCMCCMCCMCMCCMCMCCMC"]
assert (ORDER.count("Ca"), ORDER.count("Mg")) == (CA_N, MG_N)
LEFT_OVER = 6.9e-12 / 0.010 ** 2
assert LEFT_OVER / 9.0e-4 < 1e-4                             # of nine ions in the drawing not one stays in the water


@figure("a1-07-magnesium-falls-out", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Two glasses with 16 calcium and 9 magnesium ions. At pH 10 all 25 sit in claws in the water. At pH 12 the 16 calcium ions sit in claws, and the 9 magnesium ions lie in a white solid at the bottom, without claws.")
def out(c):
    page(c, FULL, 2.75)
    for k, ph in enumerate((10, 12)):
        x0 = 0.35 + 6.75 * k
        c.polygon([(x0, 1.3), (x0 + 6.0, 1.3), (x0 + 6.0, 5.6), (x0, 5.6)], fill="#F1F7FB", color=None)
        c.segment((x0, 5.6), (x0 + 6.0, 5.6), color="#8FB3CC", width=1.0)
        c.path([(x0, 6.0), (x0, 1.3), (x0 + 6.0, 1.3), (x0 + 6.0, 6.0)], color="#5B6472", width=1.6)
        c.text((x0 + 3.0, 6.4), STRUT + f"pH {ph}")
        low = 1.4 if ph == 10 else 2.35
        items, net = (ORDER, 5) if ph == 10 else (["Ca"] * CA_N, 4)
        for m, (x, y) in zip(items, rows(net, net, (x0 + 0.15, low, x0 + 5.85, 5.5)), strict=True):
            ring(c, x, y, 0.24, holds=m)
        if ph == 12:
            c.polygon([(x0 + 0.35, 1.36), (x0 + 5.65, 1.36), (x0 + 5.35, 1.85), (x0 + 4.4, 2.12), (x0 + 3.0, 2.2), (x0 + 1.6, 2.1), (x0 + 0.65, 1.85)], fill="white", color=EDGE, width=1.0)
            for i in range(9):
                metal(c, x0 + 1.0 + 0.5 * i, 1.6 + (0.25 if i % 2 and 0 < i < 8 else 0.0), "Mg", 0.12)
        c.text((x0 + 3.0, 0.9), STRUT + ("25 claws are taken" if ph == 10 else "16 claws are taken"), color="mutedtext")
    for x, words, what in ((1.5, "calcium in a claw", "Ca"), (5.6, "magnesium in a claw", "Mg"), (10.2, "magnesium", None)):
        if what:
            ring(c, x, 0.3, 0.24, holds=what)
        else:
            metal(c, x, 0.3, "Mg", 0.12)
        c.text((x + 0.4, 0.3), STRUT + words, pos="right", gap=0, color="mutedtext")
