"""Q1, Chapter 14, fig:mis-check-kind. Four curves of the energy against the distance, by one determinant and by a better method."""

from _q1_14 import BETTER, FULL, INK, ONE, frame, page, read, text

from chb.figlib import figure

H = 3.6


@figure("q1-14-check-kind", size=(FULL, H), kind="graph",
        alt="Four small graphs of energy against distance, each with a full and a broken line. For hydrogen and for fluorine the broken line climbs away from the full one; for fluorine the lines end at 3.8 bohr. For two hydrogen atoms with equal spins and for the ion HeH+ the two lines stay side by side.")
def kinds(c):
    page(c, FULL, H)
    k, f2 = read("kinds"), read("f2-curve")
    x = [q["R_bohr"] for q in k]
    ev = 27.211386
    sets = []
    for one, two, words in (("H2_one", "H2_all", r"1. $\mathrm{H_2}$"), ("HeH_one", "HeH_all", r"2. $\mathrm{HeH^+}$"), ("H2triplet_one", "H2triplet_all", "3. two H, equal spins")):
        end = k[-1][two]
        sets.append((x, [(q[one] - end) * ev for q in k], [(q[two] - end) * ev for q in k], words))
    f2 = [q for q in f2 if q["R_angstrom"] < 2.05]                 # farther out coupled clusters fail, too
    sets.append(([q["R_angstrom"] / 0.529177 for q in f2], [q["one_eV"] for q in f2], [q["cc_eV"] for q in f2], r"4. $\mathrm{F_2}$"))
    for i, (xs, a, b, words) in enumerate(sets):
        x0, y0 = 1.0 + 6.75 * (i % 2), 5.35 - 4.25 * (i // 2)
        lo, hi = min(min(a), min(b)), 7.5
        lo = min(-1.0, 1.1 * lo)
        f = frame(c, (1, 8), (lo, hi), (x0, y0, x0 + 5.2, y0 + 2.95))
        f.axes("", "", xticks=(2, 4, 6, 8), yticks=(0, 5), over=(0.05, 0.15))
        for v, col, dash in ((b, BETTER, "solid"), (a, ONE, "dashed")):
            p = [(u, w) for u, w in zip(xs, v) if u <= 8 and w < hi]
            f.curve(([u for u, _ in p], [w for _, w in p]), color=col, width=1.9, dash=dash)
        text(c, x0 + 1.5, y0 + 3.2, words, INK, "right", gap=0, size="small")
        text(c, x0 - 0.15, y0 + 3.3, "eV", INK, "left", gap=0)
        if i > 1:
            text(c, x0 + 2.6, y0 - 0.72, "distance in bohr", INK)
