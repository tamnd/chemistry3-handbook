"""P1, Chapter 2, fig:mol-volume-against-time. The gas in the tube minute by minute, simulated, with and without a wait."""

from _p1_02 import EURO1, EURO2

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FILL = ph.read_table("sims/P1/battery-mole/out/fill.csv")


@figure("p1-02-volume-against-time", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the volume of gas in millilitres against the time in minutes, simulated. A dashed line for no "
            "loss reaches 4.8 mL after 10 minutes. The curve of a run after a wait of 5 minutes ends a little below it, "
            "at 4.6 mL. The curve of a run with no wait is lower from the start and ends at 4.3 mL.")
def volume_against_time(c):
    f = ph.Frame(c, (0, 10), (0, 5))
    f.axes("t", "V", "min", "mL", xticks=range(0, 11), yticks=range(0, 6), over=(0.25, 0.25))
    ts = [t / 60 for t in FILL["t_s"]]
    f.curve((ts, FILL["V_no_loss_mL"]), color="ink", dash="dashed", width=1.1)
    f.curve((ts, FILL["V_after_wait_mL"]), color=EURO2)
    f.curve((ts, FILL["V_no_wait_mL"]), color=EURO1)
    for name, y, words, colour in (("V_no_loss_mL", 4.95, "all the hydrogen", "ink"),
                                   ("V_after_wait_mL", 4.56, "5 minutes of wait", EURO2),
                                   ("V_no_wait_mL", 4.17, "no wait", EURO1)):
        c.text((10.15, y), words, pos="right", color=colour)
