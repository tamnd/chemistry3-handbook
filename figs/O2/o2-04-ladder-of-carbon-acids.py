"""O2, Chapter 4, fig:gri-carbon-acids. Five acids on one ladder of pKa."""

from _o2 import page, tint
from _o2_04 import GREY, say
from _o2_numbers import PKA

from chb.figlib import FULL, figure

H = 3.2
STEPS = ((56.0, r"\mathrm{CH_4}", "methane", "about 56", 0.0), (35.0, r"\mathrm{NH_3}", "ammonia", "35", 0.0), (19.3, r"\mathrm{(CH_3)_2C{=}O}", "acetone", "19.3", 0.35),
         (15.93, r"\mathrm{C_2H_5OH}", "ethanol", "15.93", 0.0), (14.0, r"\mathrm{H_2O}", "water", "14.00", -0.38))


@figure("o2-04-ladder-of-carbon-acids", size=(FULL, H), kind="graph",
        alt="A ladder with an axis of pKa from 10 to 65. The steps are methane at about 56, ammonia at 35, acetone at 19.3, ethanol at 15.93 and water at 14.00. An arrow from the step of methane "
            "leads down past all others with the words: takes a proton from each of them.")
def ladder(c):
    page(c, FULL, H)
    at = lambda v: 0.6 + (v - 10) * 0.133                    # noqa: E731
    c.arrow((1.5, 0.4), (1.5, 7.9), color=GREY, width=1.0)
    c.label((0.62, 7.6), r"\mathrm{p}K_\mathrm{a}", pos="center")
    for v in range(10, 61, 10):
        c.segment((1.38, at(v)), (1.62, at(v)), color=GREY, width=0.9)
        c.label((1.25, at(v)), str(v), pos="left", gap=1)
    for v, formula, name, words, shift in STEPS:
        y = at(v)
        colour = "#0F6868" if v < 16 or v == 35 else "#BE123C"
        c.segment((2.2, y), (4.2, y), color=colour, width=2.4)
        c.segment((4.25, y), (4.75, y + shift), color=GREY, width=0.7)
        c.label((5.75, y + shift), formula, pos="center", color=colour)
        say(c, 7.0, y + shift, name, pos="right")
        say(c, 9.95, y + shift, words, pos="left")
    c.arrow((10.7, at(54)), (10.7, at(14)), color="#BE123C", width=1.6)
    say(c, 10.95, at(47), "its base takes", "mutedtext", "right")
    say(c, 10.95, at(47) - 0.45, "a proton from", "mutedtext", "right")
    say(c, 10.95, at(47) - 0.9, "each of them", "mutedtext", "right")
