"""B1, Chapter 9, fig:inh-runs. Three tubes of 1913: sucrose alone, with glucose, with fructose."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import FRUCTOSE, GLUCOSE, plain, say
from _b1_09 import RUNS_1913
from chb.figlib import FULL, figure


@figure("b1-09-runs-with-brakes", size=(FULL, 3.0), kind="graph",
        alt="The change of the angle of the light against time for three tubes, measured at half a minute, 10, 20 and 30 minutes. The tube with sucrose alone rises to 1.02 degrees. The two tubes with glucose and with fructose "
            "stay below it from the first sample on and end together at 0.81 and 0.80 degrees.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.35, 1.35, 8.6, 5.4, (0, 32), (0, 1.1), (0, 10, 20, 30), (0, 0.25, 0.5, 0.75, 1), "time in minutes", "change of the angle in degrees", fx=plain, fy=plain)
    for k, ink, dash in ((1, "ink", "solid"), (2, GLUCOSE, "solid"), (3, FRUCTOSE, "dashed")):
        c.path([at(q[0], q[k]) for q in RUNS_1913], color=ink, width=1.6, dash=dash)
        for q in RUNS_1913:
            x, y = at(q[0], q[k])
            if k == 1:
                c.circle((x, y), 0.1, n=28, fill=ink, color="white", width=0.5)
            elif k == 2:
                c.polygon([(x - 0.12, y - 0.12), (x + 0.12, y - 0.12), (x + 0.12, y + 0.12), (x - 0.12, y + 0.12)], fill="white", color=ink, width=1.4)
            else:
                c.polygon([(x - 0.12, y - 0.08), (x + 0.12, y - 0.08), (x, y + 0.13)], fill=ink, color="white", width=0.4)
    x = at(30, 0)[0] + 0.25
    say(c, (x, at(0, 1.019)[1]), "sucrose, nothing else", "right")
    say(c, (x, at(0, 0.835)[1]), "with glucose (squares)", "right", GLUCOSE)
    say(c, (x, at(0, 0.745)[1]), "with fructose (triangles)", "right", FRUCTOSE)
    assert all(q[1] > max(q[2], q[3]) for q in RUNS_1913)
