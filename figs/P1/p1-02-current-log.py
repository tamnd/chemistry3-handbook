"""P1, Chapter 2, fig:mol-current-log. Twenty simulated readings of a current, and the charge as twenty rectangles."""

from _p1_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOG = ph.read_table("sims/P1/battery-mole/out/current.csv")


@figure("p1-02-current-log", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph of the current in milliampere against the time from 0 to 600 seconds, simulated. Twenty readings "
            "fall slowly from about 62 to 58. Under each one is a bar, 30 seconds wide, that starts at zero. One bar is "
            "darker, with its width of 30 s and its height of 60.3 mA.")
def current_log(c):
    f = ph.Frame(c, (0, 600), (0, 75))
    f.axes("t", "I", "s", "mA", xticks=range(0, 601, 60), yticks=range(0, 76, 15), grid=False, over=(16, 4))
    ts, amps = LOG["t_s"], LOG["simulated_reading_mA"]
    for k, (t, i) in enumerate(zip(ts, amps, strict=True)):
        c.polygon([(t - 15, 0), (t + 15, 0), (t + 15, i), (t - 15, i)], fill=tint(MARK, 0.5 if k == 5 else 0.85),
                  width=0.5, color=MARK)
        c.point((t, i), color="ink", r=1.7)
    t, i = ts[5], amps[5]
    c.segment((t, i * 0.4), (t + 60, i * 0.4), color="ink", width=0.7)
    c.polygon([(t + 60, i * 0.3), (t + 335, i * 0.3), (t + 335, i * 0.5), (t + 60, i * 0.5)], fill="white", width=0.6)
    c.label((t + 197, i * 0.4), f"{i / 1000:.4f}\\ \\mathrm{{A}} \\times 30\\ \\mathrm{{s}} = {i * 0.03:.2f}\\ \\mathrm{{C}}",
            pos="center")
