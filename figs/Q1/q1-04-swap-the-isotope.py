"""Q1, Chapter 4, fig:vib-swap-the-isotope. The lowest levels of H2, HD, D2 and T2 on the floor of one valley, and the energy that each one needs to break."""

from _q1_04 import BACK, FULL, INK, MOLE, POTENTIAL, TOTAL, atom, frame, np, page, text
from _q1_04h2 import DEEP, DEUTERON, PROTON, TRITON, levels, valley

from chb.figlib import figure

COLOURS = "real"
H = 3.3
KINDS = (("H_2", "H", "H", PROTON, PROTON), ("HD", "H", "D", PROTON, DEUTERON), ("D_2", "D", "D", DEUTERON, DEUTERON), ("T_2", "T", "T", TRITON, TRITON))
REST = [float(levels(a * b / (a + b))[0]) * MOLE for _, _, _, a, b in KINDS]
NEED = [DEEP * MOLE - e for e in REST]
assert [round(e, 1) for e in REST] == [26.1, 22.6, 18.5, 15.1] and [round(e) for e in NEED] == [432, 435, 440, 443]


@figure("q1-04-swap-the-isotope", size=(FULL, H), kind="graph",
        alt="The floor of the valley of hydrogen up to 40 kilojoules per mole with four levels: H2 at 26.1, HD at 22.6, D2 at 18.5 and T2 at 15.1. From each level an arrow goes up to the line of two free atoms far above. "
            "The numbers at the arrows are 432, 435, 440 and 443.")
def swap(c):
    page(c, FULL, H)
    f = frame(c, (50, 105), (0, 40), (1.15, 0.95, 5.5, 5.9))
    f.axes("R", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(50, 60, 70, 80, 90, 100), yticks=(0, 10, 20, 30, 40), over=(0.15, 0.25))
    xs = np.linspace(50, 105, 300)
    c.path([f(x, y) for x, y in zip(xs, valley(xs) * MOLE) if y <= 40], color=POTENTIAL, width=1.9)
    top = 7.35
    c.segment((7.3, top), (13.3, top), color=INK, width=1.0)
    text(c, 7.3, top, "two free atoms", INK, "above right", gap=3)
    for i, ((name, p, q, _, _), e, n) in enumerate(zip(KINDS, REST, NEED)):
        inside = [x for x in xs if valley(x) * MOLE <= e]
        x = 7.95 + 1.5 * i
        y = f(0, e)[1]
        c.segment((f(inside[0], 0)[0], y), (f(inside[-1], 0)[0], y), color=TOTAL, width=1.8)
        c.segment((f(inside[-1], 0)[0], y), (x, y), color=INK, width=0.5, dash="dashed", layer=BACK)
        c.arrow((x, y), (x, top), color=INK, width=1.3)
        c.path([(x - 0.16, 6.05), (x + 0.16, 6.2), (x + 0.16, 6.45), (x - 0.16, 6.3)], closed=True, color=None, fill="white")
        c.segment((x - 0.16, 6.05), (x + 0.16, 6.2), color=INK, width=0.8)
        c.segment((x - 0.16, 6.3), (x + 0.16, 6.45), color=INK, width=0.8)
        text(c, x, 5.2, f"{n:.0f}", INK, "right", gap=4)
        text(c, x, 1.75, f"$\\mathrm{{{name}}}$", INK)
        c.segment((x - 0.2, 1.2), (x + 0.2, 1.2), color=INK, width=1.6)
        for s, k in ((-0.2, p), (0.2, q)):
            atom(c, x + s, 1.2, 0.19, k)
