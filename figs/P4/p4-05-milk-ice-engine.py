"""P4, Chapter 5, fig:war-milk-fever-oven. Three steps on the scale of temperature and their factors for 50 and 100 kJ/mol."""

from _p4_05 import COLD, FULL, READY, USED, WARM, bar, factor, math, page, text

from chb.figlib import figure

H = 2.8
CASES = (("milk", 5, 25, "from the fridge to the table"), ("fever", 37, 40, "three degrees more"), ("oven", 200, 210, "ten degrees more"))
SHOW = [(factor(50, a, b), factor(100, a, b)) for _, a, b, _ in CASES]
assert [f"{v:.2f}" for r in SHOW[1:] for v in r] == ["1.20", "1.45", "1.30", "1.69"] and [f"{v:.2g}" for v in SHOW[0]] == ["4.3", "18"]


@figure("p4-05-milk-ice-engine", size=(FULL, H), kind="graph",
        alt="Three groups of two bars on a logarithmic height. Milk from 5 to 25 degrees: 4.3 times for 50 kilojoules per mole and 18 times for 100. Fever from 37 to 40 "
            "degrees: 1.20 and 1.45. Oven from 200 to 210 degrees: 1.30 and 1.69.")
def three(c):
    page(c, FULL, H)
    y0, k = 1.75, 3.2 / math.log(18)
    for i, ((name, a, b, what), (u, v)) in enumerate(zip(CASES, SHOW, strict=True)):
        x = 2.25 + 4.48 * i
        text(c, x, 6.55, name)
        text(c, x, 6.08, what, "muted", size="footnotesize")
        for dx, r, col, e in ((-0.8, u, USED, 50), (0.8, v, READY, 100)):
            bar(c, x + dx, y0, 1.2, k * math.log(r), col)
            text(c, x + dx, y0 + k * math.log(r), f"{r:.2g}" if r > 2 else f"{r:.2f}", col, "above", gap=3)
            text(c, x + dx, y0 - 0.27, f"{e} kJ/mol", col, size="footnotesize")
        c.segment((x - 1.8, y0), (x + 1.8, y0), width=0.8)
        text(c, x - 0.9, 0.55, f"{a}\\,°C", COLD if i == 0 else WARM)
        c.arrow((x - 0.35, 0.55), (x + 0.35, 0.55), color="muted")
        text(c, x + 0.9, 0.55, f"{b}\\,°C", WARM)
        if i:
            c.segment((x - 2.24, 0.4), (x - 2.24, 6.6), color="light", width=0.8)
