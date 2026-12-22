"""F3, Chapter 5, fig:bud-vinegar-budget. The titration of P2, Chapter 2, and three offers."""

from _f3_05 import MEAN, READ, SPREAD, bar, total

from chb.figlib import FULL, figure

LINES = {"burette": 0.24, "pipette": 0.24, "vinegar": 0.20, "flask": 0.10, "sodium hydroxide": 0.50}
OFFERS = (("today", {}, "0.64"), ("better burette", {"burette": 0.12}, "0.61"), ("better flask", {"flask": 0.05}, "0.64"),
          ("sodium hydroxide to 0.2" + r"\%", {"sodium hydroxide": 0.20}, "0.45"))
assert f"{100 * 0.5 ** 2 / total(LINES.values()) ** 2:.0f}" == "60"


@figure("f3-05-vinegar-budget", size=(FULL * 0.95, 1.9), kind="graph",
        alt="Left, five bars: burette 0.24 percent, pipette 0.24, vinegar 0.20, flask 0.10, sodium hydroxide 0.50. Right, four bars for the "
            "total: today 0.64, with a better burette 0.61, with a better flask 0.64, with sodium hydroxide known to 0.2 percent 0.45.")
def vinegar_budget(c):
    unit = 9.0
    c.text((0, 1.0), "the lines", pos="right", gap=0)
    for i, (name, u) in enumerate(LINES.items()):
        colour = MEAN if name == "sodium hydroxide" else READ
        bar(c, 0, -i, u * unit, 0.6, colour)
        c.text((-0.2, -i), name, pos="left", gap=0)
        c.text((u * unit + 0.2, -i), f"{u:.2f}" + r"\%", pos="right", gap=0, color=colour)
    x = 14.6
    c.text((x, 1.0), "the total", pos="right", gap=0)
    for i, (name, new, words) in enumerate(OFFERS):
        u = total({**LINES, **new}.values())
        assert f"{u:.2f}" == words, name
        bar(c, x, -i, u * unit, 0.6, SPREAD, True)
        c.text((x - 0.2, -i), name, pos="left", gap=0)
        c.text((x + u * unit + 0.2, -i), words + r"\%", pos="right", gap=0, color=SPREAD)
