"""Q2, Chapter 1, fig:pln-what-cancels. Two total energies that fall a long way, and their difference that hardly moves."""
from _q2_01 import FORCE, FULL, HF, HYBRID, KJ, MEASURED, STRUT, computed, figure, frame, lines, page, rows

SETS = ("STO-3G", "3-21G", "6-31G*", "6-31G**", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ")
E = {(r["set"], r["structure"]): float(r["energy_Eh"]) for r in rows("Q2", "ethanol-and-ether", "extract", "energies.csv") if r["method"] == "HF"}


@figure("q2-01-what-cancels", size=(FULL, 3.4), kind="graph",
        alt="Two graphs with one line for each of seven sets of functions, from STO-3G at the top to cc-pVQZ at the bottom. Left, the total energies of ethanol and ether above the lowest one, from 0 to 6000 kilojoules per mole. "
            "The two marks of a line lie side by side, near 5300 for STO-3G, near 2450 for 3-21G and below 260 for the others. Right, ether minus ethanol on a scale from -10 to 60. It is -3.2, 24.9, 28.9, 42.1, 42.9, 43.1 and 44.0. "
            "A dashed line marks the measured heat, 49.9.")
def cancels(c):
    page(c, FULL, 3.4)
    low = min(E.values())
    up = {k: (v - low) * KJ for k, v in E.items()}
    gaps = [up[s, "ether"] - up[s, "straight"] for s in SETS]
    # the numbers that the text prints
    assert [round(g, 1) for g in gaps] == [-3.2, 24.9, 28.9, 42.1, 42.9, 43.1, 44.0] and round(up["STO-3G", "straight"]) == 5311
    assert round(up["cc-pVDZ", "straight"]) == 165 and abs((6000 / 5.1) / (70 / 4.9) - 82) < 1
    top = 6000
    left = frame(c, (0, top), (0.4, 8.6), (2.2, 1.35, 7.3, 7.3))
    left.axes("", "", xticks=range(0, top + 1, 2000), yticks=(), grid=True, over=0)
    right = frame(c, (-10, 60), (0.4, 8.6), (8.1, 1.35, 13.0, 7.3))
    right.axes("", "", xticks=range(0, 61, 20), yticks=(), grid=False, over=0)
    c.segment(right(49.9, 0.4), right(49.9, 8.6), color=MEASURED, dash="dashed", width=1.0)
    for i, s in enumerate(SETS):
        y = 8 - i
        c.text(left(0, y) - (0.15, 0), s, pos="left", gap=0)
        computed(c, left(up[s, "ether"], y + 0.13), HYBRID)
        computed(c, left(up[s, "straight"], y - 0.13), HF)
        computed(c, right(gaps[i], y), FORCE)
        side = 1 if gaps[i] < 0 else -1
        c.text(right(gaps[i], y) + (0.17 * side, 0), f"{gaps[i]:.1f}".replace("-", "−"), pos="right" if side > 0 else "left", color=FORCE, gap=0)
    for y, name, color in ((4.4, "ether", HYBRID), (3.6, "ethanol", HF)):
        computed(c, left(2350, y), color)
        c.text(left(2350, y) + (0.2, 0), STRUT + name, pos="right", color=color, gap=0)
    lines(c, 0.2, 8.1, "total energy above the lowest one", pos="right")
    lines(c, 8.1, 8.1, "ether minus ethanol", pos="right")
    lines(c, 4.75, 0.35, "kJ/mol")
    lines(c, 10.55, 0.35, "kJ/mol")
