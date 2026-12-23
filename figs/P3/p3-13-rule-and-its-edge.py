"""P3, Chapter 13, fig:sqz-rule-and-its-edge. Six disturbances, the short rule and the quotient."""

from _p3_13 import ATM, GOLD, HOT, K, LEAF, ROSE, grid, page, settle, words

from chb.figlib import FULL, figure

COLOURS = "real"
HEAT = K(HOT) / K(HOT + 50)
THIN = (settle(1, 3, 0, 0, HOT, 100 * ATM), 4)
TOTAL = 4 - 2 * THIN[0]
ARG1 = ((TOTAL + 1) / TOTAL) ** 2
NIT = 1.1 ** 2 * 6 / 7
assert (round(HEAT, 1), round(ARG1, 2), round(NIT, 2)) == (3.1, 1.67, 1.04)


@figure("p3-13-rule-and-its-edge", size=(FULL, 3.3), kind="drawing",
        alt="A table of six disturbances. For squeezing, heating and taking ammonia away the short rule and the quotient "
            "agree. For argon at constant volume the rule says more ammonia and nothing happens. For argon at constant "
            "pressure the rule is silent and ammonia breaks up. For nitrogen in excess at constant pressure the rule says "
            "more ammonia and there is less.")
def rule_and_its_edge(c):
    page(c, FULL, 3.3)
    rows = [
        ("squeeze to double the pressure", "more", "0.25", "more"),
        ("heat from 450 to 500 °C", "less", "3.1", "less"),
        ("take half of the ammonia out, fixed walls", "more", "0.25", "more"),
        ("argon in, fixed walls", "more?", "1", "the same"),
        ("argon in, constant pressure", "?", "1.67", "less"),
        ("nitrogen in, more than half there, constant pressure", "more", "1.04", "less"),
    ]
    ys = grid(c, 0.35, 7.9, (7.1, 1.9, 1.75, 2.0), rows, ("what is done", "short rule", "$Q_\\mathrm{r}/K$ after", "ammonia"), row=1.0,
              colours={1: GOLD, 3: LEAF}, align=["left", "center", "center", "center"])
    c.segment((0.35, (ys[2] + ys[3]) / 2), (13.1, (ys[2] + ys[3]) / 2), color=ROSE, width=1.2, dash="dashed")
    words(c, (13.1, 0.55), "short rule in trouble under the dashed line", pos="left", color=ROSE, gap=0)
