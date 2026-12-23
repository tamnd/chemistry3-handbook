"""A2, Chapter 4, fig:frg-beside-the-ring. Toluene measured, with two drawings of the ion at 91."""

from _a2_04 import FULL, GREY, ION, LOST, figure, mass, molecules, page, put, record, tex, words


@figure("a2-04-beside-the-ring", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of toluene: 91 with 100, 92 with 56, 65 with 11 and small bars below. An empty place is marked at 77. "
            "Above stand toluene and, after the loss of one hydrogen atom, two drawings of the ion at 91 with the sign for resonance between them: "
            "the charge on the CH2 group, and the charge on the ring beside it.")
def ring(c):
    page(c, FULL, 3.3)
    peaks = record("TOLUENE", 3)
    s = mass(c, (0.3, 13.1, 1.25, 4.2), peaks, 34, 98, range(40, 98, 10), mark=False)
    high = {round(m): h / 100 for m, h in peaks}
    s.name(91, high[91], "91", colour=ION, dx=-0.08)
    s.name(92, high[92], "92", dx=0.24)
    s.name(65, high[65], "65")
    s.name(39, high[39], "39")
    words(c, s.x(77), s.y(0) + 0.72, "77: below 1")
    c.arrow((s.x(77), s.y(0) + 0.5), (s.x(77), s.y(0) + 0.08), color=GREY, width=0.9)
    y = s.y(0.42)
    c.arrow((s.x(91) - 0.1, y), (s.x(65), y), color=LOST, width=1.2)
    words(c, s.x(78), y + 0.27, tex("C2H2") + " leaves, 26", colour=LOST)
    put(c, "toluene", 1.7, 6.35, 0.62)
    c.arrow((3.1, 6.35), (5.0, 6.35), color=GREY, width=1.2)
    words(c, 4.05, 6.68, "H leaves, 1", colour=LOST)
    m = molecules.mechanism("mechanisms/benzyl-cation-four-drawings.yaml")
    molecules.state(c, m, 1, (6.6, 7.15), 0.62, arrows=False)
    molecules.reaction_arrow(c, (8.1, 6.35), "<->", 0.9)
    molecules.state(c, m, 2, (10.6, 7.15), 0.62, arrows=False)
    c.segment((8.55, 5.35), (s.x(91), s.y(1) + 0.5), color=ION, width=0.8, dash="dashed")
