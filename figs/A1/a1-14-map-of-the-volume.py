"""A1, Chapter 14, fig:qua-map. The fourteen chapters on the strip of the seven verbs, and the arrow that goes back."""

from _a1_14 import ANALYTE, STRUT, page, strip, tint, words

from chb.figlib import FULL, figure

HOME = {"ask": ((1, "question"),), "sample": ((2, "solution"),), "prepare": ((3, "standards"), (4, "species")), "separate": ((9, "solids"),),
        "measure": ((5, "acid"), (7, "metals"), (8, "redox"), (10, "colour"), (12, "electrodes")), "compare": ((6, "activity"), (11, "calibration"), (13, "budget")), "tell": ((14, "quality"),)}
assert sorted(n for v in HOME.values() for n, _ in v) == list(range(1, 15))


@figure("a1-14-map-of-the-volume", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="The strip of the seven verbs. Below ask is Chapter 1, below sample 2, below prepare 3 and 4, below separate 9, below measure 5, 7, 8, 10 and 12, below compare 6, 11 and 13, below tell 14. An arrow above the strip goes "
            "from tell back to ask with the words: and after the rain?")
def atlas(c):
    page(c, FULL, 2.5)
    at = strip(c, 0.1, 13.1, 4.6, lit=("ask", "sample", "prepare", "separate", "measure", "compare", "tell"), h=0.75)
    for verb, chapters in HOME.items():
        c.polygon([(at[verb] - 0.92, 4.05), (at[verb] + 0.92, 4.05), (at[verb] + 0.92, 3.32 - 0.6 * (len(chapters) - 1)), (at[verb] - 0.92, 3.32 - 0.6 * (len(chapters) - 1))], fill=tint(ANALYTE, 0.93), color=None)
        for k, (n, name) in enumerate(chapters):
            y = 3.68 - 0.6 * k
            words(c, (at[verb], y), rf"\textbf{{{n}}} {name}", size="footnotesize")
    c.path([(at["tell"], 5.1), (at["tell"], 5.65), (at["ask"], 5.65)], color="ink", width=1.4)
    c.arrow((at["ask"], 5.65), (at["ask"], 5.08), color="ink", width=1.4)
    words(c, ((at["ask"] + at["tell"]) / 2, 5.95), "``And after the rain?''")
