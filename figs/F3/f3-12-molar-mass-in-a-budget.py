"""F3, Chapter 12, fig:awt-molar-mass-in-a-budget. The four lines of the budget of ex:awt-titration, as shares of the sum of squares."""

from _f3_12 import HEAVY, KHP, LIGHT, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LINES = (("burette, 0.02 of 20.00 mL", 0.02 / 20.00), ("purity, 0.0005 of 0.9995", 0.0005 / 0.9995), ("weighing, 0.2 of 408.4 mg", 0.2 / 408.4),
         ("molar mass, 0.0047 of 204.2206", KHP[1] / KHP[0]))
TOTAL = sum(r * r for _, r in LINES)
SHARES = [100 * r * r / TOTAL for _, r in LINES]
assert [f"{s:.0f}" for s in SHARES[:3]] == ["67", "17", "16"] and f"{SHARES[3]:.2f}" == "0.04" and f"{TOTAL ** 0.5:.1e}" == "1.2e-03"
assert f"{408.4 * 0.9995 / (KHP[0] * 20.00):.5f}" == "0.09994" and f"{0.09994 * TOTAL ** 0.5:.5f}" == "0.00012"


@figure("f3-12-molar-mass-in-a-budget", size=(WIDE, 1.8), aspect="auto", kind="graph",
        alt="Four horizontal bars, the shares of the sum of squares. Burette 67 percent, purity 17 percent, weighing 16 percent. The "
            "bar of the molar mass has 0.04 percent and is too thin to be seen.")
def molar_mass_in_a_budget(c):
    f = ph.Frame(c, (-62, 82), (0, 4))
    c.path([f(0, 0), f(0, 4)], width=0.8)
    for k, ((name, _), s) in enumerate(zip(LINES, SHARES, strict=True)):
        y, colour = 3.5 - k, HEAVY if k == 3 else LIGHT
        c.polygon([f(0, y - 0.28), f(s, y - 0.28), f(s, y + 0.28), f(0, y + 0.28)], fill=tint(colour, 0.45), color=colour, width=0.6)
        c.text(f(-2, y), name, pos="left", gap=0, size="footnotesize")
        c.text(f(s + 1.5, y), f"{s:.2f}\\%" if k == 3 else f"{s:.0f}\\%", pos="right", gap=0, color=colour)
