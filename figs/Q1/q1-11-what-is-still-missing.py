"""Q1, Chapter 11, fig:pic-missing. The steps from the mixture of round atoms to the known depth at 1.4 bohr."""

from _q1_11 import FULL, GREY, H2, KINETIC, MIXED, TOTAL, ev, figure, frame, known, page, row, text, upright

H = 3.4
KIND = {r["functions"]: float(r["depth_eV"]) for r in H2.table("kinds")}
DEPTHS = (float(row("lowest", "function", "mixed, best size")["depth_eV"]), KIND["two products, best shapes"], KIND["round the axis, all"],
          KIND["with one plane through the axis"], -ev(known(1.4)))
assert [round(d, 2) for d in DEPTHS] == [4.03, 4.14, 4.39, 4.71, 4.75]
NAMES = (("two terms,", "round atoms"), ("atoms of the", "best shape"), ("one inside,", "one outside"), ("one on", "each side"), ("all the rest", ""))


@figure("q1-11-what-is-still-missing", size=(FULL, H), kind="graph",
        alt="Five steps down on a scale of energy from minus 3.9 to minus 4.8 electronvolts. Two terms with round atoms: 4.03 deep. Best shape of the atoms: 4.14, a step of 0.11. One electron near the line, inside, and one farther out: 4.39, a step of 0.25. One on this side and one on that side: 4.71, a step of 0.32. All the rest: 4.75, a step of 0.04.")
def steps(c):
    page(c, FULL, H)
    f = frame(c, (0, 5), (-5.02, -3.95), (1.4, 0.3, 13.2, 7.6))
    upright(c, f, (-5.0, -4.8, -4.6, -4.4, -4.2, -4.0), name="E", digits=1)
    for i, d in enumerate(DEPTHS):
        a, b = i + 0.06, i + 0.94
        c.segment(f(a, -d), f(b, -d), color=TOTAL if i == 4 else MIXED, width=2.6)
        for j, n in enumerate(NAMES[i]):
            if n:
                p = f((a + b) / 2, -d)
                text(c, p[0], p[1] - 0.76 - 0.4 * j, n, gap=0, halo=True)
        p = f((a + b) / 2, -d)
        text(c, p[0], p[1] - 0.32, f"{d:.2f}", TOTAL if i == 4 else MIXED, gap=0, size="small", halo=True)
        if i:
            c.segment(f(i - 0.06, -DEPTHS[i - 1]), f(i + 0.06, -DEPTHS[i - 1]), color=GREY, width=0.6)
            c.arrow(f(i, -DEPTHS[i - 1]), f(i, -d), color=KINETIC, width=1.1)
            q = f(i, -(d + DEPTHS[i - 1]) / 2)
            text(c, q[0] + 0.02, q[1] + (0.28 if i == 4 else 0.0), f"{round(d, 2) - round(DEPTHS[i - 1], 2):.2f}", KINETIC, "right", gap=4)
