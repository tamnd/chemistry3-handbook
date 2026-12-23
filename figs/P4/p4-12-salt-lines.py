"""P4, Chapter 12, fig:cro-salt-lines. The logarithm of k/k0 against sqrt(I)/(1 + sqrt(I)) for five products of charges."""

from _p4_12 import FULL, GREY, MINUS, PLUS, frame, math, page, salt, salted

from chb.figlib import figure

END = 0.24


@figure("p4-12-salt-lines", size=(FULL, 3.3), kind="graph",
        alt="Five straight lines from one point. The lines for the products plus 4 and plus 2 rise, the line for zero is flat, and the lines for minus 2 and "
            "minus 4 fall. The upper axis has the ionic strength from 0 to 0.1 moles per litre.")
def fan(c):
    page(c, FULL, 3.3)
    f = frame(c, (0, 0.25), (-1.2, 1.2), (1.9, 1.1, 11.6, 6.6))
    f.axes(r"\frac{\sqrt{I}}{1+\sqrt{I}}", r"\lg(k/k_0)", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25), yticks=(-1, -0.5, 0, 0.5, 1),
           yticklabels=["-1", "-0.5", "0", "0.5", "1"])
    for z, name in ((4, "+4"), (2, "+2"), (0, "0"), (-2, "-2"), (-4, "-4")):
        colour = PLUS if z > 0 else MINUS if z < 0 else GREY
        f.curve(((0, END), (0, 1.02 * z * END)), color=colour, width=2.0)
        c.label(tuple(f(END, 1.02 * z * END) + (0.25, 0)), name, pos="right", gap=0, color=colour)
    assert abs(math.log10(salted(4, 0.1)) - 1.02 * 4 * salt(0.1)) < 1e-12 and abs(salt(0.1) - 0.24) < 0.001
    top = f(0, 1.2)[1] + 0.65
    c.segment((f(0, 0)[0], top), (f(0.25, 0)[0], top), color="muted", width=0.9)
    for i in (0, 0.001, 0.01, 0.03, 0.1):
        x = f(salt(i), 0)[0]
        c.segment((x, top), (x, top + 0.12), color="muted", width=0.9)
        c.label((x, top + 0.12), f"{i:g}", pos="above", gap=2, size="footnotesize")
    c.label((f(0.25, 0)[0] + 0.15, top + 0.25), r"I,\ \mathrm{mol/L}", pos="right", gap=0, size="footnotesize")
    c.label((12.55, 5.35), r"z_\mathrm{A}z_\mathrm{B}", pos="center")
