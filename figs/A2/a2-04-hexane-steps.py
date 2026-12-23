"""A2, Chapter 4, fig:frg-hexane-steps. Hexane measured, with the chain laid along the axis so that each cut stands over its peak."""

from _a2_04 import FULL, GREY, ION, fence, figure, mass, page, record, tex, words

CUTS = {29: "C2H5", 43: "C3H7", 57: "C4H9", 71: "C5H11"}


@figure("a2-04-hexane-steps", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Above, the chain of hexane in six boxes along the mass axis, each as wide as its mass. Dashed lines go from the bonds down to the "
            "measured bars of the pieces at 29, 43, 57 and 71, which are in colour. The bars between them, as 41, 42 and 56, are grey. "
            "The bar at 57 is the tallest, the one at 71 is a stump, and the molecular ion stands at 86.")
def steps(c):
    page(c, FULL, 3.2)
    peaks = record("N_HEXANE", 4)
    s = mass(c, (0.25, 13.2, 1.1, 5.0), (), 0, 90, range(0, 91, 10), mark=False)
    for m, h in peaks:
        s.bar(m, h / 100, ION if round(m) in CUTS else "ink" if round(m) == 86 else GREY, width=2.4)
    high = {round(m): h / 100 for m, h in peaks}
    ends = fence(c, s, [tex("CH3"), *[tex("CH2")] * 4, tex("CH3")], 7.45)
    for m in ends:
        ok = m in CUTS
        c.segment((s.x(m), 7.95), (s.x(m), s.y(high.get(m, 0)) + (0.62 if ok else 5.5)), color=ION if ok else GREY, width=0.9, dash="dashed")
    for m, f in CUTS.items():
        words(c, s.x(m), s.y(high[m]) + 0.32, f"{m}", colour=ION)
        words(c, s.x(m) - 0.1, 6.45, tex(f, "+"), colour=ION, halo=True)
    words(c, s.x(86), s.y(high[86]) + 0.3, "86")
    words(c, s.x(15) - 0.05, 2.2, "the record")
    words(c, s.x(15) - 0.05, 1.8, "begins at 19")
