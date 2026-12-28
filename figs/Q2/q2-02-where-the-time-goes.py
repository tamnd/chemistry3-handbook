"""Q2, Chapter 2, fig:lev-where-time. The parts of one HF run for three alkanes. Data: data/Q2/chain-times, times.csv."""
from _q2_02 import FORCE, FULL, HF, HYBRID, STRUT, WAVE, bar, figure, lines, page, table

PARTS = (("integrals_s", "integrals", FORCE), ("matrix_s", "matrices", HYBRID), ("levels_s", "levels", WAVE), ("rest", "the rest", HF))


@figure("q2-02-where-the-time-goes", size=(FULL, 2.35), kind="drawing",
        alt="Three bars of equal length for methane, propane and pentane. Each is cut into the shares of integrals, matrices, levels and the rest. Beside each bar stands the whole processor time.")
def where(c):
    page(c, FULL, 2.35)
    data = {int(r["carbon"]): r for r in table("chain-times", "times") if r["method"] == "HF"}
    x0, wide = 2.6, 8.6
    for row, (n, name) in enumerate(((1, "methane"), (3, "propane"), (5, "pentane"))):
        r, y, x = data[n], 4.35 - 1.3 * row, x0
        whole = float(r["total_s"])
        part = {k: float(r[k]) for k in ("integrals_s", "matrix_s", "levels_s")}
        part["rest"] = whole - sum(part.values())
        assert part["rest"] > -0.02 * whole
        lines(c, 0.1, y + 0.55, name, r["functions"] + " functions", pos="right")
        for key, _, colour in PARTS:
            w = wide * max(0.0, part[key]) / whole
            bar(c, x, y, x + w, y + 0.75, colour)
            if w > 0.9:
                c.text((x + w / 2, y + 0.38), STRUT + f"{100 * part[key] / whole:.0f} %")
            x += w
        c.text((x0 + wide + 0.2, y + 0.38), STRUT + f"{whole:.2g} s" if whole < 10 else STRUT + f"{whole:.0f} s", pos="right", gap=0)
    x = x0
    for _, word, colour in PARTS:
        bar(c, x, 0.65, x + 0.35, 1.0, colour)
        c.text((x + 0.5, 0.82), STRUT + word, pos="right", gap=0)
        x += 2.2
