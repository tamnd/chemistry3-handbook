"""P2, Chapter 3, fig:hea-methane-ladder. Methane burns, with the elements as the station in the middle, to scale."""

from _p2_03 import HEAT_IN, HEAT_OUT, dh, hf, step

from chb.figlib import WIDE, figure

UNIT = 150.0             # kJ/mol for one centimetre of the drawing
START = hf("CH4(g)")
END = hf("CO2(g)") + 2 * hf("H2O(l)")
BURN = dh({"CH4(g)": 1, "O2(g)": 2}, {"CO2(g)": 1, "H2O(l)": 2})
assert (START, round(END, 2), round(BURN, 2)) == (-74.81, -965.17, -890.36)
CARBON = hf("CO2(g)")


@figure("p2-03-methane-ladder", size=(WIDE, 3.4), kind="energy-profile",
        alt="A ladder of enthalpy, to scale. The elements graphite, 2 H2 and 2 O2 stand on top at zero. Methane with 2 O2 is a "
            "little lower, at minus 74.81. Carbon dioxide with 2 liquid water is far below, at minus 965.17. An arrow up by 74.81 "
            "leads from methane to the elements. Two arrows lead down from the elements, by 393.51 for carbon dioxide and by "
            "571.66 for two waters. A long arrow leads straight down from methane by 890.36.")
def methane_ladder(c):
    top, start, end = 0.0, START / UNIT, END / UNIT
    step(c, 3.4, 10.4, top, r"\mathrm{C(graphite) + 2\,H_2(g) + 2\,O_2(g)}")
    step(c, 0, 5.4, start, r"\mathrm{CH_4(g) + 2\,O_2(g)}", pos="below")
    step(c, 0, 10.4, end, r"\mathrm{CO_2(g) + 2\,H_2O(l)}", pos="below")
    c.arrow((4.4, start), (4.4, top), color=HEAT_IN, width=1.2)
    c.label((4.55, (top + start) / 2), r"+74.81", pos="right", color=HEAT_IN, gap=1)
    mid = CARBON / UNIT
    for y0, y1, value, words in ((top, mid, -393.51, "carbon burns"), (mid, end, -571.66, "hydrogen burns")):
        c.arrow((7.6, y0), (7.6, y1), color=HEAT_OUT, width=1.2)
        c.label((7.75, (y0 + y1) / 2 + 0.2), f"{value:.2f}", pos="right", color=HEAT_OUT, gap=1)
        c.text((7.75, (y0 + y1) / 2 - 0.25), words, pos="right", gap=1)
    c.segment((7.3, mid), (7.9, mid), width=0.6, color="muted")
    c.arrow((0.7, start), (0.7, end), color=HEAT_OUT, width=1.6)
    c.label((0.85, (start + end) / 2), f"{BURN:.2f}", pos="right", color=HEAT_OUT, gap=1)
    c.arrow((-0.5, end), (-0.5, top + 0.5), width=0.9)
    c.label((-0.5, top + 0.5), r"H\ (\mathrm{kJ/mol})", pos="above")
