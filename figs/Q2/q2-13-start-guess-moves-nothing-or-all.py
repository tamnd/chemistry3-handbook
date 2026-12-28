"""Q2, Chapter 13, fig:aga-start. Four starts that end in one energy for alanine, and two starts for two hydrogen atoms that end in two."""
from _q2_13 import BAD, FULL, GOOD, HYBRID, INK, figure, frame, lines, moves, num, page

KJ = 2625.4996
FOUR = {r["start"]: (float(r["energy_Eh"]), int(r["steps"])) for r in moves(what="start")}
TWO = [(float(r["distance_A"]), float(r["equal_start_Eh"]), float(r["separate_start_Eh"])) for r in moves("two-starts.csv")]
WORDS = {"minao": "small atoms", "atom": "finished atoms", "huckel": "Hückel's sum", "1e": "no repulsion"}
spread = max(e for e, _ in FOUR.values()) - min(e for e, _ in FOUR.values())
print("spread", spread, spread * KJ, FOUR, "at 3", KJ * (TWO[-1][1] - TWO[-1][2]), [round(KJ * (a - b), 1) for _, a, b in TWO])


@figure("q2-13-start-guess-moves-nothing-or-all", size=(FULL, 2.8), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 2.8)
    lines(c, 2.8, 6.75, "alanine", color=GOOD)
    for k, (name, (_, steps)) in enumerate(FOUR.items()):
        y = 5.7 - 1.05 * k
        lines(c, 0.15, y, WORDS[name], pos="right", size="footnotesize")
        c.arrow((2.75, y), (4.45, 4.13 + 0.12 * (1.5 - k)), color=GOOD, width=1.1)
        lines(c, 0.15, y - 0.4, f"{steps} steps", pos="right", color="muted", size="scriptsize")
    c.point((4.65, 4.13), color=GOOD, r=4)
    lines(c, 2.8, 0.95, "four starts,", "one energy", color=GOOD, size="footnotesize")
    c.segment((5.4, 0.4), (5.4, 6.8), color="light", width=0.8)
    f = frame(c, (0.5, 3.2), (-1.16, -0.78), (7.2, 1.3, 13.1, 5.9))
    f.axes("", "", xticks=(1, 2, 3), yticks=(-1.1, -1.0, -0.9, -0.8), over=0)
    c.path([f(r, a) for r, a, _ in TWO], color=BAD, width=1.5)
    c.path([f(r, b) for r, _, b in TWO], color=HYBRID, width=1.5)
    for r, a, b in TWO:
        c.point(f(r, a), color=BAD, hollow=True, r=2.2)
        c.point(f(r, b), color=HYBRID, hollow=True, r=2.2)
    lines(c, f(1.75, 0)[0], f(0, -0.862)[1], "equal start", pos="left", color=BAD, size="footnotesize")
    lines(c, f(2.35, 0)[0], f(0, -1.04)[1], "separate start", color=HYBRID, size="footnotesize")
    lines(c, 9.6, 6.75, "two hydrogen atoms", color=INK)
    lines(c, 10.0, 0.45, "distance, Å", size="footnotesize")
    lines(c, 7.3, 6.25, "energy, hartree", size="footnotesize")
