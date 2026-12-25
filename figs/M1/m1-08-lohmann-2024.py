"""M1, Chapter 8, fig:cei-lohmann. Two switches for the way back: thin monomer and an end that opens easily."""

from _m1_08 import FULL, RIGHT, W, cross, figure, free, hook, lines, page, panel, spots, strand, words

CELLS = ((False, False), (True, False), (False, True), (True, True))


@figure("m1-08-lohmann-2024", size=(FULL, 2.9), kind="drawing",
        alt="Four fields. Columns: much free monomer, little free monomer. Rows: closed end, end that opens easily. Only in the field with little free monomer and an end that opens easily does the chain unzip.")
def f(c):
    page(c, FULL, 2.9)
    x0, wide, high = 2.6, (W - 2.7) / 2, 3.05
    for k, t in enumerate(("much free monomer", "little free monomer")):
        words(c, x0 + (k + 0.5) * wide, 7.05, t)
    for k, t in enumerate((["strong", "closed end"], ["weak bond", "at the end"])):
        lines(c, 1.3, 5.2 - k * high, t)
    for thin, weak in CELLS:
        a, b = x0 + thin * wide, 6.7 - (weak + 1) * high
        good = thin and weak
        panel(c, a + 0.05, b + 0.08, a + wide - 0.05, b + high - 0.05, RIGHT if good else "muted", width=1.6 if good else 0.8)
        n = 4 if good else 8
        strand(c, [(a + 0.45 + 0.28 * j, b + 1.65 + (0.13 if j % 2 else 0)) for j in range(n)], "x*" if weak else "xx", 0.11)
        box = (a + 0.45 + 0.28 * n + 0.35, b + 1.0, a + wide - 0.4, b + high - 0.35)
        for p in spots(4 if good else 2 if thin else 9, box, 11, 0.36):
            free(c, p, 0.1)
        t = "the chain unzips" if good else "units come and go" if weak else "nothing happens"
        words(c, a + wide / 2 + 0.15, b + 0.45, t, RIGHT if good else "ink")
        (hook if good else cross)(c, a + 0.5, b + 0.45)
