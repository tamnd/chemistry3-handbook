"""O3, Chapter 5, fig:hid-same-bend-twice. Two models and one curve."""

from _o3 import MODELS, tint
from _o3_05 import K, STEP, bend, graph, model, page, tag

from chb.figlib import FULL, figure


@figure("o3-05-same-bend-twice", size=(FULL, 2.15), kind="graph",
        alt="One bent curve drawn twice, as a full line for model A and as dashes for model B. The two lie on each other everywhere.")
def views(c):
    page(c, FULL, 2.15)
    f = graph(c, (1.4, 1.3, 9.2, 4.45), (0, 0.30), (0, 2.0), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$",
              (0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30), (0, 0.5, 1.0, 1.5, 2.0), ["0", "0.05", "0.10", "0.15", "0.20", "0.25", "0.30"],
              ["0", "0.5", "1.0", "1.5", "2.0"])
    f.curve(bend, 0, 0.30, color=tint(MODELS["A"], 0.45), width=4.2)
    f.curve(lambda b: STEP * b / (1 + K * b), 0, 0.30, color=MODELS["B"], width=1.5, dash="dashed")
    for y, t, width, dash, ink in ((4.3, "A", 4.2, "solid", tint(MODELS["A"], 0.45)), (2.25, "B", 1.5, "dashed", MODELS["B"])):
        tag(c, t, 9.95, y)
        c.segment((10.35, y), (11.35, y), color=ink, width=width, dash=dash)
    c.text((9.65, 3.42), r"$\displaystyle \frac{kK[\mathrm{B}]}{1 + K[\mathrm{B}]}$", pos="right", gap=0)
    c.text((9.65, 1.37), r"$\displaystyle \frac{k_2[\mathrm{B}]}{1 + K[\mathrm{B}]}$", pos="right", gap=0)
    model(c, 13.3, 0.25)
