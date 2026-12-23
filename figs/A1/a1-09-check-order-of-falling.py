"""A1, Chapter 9, fig:grv-check-order. Three titrations with silver nitrate for the check: which halides are in the flasks?"""

from _a1_09 import STRUT, TITRANT, page, silver_curve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.6
V0 = 25.0
FLASKS = (("A", {"I": 1.0, "Cl": 2.0}), ("B", {"Cl": 2.5}), ("C", {"I": 0.8, "Br": 1.2, "Cl": 0.8}))     # in mmol
ENDS = {"A": (10, 30), "B": (25,), "C": (8, 20, 28)}


def ends(mix):
    out, v = [], 0.0
    for n in mix.values():
        v += n / 0.1
        out.append(round(v, 6))
    return tuple(out)


assert all(ends(m) == ENDS[k] for k, m in FLASKS)


@figure("a1-09-check-order-of-falling", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves of pAg against the volume. Curve A begins above 14 and has steps down at 10 and at 30 millilitres. Curve B begins at about 9 and has one step at 25 millilitres. Curve C begins above 14 and has steps at "
            "8, 20 and 28 millilitres.")
def three(c):
    page(c, FULL, H)
    for i, (name, mix) in enumerate(FLASKS):
        x0 = 0.75 + 4.3 * i
        f = ph.Frame(c, (0, 40), (0, 16), box=(x0, 1.1, x0 + 3.45, 5.5))
        f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 4, 8, 12, 16), grid=True)
        vs = sorted({0.3 + 0.1 * k for k in range(398)} | {e + 0.01 * k for e in ENDS[name] for k in range(-40, 41)})
        c.path([f(v, silver_curve(v, V0, 0.1, {k: n / V0 for k, n in mix.items()})) for v in vs], color=TITRANT, width=1.7)
        c.text((x0 + 1.72, 6.1), STRUT + f"\\textbf{{{name}}}")
    c.text((0.75, 6.1), STRUT + "pAg", color="mutedtext")
    c.text((6.9, 0.3), STRUT + "silver nitrate, 0.100 mol/L, in mL", color="mutedtext")
