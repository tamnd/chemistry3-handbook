"""O1, Chapter 5, fig:trn-a-values. What the upright place costs a group on a ring of six carbon atoms."""

from _o1_05r import COST, OUTWARD, UPRIGHT, formula, outward_share, page, ph, tint

from chb.figlib import WIDE, figure

H = 2.75
SHOWN = ("F", "Br", "Cl", "OCH3", "OH", "NH2", "CH3", "CH(CH3)2", "C(CH3)3")
assert all(n in COST for n in SHOWN) and [round(COST[n], 1) for n in ("F", "OH", "CH3", "C(CH3)3")] == [0.6, 3.6, 7.1, 20.5]
assert round(100 * outward_share(COST["OH"])) == 81


@figure("o1-05-a-value-bars", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Lying bars of the cost of the upright place in kilojoules per mole: F 0.6, Br 1.6, Cl 1.8, OCH3 2.5, OH 3.6, NH2 6.7, CH3 7.1, "
            "CH(CH3)2 9.2 and C(CH3)3 20.5.")
def a_values(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 24), (0, len(SHOWN)), box=(2.3, 1.2, 10.2, 6.75))
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=[], over=0.0)
    c.text((6.2, 0.4), "cost of the upright place in kJ/mol")
    for k, name in enumerate(SHOWN):
        y = len(SHOWN) - k - 0.5
        ink = UPRIGHT if COST[name] > 5 else OUTWARD
        c.polygon([f(0, y - 0.28), f(COST[name], y - 0.28), f(COST[name], y + 0.28), f(0, y + 0.28)], fill=tint(ink, 0.7), color=ink, width=0.9)
        c.text(f(COST[name], y) + (0.42, 0), f"{COST[name]:.1f}")
        c.text((1.25, f(0, y)[1]), formula(name))
