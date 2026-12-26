"""O3, Chapter 7, fig:ham-charge-builds. The start and the pass for two esters, drawn from their rate constants at 303 K."""

import numpy as np
from _o3_07 import FULL, GREY, POINT, PULL, RICH, figure, page, ring, say
from _o3_numbers import ESTERS, height

LOW = {g: height(ESTERS[g][1] * 1e-5, 303.15) for g in ("H", "NO2")}
assert abs(LOW["H"] - LOW["NO2"] - 11.7) < 0.05 and round(LOW["H"], 1) == 92.2 and round(LOW["NO2"], 1) == 80.5


@figure("o3-07-charge-builds-near-the-ring", size=(FULL, 3.2), aspect="auto", kind="energy-profile",
        alt="Two energy profiles from one start. The pass of the ester without a guest is 92.2 kJ/mol high, the pass of the ester with a "
            "nitro group in para is 80.5 kJ/mol high. Beside the passes stand the two molecules: the minus on the oxygen atom beside the "
            "ring, and in the second one the nitro group on the far side of the ring.")
def charge_builds(c):
    page(c, FULL, 3.2)
    y0, scale = 0.95, 0.062
    top = {g: y0 + scale * v for g, v in LOW.items()}
    c.segment((0.5, y0), (2.0, y0), color="ink", width=1.6)
    say(c, 1.75, y0 - 0.4, "ester and hydroxide")
    xs = np.linspace(2.0, 6.2, 80)
    for g, colour in (("H", POINT), ("NO2", PULL)):
        t = (xs - 2.0) / 2.9
        ys = y0 + (top[g] - y0) * np.where(t < 1, np.sin(np.clip(t, 0, 1) * np.pi / 2) ** 2, 1 - 0.55 * np.sin(np.clip(t - 1, 0, 1) * np.pi / 2) ** 2)
        c.path([(float(a), float(b)) for a, b in zip(xs, ys, strict=True)], color=colour, width=1.6, smooth=True)
    c.arrow((3.3, y0), (3.3, top["H"]), color=GREY, width=0.8, both=True)
    c.segment((3.15, top["H"]), (4.9, top["H"]), color=GREY, width=0.6, dash="dashed")
    say(c, 3.2, y0 + 3.0, "92.2", GREY, "left")
    c.arrow((6.7, top["NO2"]), (6.7, top["H"]), color="accent", width=1.0, both=True)
    c.segment((4.9, top["H"]), (6.9, top["H"]), color=GREY, width=0.6, dash="dashed")
    c.segment((4.9, top["NO2"]), (6.9, top["NO2"]), color=GREY, width=0.6, dash="dashed")
    say(c, 6.85, (top["H"] + top["NO2"]) / 2, "11.7 kJ/mol", "accent", "right")
    c.arrow((4.9, y0), (4.9, top["NO2"]), color=PULL, width=0.8, both=True)
    say(c, 5.0, y0 + 1.6, "80.5 kJ/mol", PULL, "right")
    ring(c, "pass", 9.3, 6.35, bond=0.55, colours={8: RICH})
    ring(c, "pass", 7.75, 2.6, para="NO2", bond=0.53, colours={8: RICH, 24: PULL})
    say(c, 9.0, 7.5, "without a guest", pos="right")
    say(c, 9.0, 1.05, r"with \textit{p}-$\mathrm{NO_2}$", PULL, "right")
