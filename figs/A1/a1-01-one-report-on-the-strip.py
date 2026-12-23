"""A1, Chapter 1, fig:qst-one-report. The lines about calcium in the certificate of SRM 1548b, each at its verb."""

from _a1 import ANALYTE, STRUT, VERBS, page, tint

from chb.figlib import FULL, figure

SAYS = {"ask": "How much calcium is in this powder of many foods?", "sample": "two portions of 0.5 g from each of ten packets",
        "prepare": "nitric acid, in closed vessels, in a microwave system", "separate": "nothing is said",
        "measure": "the light of calcium in a very hot gas (ICP-OES)", "compare": "known amounts of calcium, added to the dissolved food itself",
        "tell": "$1604 \\pm 83$ mg/kg"}


@figure("a1-01-one-report-on-the-strip", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="The seven verbs one below the other, with the words of the certificate. Ask: how much calcium is in this powder of many foods. Sample: two "
            "portions of 0.5 grams from each of ten packets. Prepare: nitric acid in closed vessels in a microwave system. Separate: nothing is said. "
            "Measure: the light of calcium in a very hot gas. Compare: known amounts of calcium, added to the dissolved food itself. Tell: 1604 plus or "
            "minus 83 milligrams in a kilogram.")
def report(c):
    page(c, FULL, 2.1)
    h = 0.72
    assert set(SAYS) == set(VERBS)
    for k, verb in enumerate(VERBS):
        y1 = 5.22 - h * k
        y0, m, gap = y1 - h + 0.08, y1 - h / 2 + 0.04, verb == "separate"
        c.polygon([(0.9, y0), (3.1, y0), (3.35, m), (3.1, y1), (0.9, y1)], fill="#FFFFFF" if gap else tint(ANALYTE, 0.86), color="muted" if gap else ANALYTE,
                  width=0.8)
        c.text((2.0, m), STRUT + verb, color="mutedtext" if gap else ANALYTE)
        c.text((3.7, m), STRUT + SAYS[verb], pos="right", color="mutedtext" if gap else "ink")
