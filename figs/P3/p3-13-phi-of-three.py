"""P3, Chapter 13, fig:sqz-phi-of-three. The fugacity coefficients of the three gases in the mixture at balance."""

from _p3_13 import AMMO, ATM, FEED, HOT, HYDRO, NITRO, dot, page, ph, phis, settle, words

from chb.figlib import FULL, figure

COLOURS = "real"
def coefficients(p):
    return phis(settle(*FEED, HOT, p * ATM, True), FEED, p * ATM, HOT)


PS = [1] + [7.5 * k for k in range(1, 41)]
ROWS = [coefficients(p) for p in PS]
AT = coefficients(100)
assert [round(AT[g], 3) for g in ("N2", "H2", "NH3")] == [1.036, 1.023, 0.994]


@figure("p3-13-phi-of-three", size=(FULL, 3.1), kind="graph",
        alt="Three curves against the pressure from 0 to 300 atmospheres at 450 degrees Celsius. All start at 1. Nitrogen "
            "rises to 1.13, hydrogen to 1.08, ammonia falls to 0.97. At 100 atmospheres the values are 1.036, 1.023 and "
            "0.994.")
def phi_of_three(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 300), (0.94, 1.14), box=(1.7, 1.05, 10.6, 6.9))
    f.axes("p", "\\phi", "atm", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0.95, 1.0, 1.05, 1.10))
    c.segment(f(0, 1), f(300, 1), width=0.8)
    c.segment(f(100, 0.94), f(100, 1.14), color="muted", width=0.8, dash="dashed")
    for g, tex_name, colour, pos, dy in (("N2", "N_2", NITRO, "above left", 4), ("H2", "H_2", HYDRO, "below right", 4), ("NH3", "NH_3", AMMO, "below right", 5)):
        f.curve((PS, [r[g] for r in ROWS]), color=colour, width=1.9)
        c.text(f(300, ROWS[-1][g]), f"$\\mathrm{{{tex_name}}}$", pos="right", color=colour, gap=6)
        dot(c, f(100, AT[g]), colour)
        words(c, f(100, AT[g]), f"{AT[g]:.3f}", pos=pos, color=colour, gap=dy)
