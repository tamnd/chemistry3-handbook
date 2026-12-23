"""A1, Chapter 14, fig:qua-map. The fourteen chapters on the strip of the seven verbs, and the arrow that goes back."""

from _a1_14 import ANALYTE, STRUT, page, strip, tint, words

from chb.figlib import FULL, figure

HOME = ((("ask", "sample"), ((1, "question and sample"),)), (("prepare", "separate"), ((2, "solution and neighbours"),)),
        (("measure",), ((5, "acid"), (7, "metals"), (8, "redox"), (9, "solids"), (10, "colour"), (12, "electrodes"))),
        (("compare",), ((3, "standards"), (4, "species"), (6, "activity"), (11, "calibration"))), (("tell",), ((13, "budget"), (14, "quality"))))
assert sorted(n for _, v in HOME for n, _ in v) == list(range(1, 15))


@figure("a1-14-map-of-the-volume", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="The strip of the seven verbs. Below ask and sample is Chapter 1, below prepare and separate 2, below measure 5, 7, 8, 9, 10 and 12, below compare 3, 4, 6 and 11, below tell 13 and 14. An arrow above the strip goes "
            "from tell back to ask with the words: and after the rain?")
def atlas(c):
    page(c, FULL, 2.5)
    at = strip(c, 0.1, 13.1, 4.6, lit=("ask", "sample", "prepare", "separate", "measure", "compare", "tell"), h=0.75)
    for verbs, chapters in HOME:
        a, b, low = at[verbs[0]] - 0.92, at[verbs[-1]] + 0.92, 3.32 - 0.56 * (len(chapters) - 1)
        c.polygon([(a, 4.05), (b, 4.05), (b, low), (a, low)], fill=tint(ANALYTE, 0.93), color=None)
        for k, (n, name) in enumerate(chapters):
            words(c, ((a + b) / 2, 3.68 - 0.56 * k), rf"\textbf{{{n}}} {name}", size="footnotesize")
    c.path([(at["tell"], 5.1), (at["tell"], 5.65), (at["ask"], 5.65)], color="ink", width=1.4)
    c.arrow((at["ask"], 5.65), (at["ask"], 5.08), color="ink", width=1.4)
    words(c, ((at["ask"] + at["tell"]) / 2, 5.95), "``And after the rain?''")
