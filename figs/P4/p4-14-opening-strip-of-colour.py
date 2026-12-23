"""P4, Chapter 14, fig:osc-opening. Twelve frames of run 1 of the open record, one for each second, with the shade of the voltage."""

from _p4_14 import FORMED, FULL, TIME, VOLT, beaker, dots, frame, np, page, stretch, tint, trace

from chb.figlib import figure

T0 = 600.0
SECONDS = [T0 + i for i in range(12)]
MV = [float(np.interp(t, TIME, VOLT[1])) for t in SECONDS]
LOW, HIGH = min(MV), max(MV)


@figure("p4-14-opening-strip-of-colour", size=(FULL, 2.6), kind="graph",
        alt="A row of twelve small vessels, one for each second. The shade of the liquid is dark in the vessels 1, 6 and 12 or near them and pale "
            "between them. A curve of a voltage in millivolts against the time stands under the row, with one dot for each vessel: it has a sharp "
            "peak about every five and a half seconds.")
def strip(c):
    page(c, FULL, 2.6)
    f = frame(c, (-0.5, 11.5), (550, 750), (1.25, 0.95, 13.2, 3.75))
    f.axes("t - 600\\,\\mathrm{s}", "U", "s", "mV", xticks=range(0, 12), yticks=(550, 650, 750), over=0.2)
    trace(c, f, stretch(1, T0 - 0.4, T0 + 11.4)[0] - T0, stretch(1, T0 - 0.4, T0 + 11.4)[1], color=FORMED, width=1.3)
    dots(c, f, [t - T0 for t in SECONDS], MV, FORMED, r=2.2)
    for i, v in enumerate(MV):
        x = f(i, 600)[0]
        beaker(c, x, 4.95, 0.74, 0.95, fill=tint(FORMED, 0.95 - 0.9 * (v - LOW) / (HIGH - LOW)), level=0.78)
        c.text((x, 6.2), str(i + 1), pos="center", color="muted")
