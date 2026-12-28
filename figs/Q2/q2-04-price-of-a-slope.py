"""Q2, Chapter 4, fig:min-price-of-slope. Time of one energy, of all slopes, and of the slopes by differences, on a scale with powers of ten."""
from _q2_04 import BAD, FULL, HF, HYBRID, STRUT, figure, frame, lines, math, page, rows

ATOMS = {"ethanol": 9, "butane": 14}


@figure("q2-04-price-of-a-slope", size=(FULL, 2.8), kind="graph",
        alt="Four groups of three bars with powers of ten: ethanol and butane, each with the sets STO-3G and cc-pVDZ. The grey bar, one energy, and the blue bar, all slopes, have about the same length. The red bar, all slopes by differences of energies, is 54 times as long as the grey one for ethanol and 84 times for butane.")
def chart(c):
    page(c, FULL, 2.8)
    f = frame(c, (-1, 3.4), (0, 4), (3.6, 1.2, 12.9, 6.2))
    f.axes("", "", xticks=(-1, 0, 1, 2, 3), xticklabels=["$0.1$", "$1$", "$10$", "$100$", "$1000$"], yticks=(), grid=True, over=0)
    lines(c, 8.25, 0.42, "time of the processor, s")
    for i, r in enumerate(rows("Q2", "walks", "extract", "prices.csv")):
        name, basis = r["molecule"].split()
        e, g = float(r["energy_cpu_s"]), float(r["slopes_cpu_s"])
        y = 5.75 - 1.25 * i
        c.text((0.15, y - 0.1), STRUT + name, pos="right", gap=0)
        c.text((0.15, y - 0.52), STRUT + {"sto-3g": "STO-3G", "cc-pvdz": "cc-pVDZ"}[basis] + f", {r['functions']} functions", pos="right", gap=0, color="muted", size="footnotesize")
        for k, (v, color) in enumerate(((e, HF), (g, HYBRID), (6 * ATOMS[name] * e, BAD))):
            x, t = f(math.log10(v), 0)[0], y - 0.3 * k
            c.polygon([(3.6, t - 0.12), (x, t - 0.12), (x, t + 0.12), (3.6, t + 0.12)], color=None, fill=color)
            c.text((x + 0.1, t), STRUT + (f"{v:.1f}" if v < 20 else f"{v:.0f}"), pos="right", gap=0, color=color, size="footnotesize", halo=True)
    for x, color, words in ((0.15, HF, "one energy"), (3.1, HYBRID, "all slopes together"), (7.3, BAD, "all slopes by differences")):
        c.polygon([(x, 6.62), (x + 0.4, 6.62), (x + 0.4, 6.86), (x, 6.86)], color=None, fill=color)
        c.text((x + 0.5, 6.74), STRUT + words, pos="right", gap=0, color=color)
