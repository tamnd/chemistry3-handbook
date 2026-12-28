"""Q2, Chapter 2, fig:lev-guess-time, the still picture: from a run of one minute to a larger molecule, by the law of the chapter."""
from _q2_02 import FULL, HYBRID, SLOPE, STRUT, WAVE, figure, frame, math, page

NICE = ((1, "1 min"), (60, "1 h"), (1440, "1 day"), (43200, "30 days"), (525600, "1 year"), (5256000, "10 years"))
POWERS = ((3, SLOPE, "power 3: PBE"), (4, HYBRID, "power 4: HF, B3LYP"), (5, WAVE, "power 5: MP2"), (7, WAVE, "power 7: CCSD(T)"))


@figure("q2-02-guess-the-time", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the size of a molecule, from the size of the small run to ten times this size, to the right, and the time from one minute to more than ten years upwards. Four straight lines begin at one minute. "
            "The line for the power 3 ends below one day, and that for the power 7 ends near twenty years.")
def guess(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 1), (0, 7.2), (1.9, 1.15, 9.5, 7.0))
    f.axes("", "", grid=False, xticks=[], xticklabels=[], yticks=[], yticklabels=[])
    for t, word in NICE:
        y = f(0, math.log10(t))[1]
        c.segment((1.9, y), (9.5, y), color="light", width=0.8)
        c.text((1.75, y), STRUT + word, pos="left", gap=0, size="footnotesize")
    for n in (1, 2, 3, 4, 6, 8, 10):
        x = f(math.log10(n), 0)[0]
        c.tick((x, 1.15), (0, 1))
        c.label((x, 1.15), str(n), pos="below", size="footnotesize", gap=2.6, math=False, tick=True)
    for p, colour, words in POWERS:
        c.path([f(0, 0), f(1, p)], color=colour, width=1.3)
        c.text((f(1, p)[0] + 0.2, f(1, p)[1]), STRUT + words, pos="right", gap=0, color=colour)
    c.text((0.05, 7.35), STRUT + "time of one energy, if the small run took one minute", pos="right", gap=0)
    c.text((5.7, 0.25), STRUT + "how many times as large as the small molecule")
