"""P2, Chapter 9, fig:buf-five-millimoles. The three beakers after 5 mmol of strong acid: what is left of each partner, and the pH."""

from _p2_09 import ACID, BASE, ethanoate

from chb.figlib import FULL, figure, tint

CASES = ((10, 100), (10, 200), (3, 100))               # mmol of each partner, mL
END = [ethanoate(n, n, -5, v) for n, v in CASES]
assert [round(p, 2) for p in END[:2]] == [4.28, 4.29] or [round(p, 2) for p in END[:2]] == [4.28, 4.28], END
assert round(END[2], 1) == 1.7, END
H = 0.27


@figure("p2-09-five-millimoles", size=(FULL, 2.0), kind="graph",
        alt="Three beakers after 5 mmol of strong acid, amounts in millimoles. The first two have 15 of the acid partner and 5 of the base partner, "
            "and the pH is 4.28. The third has 6 of the acid partner, no base, and 2 of free oxonium, and the pH is 1.7.")
def five_millimoles(c):
    for k, (n, v) in enumerate(CASES):
        x0 = 6.9 * k
        c.segment((x0, 0), (x0 + 5.4, 0), width=0.9)
        base, free = max(n - 5, 0), max(5 - n, 0)
        for j, (name, m, col) in enumerate((("\\mathrm{HA}", n + min(n, 5), "#9AA3AF"), ("\\mathrm{A^-}", base, BASE), ("\\mathrm{H_3O^+}", free, ACID))):
            x = x0 + 0.3 + 1.75 * j
            if m:
                c.path([(x, 0), (x + 1.25, 0), (x + 1.25, H * m), (x, H * m)], closed=True, fill=tint(col, 0.45), color="ink", width=0.7)
            c.label((x + 0.62, H * m), f"{m}", pos="above", gap=2, tick=True)
            c.label((x + 0.62, 0), name, pos="below", gap=4, tick=True)
        c.text((x0 + 2.7, 6.1), f"{n} and {n} mmol, {v} mL", pos="center")
        c.label((x0 + 2.7, 5.35), f"\\mathrm{{pH}}\\ {'4.28' if k < 2 else '1.7'}", pos="center")
    c.view(-0.1, 19.3, -0.95, 6.4)
