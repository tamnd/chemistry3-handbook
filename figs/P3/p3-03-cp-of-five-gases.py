"""P3, Chapter 3, fig:tab-cp. The heat capacities of five gases from the tables of JANAF."""

from _p3_03 import CAR, GASES, HEAT, HYD, NIT, OX, page, physics, words

from chb.figlib import FULL, figure

GAS = (("CO2", r"$\mathrm{CO_2}$", CAR, "solid"), ("NH3", r"$\mathrm{NH_3}$", HEAT, "solid"), ("H2O", r"$\mathrm{H_2O}$, steam", OX, "dashed"),
       ("N2", r"$\mathrm{N_2}$", NIT, "solid"), ("H2", r"$\mathrm{H_2}$", HYD, "dashed"))


@figure("p3-03-cp-of-five-gases", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity against temperature from 298 to 1000 K. Hydrogen stays between 29 and 30, nitrogen climbs from 29 to 33, steam from 34 to 41, ammonia from "
            "36 to 56, and carbon dioxide from 37 to 54 J for one mole and one kelvin.")
def five(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (250, 1000), (25, 60), box=(1.1, 1.1, 11.2, 6.9))
    f.axes("", "", "", "", xticks=(300, 400, 500, 600, 700, 800, 900, 1000), yticks=(30, 40, 50, 60))
    for gas, name, col, dash in GAS:
        pts = [(T, cp) for T, cp, _, _ in GASES[gas] if T <= 1000]
        assert pts[-1][0] == 1000 and all(b[1] >= a[1] for a, b in zip(pts, pts[1:]))
        c.path([tuple(f(*p)) for p in pts], color=col, width=1.8, dash=dash)
        for p in pts:
            c.circle(tuple(f(*p)), 0.065, n=16, fill=col, color=None)
        e = f(*pts[-1])
        words(c, e[0] + 0.2, e[1] + {"CO2": -0.12, "NH3": 0.12}.get(gas, 0), name, col, pos="right")
    c.text((0.1, 7.3), r"$C_{p,\mathrm{m}}$ \strut in J/(mol K)", color="mutedtext", pos="right", gap=0)
    words(c, 6.2, 0.35, "temperature in K")
