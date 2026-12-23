"""A1, Chapter 6, fig:act-lie. A page of a notebook with one wrong line."""

from _a1_06 import STRUT, W, davies, page

from chb.figlib import FULL, figure

assert f"{davies(2, 0.030):.3f} {davies(2, 0.060):.3f}" == "0.522 0.433"


@figure("a1-06-problem-lie-six", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A page of a notebook. Magnesium 0.010, chloride 0.020, sodium 0.020 and sulfate 0.010 mol/L, with their charges. The charges balance: 0.040 and 0.040. The ionic strength is half of the sum of "
            "0.010, 0.020, 0.020 and 0.010, 0.030 mol/L. The coefficient of magnesium is 0.522.")
def lie(c):
    page(c, FULL, 2.3)
    c.polygon([(1.2, 0.15), (W - 1.2, 0.15), (W - 1.2, 5.7), (1.2, 5.7)], fill="#FFFDF5", color="muted", width=0.9)
    c.segment((2.0, 0.15), (2.0, 5.7), color="#E8A0A8", width=0.8)
    for k in range(7):
        c.segment((1.2, 0.72 + 0.72 * k), (W - 1.2, 0.72 + 0.72 * k), color="#D6E2EE", width=0.6)
    y = lambda k: 5.3 - 0.72 * k
    for k, (a, b, d) in enumerate((("ion", "mol/L", "charge"), (r"$\mathrm{Mg^{2+}}$", "0.010", r"$+2$"), (r"$\mathrm{Cl^-}$", "0.020", r"$-1$"))):
        for x, w in ((2.3, a), (3.75, b), (5.2, d)):
            c.text((x, y(k)), w, pos="right", gap=0)
    for k, (a, b, d) in enumerate((("ion", "mol/L", "charge"), (r"$\mathrm{Na^+}$", "0.020", r"$+1$"), (r"$\mathrm{SO_4^{2-}}$", "0.010", r"$-2$"))):
        for x, w in ((7.4, a), (8.85, b), (10.3, d)):
            c.text((x, y(k)), w, pos="right", gap=0)
    c.text((2.3, y(3)), STRUT + r"charges: plus $0.040$, minus $0.040$. They balance.", pos="right", gap=0)
    c.text((2.3, y(4)), r"$I = \frac{1}{2}(0.010 + 0.020 + 0.020 + 0.010) = 0.030$ mol/L", pos="right", gap=0)
    c.text((2.3, y(5)), STRUT + r"Davies for $\mathrm{Mg^{2+}}$: $\gamma = 0.522$", pos="right", gap=0)
    c.text((2.3, y(6)), STRUT + r"so I divide by $0.522$", pos="right", gap=0)
