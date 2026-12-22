"""P1, Chapter 14, fig:sti-hydrides-boiling. The hydrides of four groups, with a line through the three heavier ones of each."""

from _p1_14 import COLD, GROUPS, GUESS, HOT, PULL, celsius, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STYLE = {"14": "muted", "15": COLD, "16": PULL, "17": HOT}
FORMULA = {"14": ("CH_4", "SiH_4", "GeH_4", "SnH_4"), "15": ("NH_3", "PH_3", "AsH_3", "SbH_3"),
           "16": ("H_2O", "H_2S", "H_2Se", "H_2Te"), "17": ("HF", "HCl", "HBr", "HI")}


@figure("p1-14-hydrides-boiling", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A graph of boiling points against the period, 2 to 5, for the hydrides of groups 14 to 17. The three heavier "
            "ones of each group lie near a rising line. The lines foretell about minus 143, minus 127, minus 93 and minus "
            "112 degrees Celsius for the lightest ones. Methane is at minus 161, near its line. Ammonia, hydrogen fluoride "
            "and water lie far above, at minus 33, 20 and 100.")
def hydrides_boiling(c):
    f = ph.Frame(c, (1.5, 5.75), (-180, 130))
    f.axes(r"\mathrm{period}", r"t_\mathrm{b}", "", "°C", xticks=(2, 3, 4, 5), yticks=(-150, -100, -50, 0, 50, 100), grid=False)
    c.path([f(1.5, 0), f(4.88, 0)], color="muted", width=0.6)
    for (group, names), guess in zip(GROUPS, GUESS, strict=True):
        colour, (mean, step) = STYLE[group], ruler(names)
        assert abs(mean - 2 * step - guess) < 0.06
        c.path([f(2, guess), f(5, mean + step)], color=colour, width=1.0, dash="dashed")
        f.point(2, guess, color=colour, hollow=True)
        for n, name in enumerate(names):
            f.point(n + 2, celsius(name), color=colour)
        c.label(f(2, celsius(names[0])), rf"\mathrm{{{FORMULA[group][0]}}}", pos="left", color=colour, gap=5)
        c.label(f(5, celsius(names[3])), rf"\mathrm{{{FORMULA[group][3]}}}", pos="right", color=colour, gap=5)
    c.arrow(f(2.12, GUESS[2] + 3), f(2.12, 99), color=PULL, width=1.2)
    c.text(f(2.12, 45), "193 degrees", pos="right", color=PULL, gap=5)
    c.text(f(2.35, -170), "hollow: what the line foretells", pos="right", size="footnotesize", color="muted")
