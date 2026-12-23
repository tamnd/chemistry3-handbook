"""A2, Chapter 4, fig:frg-check-losses. Five single peaks of methyl butanoate and the place of its molecular ion."""

from _a2_04 import FULL, GREY, SINGLE, figure, mass, page, put, words


@figure("a2-04-check-losses", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="The formula of methyl butanoate, and below it five bars: 43 with 100, 59 with 26, 71 with 55, 74 with 77 and 87 with 19. "
            "At 102 a dashed line marks the place of the molecular ion, which is not in the list.")
def losses(c):
    page(c, FULL, 2.6)
    peaks = SINGLE["methyl butanoate"]
    s = mass(c, (0.4, 13.0, 1.25, 4.9), peaks, 36, 108, range(40, 109, 10), names={m: f"{m} ({h})" for m, h in peaks if m not in (71, 74)}, mark=False)
    s.name(71, 0.55, "71 (55)", dx=-0.35)
    s.name(74, 0.77, "74 (77)", dx=0.1)
    s.bar(102, 0.75, colour=GREY, width=1.2, dash="densely dashed")
    words(c, s.x(102), s.y(0.75) + 0.6, "102", colour="mutedtext")
    words(c, s.x(102), s.y(0.75) + 0.22, "not in the list", colour="mutedtext")
    put(c, "methyl-butanoate", 6.2, 5.45, 0.62)
