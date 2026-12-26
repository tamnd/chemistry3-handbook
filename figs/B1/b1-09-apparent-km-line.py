"""B1, Chapter 9, fig:inh-line. The apparent K_M of invertase against the amount of a product, with the constants of 1913."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import FRUCTOSE, GLUCOSE, dot, line, plain, say
from _b1_09 import KI_1913, KM_1913
from chb.figlib import FULL, figure


@figure("b1-09-apparent-km-line", size=(FULL, 2.9), kind="graph",
        alt="The apparent K M in mmol/L against the amount of a product in mmol/L. Two straight lines start at 16.7. The one for fructose reaches the dashed line at 33.4 above 58.8, the one for glucose above 91.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.35, 1.35, 9.3, 5.0, (0, 120), (0, 55), (0, 20, 40, 60, 80, 100, 120), (0, 10, 20, 30, 40, 50), "product added, in mmol/L", r"apparent $K_\mathrm{M}$ in mmol/L", fx=plain, fy=plain)
    c.segment(at(0, 2 * KM_1913), at(120, 2 * KM_1913), color="muted", width=0.9, dash="dashed")
    say(c, (at(0, 0)[0] + 0.12, at(0, 2 * KM_1913)[1]), r"twice $K_\mathrm{M}$", 40, "mutedtext", gap=3)
    for name, ink, dash in (("fructose", FRUCTOSE, "solid"), ("glucose", GLUCOSE, "dashed")):
        ki = KI_1913[name]
        line(c, at, lambda i, k=ki: KM_1913 * (1 + i / k), 0, 120, ink, 2.2, dash, n=2)
        c.segment(at(ki, 2 * KM_1913), at(ki, 0), color=ink, width=0.9, dash="dashed")
        dot(c, at(ki, 2 * KM_1913), ink, 0.11)
        say(c, (at(120, 0)[0] + 0.15, at(0, KM_1913 * (1 + 120 / ki))[1]), name, "right", ink)
        say(c, (at(ki, 0)[0] + 0.08, at(0, 5)[1]), f"{ki:g}", "right", ink, gap=2)
    dot(c, at(0, KM_1913), "ink", 0.1)
    say(c, at(0, KM_1913), "16.7", 300, "ink", gap=6)
