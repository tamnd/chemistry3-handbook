"""O2, Chapter 4, fig:gri-pays. Three levels of the reaction of the ylide with three methyl groups on
phosphorus and methanal, from data/O2/calculated-gri. No pass is calculated, so none is drawn."""

from _o2 import IN, OUT, page
from _o2_04 import say
from _o2_04_data import change, tens

from chb.figlib import FULL, figure

H = 3.3
LONG = 0.0195                                 # cm for each kJ/mol
START = ("methylidenetrimethylphosphorane", "methanal")
RING = change(START, ("ring-of-four-methyl",))
END = change(START, ("trimethylphosphine-oxide", "ethene"))


@figure("o2-04-phosphorus-takes-oxygen", size=(FULL, H), kind="energy-profile",
        alt=f"Three levels that go down like stairs. Methanal and an ylide with three methyl groups on phosphorus at zero, the ring of four {tens(RING)} kilojoules per mole lower, and ethene with the oxide of phosphorus "
            f"{tens(END)} kilojoules per mole below the start. Dashed lines join the levels.")
def pays(c):
    page(c, FULL, H)
    top = 6.0
    c.arrow((0.35, 0.5), (0.35, 8.0), color="ink", width=0.9)
    c.label((0.5, 7.9), "E", pos="right", gap=1)
    levels = ((1.1, 4.3, top, "ink"), (5.4, 8.2, top + LONG * RING, OUT), (9.6, 12.7, top + LONG * END, IN))
    for a, b, y, colour in levels:
        c.segment((a, y), (b, y), color=colour, width=2.0)
    for p, q in zip(levels, levels[1:]):
        c.segment((p[1], p[2]), (q[0], q[2]), color="muted", width=0.8, dash="dashed")
    c.label((2.7, top + 0.4), r"\mathrm{H_2C{=}O + H_2C{=}P(CH_3)_3}", pos="center")
    say(c, 2.7, top - 0.35, "start", "mutedtext")
    c.label((6.8, levels[1][2] + 0.4), r"\mathrm{ring\ of\ four}", pos="center")
    say(c, 6.8, levels[1][2] - 0.35, f"{tens(RING)} kJ/mol lower", OUT)
    c.label((11.15, levels[2][2] + 0.4), r"\mathrm{H_2C{=}CH_2 + O{=}P(CH_3)_3}", pos="center")
    say(c, 11.15, levels[2][2] - 0.35, f"{tens(END)} kJ/mol lower", IN)
