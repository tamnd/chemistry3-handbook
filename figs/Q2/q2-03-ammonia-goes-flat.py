"""Q2, Chapter 3, fig:bas-ammonia. The angle of ammonia by HF in six sets. Data: data/Q2/set-trials, ammonia.csv."""
from _q2_03 import AUG, FULL, HF, INK, MEASURED, SET, STRUT, WIDE, computed, figure, frame, lines, num, page, table


@figure("q2-03-ammonia-goes-flat", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Six points for six sets, with the angle of ammonia from 104 to 120 degrees upwards. A black line at 106.7 degrees is the measured angle, and a dashed line at 120 degrees is a flat molecule. The point of 6-31G lies highest, at 116.1 degrees. The point of STO-3G lies lowest, at 104.2 degrees, and the last four lie between 105.9 and 107.6 degrees.")
def angle(c):
    page(c, FULL, 2.8)
    data = table("set-trials", "ammonia")
    f = frame(c, (0.4, len(data) + 0.6), (103, 121), (1.2, 1.35, 13.2, 6.5))
    f.axes("", "", grid=True, xticks=[], xticklabels=[], yticks=[104, 108, 112, 116, 120])
    c.segment(f(0.4, 106.67), f(len(data) + 0.6, 106.67), color=MEASURED, width=1.8)
    c.segment(f(0.4, 120), f(len(data) + 0.6, 120), color=INK, width=1.0, dash="dashed")
    for i, r in enumerate(data, 1):
        v, colour = float(r["angle_deg"]), WIDE if r["set"] in AUG else HF
        computed(c, f(i, v), colour, r=3.0)
        c.text(f(i, v), STRUT + num(v, 1), pos="below" if r["set"] == "cc-pvdz" else "above", gap=4, color=colour)
        lines(c, f(i, 0)[0], 1.0, SET[r["set"]], r["functions"] + " functions", size="small", step=0.38)
    c.text((13.1, f(0, 120)[1] - 0.25), STRUT + "flat, 120°", pos="left", gap=0)
    c.text((13.1, f(0, 106.67)[1] - 0.28), STRUT + "measured, 106.7°", pos="left", gap=0)
    c.text((0.05, 6.95), STRUT + "angle, degrees", pos="right", gap=0)
