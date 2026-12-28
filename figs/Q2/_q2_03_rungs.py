"""The plot of the MP2 part of the energy of water against one over the cube of the rung, for two figures of Q2, Chapter 3. Data: data/Q2/set-trials, rungs.csv."""
from _q2_03 import STRUT, WAVE, computed, frame, num, table


def rungs():
    return {int(r["rung"]): float(r["MP2_part_Eh"]) for r in table("set-trials", "rungs")}


def plot(c, data, top):
    f = frame(c, (0, 0.135), (-0.315, -0.195), (1.6, 1.1, 13.0, top))
    f.axes("", "", grid=True, xticks=[1 / n ** 3 for n in data] + [0], xticklabels=["1/8", "1/27", "1/64", "1/125", "0"][:len(data)] + ["0"], yticks=[-0.30, -0.28, -0.26, -0.24, -0.22, -0.20],
           yticklabels=["−0.30", "−0.28", "−0.26", "−0.24", "−0.22", "−0.20"])
    for n, e in data.items():
        computed(c, f(1 / n ** 3, e), WAVE, r=2.8)
        c.text(f(1 / n ** 3, e), STRUT + f"cc-pV{'5' if n == 5 else 'DTQ'[n - 2]}Z, {num(e, 4)}", pos="left" if n == 2 else "right", gap=5, color=WAVE)
    c.text((0.05, top + 0.3), STRUT + r"what MP2 adds, $E_\mathrm{h}$", pos="right", gap=0)
    c.text((7.3, 0.25), STRUT + r"$1/X^3$")
    return f
