"""B3, Chapter 8, fig:cdn-neighbours. How far the hydropathy index moves when one letter changes, and the same mean for tables of chance. Computed with data/B3/genetic-code; the counts at the right are those of `python3 -I data/B3/genetic-code/fetch.py --shuffle 1000000`, in steps of 0.05."""

from _b3 import note, page, tint
from _b3_01 import lines, plot, words
from _b3_08 import WATER_INDEX, changes
from chb.figlib import FULL, figure

FIRST, STEP = 1.60, 0.05
CHANCE = [1, 1, 3, 17, 54, 194, 504, 1145, 2442, 4670, 8335, 14436, 21869, 32479, 44671, 58443, 72314, 84207, 92876, 96866, 94912, 89015, 77989, 64823, 48615, 35587, 23692, 14588, 8242, 4059, 1902, 734, 230, 72, 13]


@figure("b3-08-neighbours-in-the-table", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Left: three bars for the mean change of the hydropathy index: 1.65 for the first letter, 4.02 for the second and 0.41 for the third. Right: a hill of a million tables of chance between 1.6 and 3.4 with its top at 2.6. Our table stands at 2.03, at the left foot of the hill.")
def neighbours(c):
    page(c, FULL, 3.1)
    size = {k: [abs(WATER_INDEX[a] - WATER_INDEX[b]) for j, _, a, b in changes() if j == k and b != "*"] for k in range(3)}
    at = plot(c, 1.0, 1.3, 4.2, 5.4, (0, 3), (0, 5), [], [0, 1, 2, 3, 4, 5], "", "mean change of the index")
    for k, name in enumerate(("first", "second", "third")):
        m = sum(size[k]) / len(size[k])
        p, q = at(k + 0.18, 0), at(k + 0.82, m)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint("#1D4ED8", 0.6), color="#1D4ED8", width=1.0)
        words(c, (p[0] + q[0]) / 2, q[1], f"{m:.2f}", "above", gap=2)
        words(c, (p[0] + q[0]) / 2, 0.95, name)
    words(c, 3.1, 0.4, "the letter that changes")
    every = [v for k in range(3) for v in size[k]]
    ours = sum(every) / len(every)
    at = plot(c, 6.9, 1.3, 6.3, 5.4, (1.5, 3.5), (0, 100), [1.5, 2, 2.5, 3, 3.5], [0, 25, 50, 75, 100], "", "tables of chance, thousands", xwords=["1.5", "2.0", "2.5", "3.0", "3.5"])
    hill = [at(FIRST, 0)]
    for k, n in enumerate(CHANCE):
        hill += [at(FIRST + k * STEP, n / 1000), at(FIRST + (k + 1) * STEP, n / 1000)]
    hill.append(at(FIRST + len(CHANCE) * STEP, 0))
    c.polygon(hill, fill="#D9DEE5", color="#6B7280", width=0.8)
    c.arrow(at(ours, 46), at(ours, 3), color="#BE123C", width=1.8)
    lines(c, at(ours, 0)[0] - 0.1, at(0, 63)[1], ("our table", f"{ours:.2f}"), "center", "#BE123C")
    words(c, 10.05, 0.4, "mean change over all three places")
    note(c, 13.3, 6.95, "computed")
