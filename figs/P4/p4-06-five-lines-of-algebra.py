"""P4, Chapter 6, fig:nev-five-lines. The five moves from the steps to the law."""

from _p4_06 import BACK, FORMED, FULL, HIDDEN, USED, UNDER, page, tint

from chb.figlib import figure

ROWS = (("write each rate", (("k_1[\\mathrm{A}]", USED), ("k_{-1}[\\mathrm{B}]", BACK), ("k_2[\\mathrm{B}]", FORMED))),
        ("balance the hidden one", (("\\frac{\\mathrm{d}[\\mathrm{B}]}{\\mathrm{d}t} = k_1[\\mathrm{A}] - k_{-1}[\\mathrm{B}] - k_2[\\mathrm{B}]", "ink"),)),
        ("gain equals loss", (("k_1[\\mathrm{A}] = (k_{-1} + k_2)\\,[\\mathrm{B}]", "ink"),)),
        ("solve for the hidden one", (("[\\mathrm{B}] = \\frac{k_1}{k_{-1} + k_2}\\,[\\mathrm{A}]", HIDDEN),)),
        ("put it into the rate", (("r = k_2[\\mathrm{B}] = \\frac{k_1k_2}{k_{-1} + k_2}\\,[\\mathrm{A}]", "ink"),)))


@figure("p4-06-five-lines-of-algebra", size=(FULL, 2.95), kind="drawing",
        alt="Five rows, numbered 1 to 5. Write each rate: k1 times A, k minus 1 times B, k2 times B. Balance the hidden one: its change is the first minus the "
            "two others. Gain equals loss. Solve for the hidden one. Put it into the rate: k1 times k2 over the sum of k minus 1 and k2, times A. A "
            "purple band beside rows 2 to 5 shows where the hidden substance stands.")
def five(c):
    page(c, FULL, 2.95)
    for i, (words, terms) in enumerate(ROWS):
        y = 6.75 - 1.4 * i
        if i:
            c.arrow((0.55, y + 1.02), (0.55, y + 0.4), color="muted")
        c.circle((0.55, y), 0.3, n=48, width=0.9, fill=tint(HIDDEN, 0.85))
        c.label((0.55, y), str(i + 1), pos="center")
        c.text((1.15, y), words, pos="right", gap=0)
        for k, (t, col) in enumerate(terms):
            c.label((6.2 + 1.75 * k, y), t, pos="right", gap=0, color=col, size="normalsize", box=(1.4 if len(terms) > 1 else 6.0, 0.9))
        if i < 4:
            c.path([(1.15, y - 0.7), (13.2, y - 0.7)], color="light", width=0.6, layer=UNDER)
