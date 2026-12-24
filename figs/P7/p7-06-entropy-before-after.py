"""P7, Chapter 6, fig:ent-entropy-before-after. The entropies of the partners as two bars."""

from _p7 import STRUT, page
from _p7_06 import bar, table

from chb.figlib import FULL, figure, tint

GAS, SALT = table("H2(g)", "S") / 2, table("AgCl(cr)", "S")
METAL, IONS = table("Ag(cr)", "S"), table("Cl-(aq)", "S")
assert [round(v, 1) for v in (GAS, SALT, METAL, IONS)] == [65.3, 96.2, 42.6, 56.5]
X0, K = 1.6, 0.068


@figure("p7-06-entropy-before-after", size=(FULL, 2.0), kind="graph",
        alt="Two horizontal bars. Before the reaction: half a mole of hydrogen with 65.3 and silver chloride with 96.2, together 161.5 joules for each kelvin and mole. After it: silver with 42.6 and "
            "the two ions with 56.5, together 99.0.")
def bars(c):
    page(c, FULL, 2.0)
    for y, words, parts in ((3.2, "before", ((GAS, "½ mol of hydrogen", 0.6), (SALT, "silver chloride", 0.88))), (1.3, "after", ((METAL, "silver", 0.88), (IONS, "both ions", 0.6)))):
        c.text((0.75, y + 0.45), STRUT + words)
        x = X0
        for v, name, k in parts:
            bar(c, x, y, x + K * v, y + 0.95, "ink", tint("accent" if k < 0.8 else "ink", k + 0.05))
            c.text((x + K * v / 2, y + 0.68), STRUT + name)
            c.text((x + K * v / 2, y + 0.25), STRUT + f"{v:.1f}")
            x += K * v
        if words == "after":
            c.arrow((X0 + K * (GAS + SALT), y + 0.45), (x + 0.08, y + 0.45), width=1.1, color="accent")
            c.text(((x + X0 + K * (GAS + SALT)) / 2, y + 0.75), STRUT + "−62.5", color="accent")
            c.segment((X0 + K * (GAS + SALT), y - 0.1), (X0 + K * (GAS + SALT), 3.2), width=0.6, dash="dotted", color="muted")
    c.text((6.7, 0.55), STRUT + "entropy in J/(K mol), for one mole of electrons", color="mutedtext")
