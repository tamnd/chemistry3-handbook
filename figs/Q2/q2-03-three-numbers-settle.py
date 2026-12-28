"""Q2, Chapter 3, fig:bas-three-settle. How far three numbers of water are from their value in the largest set. Data: data/Q2/set-trials, shapes.csv."""
from _q2_03 import FULL, HF, HYBRID, INK, SET, STRUT, WIDE, computed, figure, frame, page, table

LINES = (("length_pm", "length of the bond", HF, "solid"), ("wave1_cm", "wave of bending", HYBRID, "dashed"), ("dipole_D", "dipole moment", WIDE, "solid"))


@figure("q2-03-three-numbers-settle", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph with nine sets from STO-3G to aug-cc-pVTZ to the right and the distance from the value in the last set in percent upwards. The line of the bond length starts 5 percent too high and lies close to zero from the third set on. "
            "The line of the bending wave starts 24 percent too high. The line of the dipole moment swings the most, up to 29 percent, and stays near zero only in the last two sets.")
def settle(c):
    page(c, FULL, 3.2)
    data = sorted(table("set-trials", "shapes"), key=lambda r: int(r["functions"]))
    last = data[-1]
    assert last["set"] == "aug-cc-pvtz"
    off = {k: [100 * (float(r[k]) / float(last[k]) - 1) for r in data] for k, _, _, _ in LINES}
    f = frame(c, (0.6, len(data) + 0.4), (-20, 40), (1.4, 1.5, 13.2, 7.4))
    f.axes("", "", grid=True, xticks=[], xticklabels=[], yticks=[-20, -10, 0, 10, 20, 30, 40], yticklabels=["−20", "−10", "0", "10", "20", "30", "40"])
    c.segment(f(0.6, 0), f(len(data) + 0.4, 0), color=INK, width=1.0)
    for i, r in enumerate(data, 1):
        c.text((f(i, 0)[0], 1.15 if i % 2 else 0.75), STRUT + SET[r["set"]], size="small")
        c.text((f(i, 0)[0], 0.3), STRUT + r["functions"], size="small", color="muted")
    for j, (key, words, colour, dash) in enumerate(LINES):
        at = [f(i, v) for i, v in enumerate(off[key], 1)]
        c.path(at, color=colour, width=1.3, dash=dash)
        for p in at:
            computed(c, p, colour, r=2.4)
        c.segment((8.4, 6.9 - 0.98 * j), (9.2, 6.9 - 0.98 * j), color=colour, width=1.7, dash=dash)
        c.text((9.35, 6.9 - 0.98 * j), STRUT + words, pos="right", gap=0, color=colour)
    c.text((0.05, 7.9), STRUT + "distance from the last set, \\%", pos="right", gap=0)
