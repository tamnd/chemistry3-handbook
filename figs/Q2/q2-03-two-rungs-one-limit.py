"""Q2, Chapter 3, fig:bas-two-rungs. What MP2 adds to the energy of water on two ladders, and the ends by the rule of the cube. Data: data/Q2/many-levels, water-rungs.csv."""
from _q2_03 import FULL, INK, STRUT, WAVE, by_others, figure, frame, num, page, table


@figure("q2-03-two-rungs-one-limit", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The part of the energy that MP2 adds to water, against one over X to the third power, for the rungs 2, 3 and 4 of two ladders, with and without aug. For each ladder a line through the rungs 3 and 4 goes on to the left edge, "
            "where X has no end. The two lines end almost at one place, near minus 0.298. The rungs 2 lie below the lines.")
def limit(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 0.16), (-0.305, -0.165), (1.7, 1.1, 13.0, 6.5))
    f.axes("", "", grid=True, xticks=[1 / 8, 1 / 27, 1 / 64, 0], xticklabels=["1/8", "1/27", "1/64", "0"], yticks=[-0.30, -0.26, -0.22, -0.18], yticklabels=["−0.30", "−0.26", "−0.22", "−0.18"])
    rows = {r["set"]: float(r["MP2_Eh"]) - float(r["HF_Eh"]) for r in table("many-levels", "water-rungs")}
    for k, (front, colour, dash) in enumerate((("", WAVE, "solid"), ("aug-", INK, "dashed"))):
        e = {n: rows[f"{front}cc-pV{z}Z"] for n, z in ((2, "D"), (3, "T"), (4, "Q"))}
        end = (64 * e[4] - 27 * e[3]) / 37
        slope = (e[3] - end) * 27
        c.segment(f(0, end), f(1 / 8, end + slope / 8), color=colour, width=1.2, dash=dash)
        for n, v in e.items():
            by_others(c, f(1 / n ** 3, v), colour)
        x, y = f(0, end)
        c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.1), (x - 0.1, y + 0.1)], color=colour, fill="white", width=1.1)
        c.text(f(1 / 8, e[2]), STRUT + f"{front}cc-pVDZ", pos="right", gap=7, color=colour)
        c.segment((6.0, 2.35 - 0.52 * k), (7.0, 2.35 - 0.52 * k), color=colour, width=1.2, dash=dash)
        c.text((7.1, 2.35 - 0.52 * k), STRUT + f"{front}cc-pVTZ and {front}cc-pVQZ: {num(end, 4)}", pos="right", gap=0, color=colour)
    c.text((0.05, 7.0), STRUT + r"what MP2 adds, $E_\mathrm{h}$", pos="right", gap=0)
    c.text((7.3, 0.25), STRUT + r"$1/X^3$")
