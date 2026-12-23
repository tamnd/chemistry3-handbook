"""A2, Chapter 4, fig:frg-break-it. An invented report with a fault, on real single peaks."""

from _a2_04 import FULL, GREY, PAPER, SINGLE, figure, mass, page, put, tex, words


@figure("a2-04-problem-break-it", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="A sheet with the title Report. At the left a spectrum with bars at 91 with 100, 92 with 11, 105 with 4 and 120 with 26. At the right three "
            "lines, mass 120, formula C9H12 and a ring of benzene, a line that 105 is a lost methyl group, and the verdict 1,3,5-trimethylbenzene with its formula.")
def report(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.08, 0.08, 13.38, 7.28, 0.12, color=GREY, width=1.0, fill=PAPER)
    words(c, 6.73, 6.8, "Report", size="large")
    c.segment((0.5, 6.4), (12.96, 6.4), color=GREY, width=0.6)
    peaks = SINGLE["propylbenzene"]
    s = mass(c, (0.5, 6.6, 1.35, 5.2), peaks, 84, 126, range(90, 126, 10), mark=False)
    for m, h in peaks:
        s.name(m, h / 100, f"{m} ({h})", dx={91: 0.1, 92: 0.55}.get(m, 0))
    for k, t in enumerate(("mass 120, formula " + tex("C9H12"), "a ring of benzene fits", "105 is a loss of " + tex("CH3"))):
        c.text((7.2, 5.9 - 0.52 * k), r"\strut " + t, pos="right")
    c.segment((7.2, 4.4), (12.96, 4.4), color=GREY, width=0.6)
    words(c, 10.05, 4.05, "verdict: 1,3,5-trimethylbenzene")
    put(c, "1-3-5-trimethylbenzene", 10.05, 2.1, 0.72)
