"""A2, Chapter 3, fig:twp-break. Two small bars under a lens and the verdict of a program, for a problem."""

from _a2_03 import FULL, GREY, MASS, PAPER, STRUT, figure, mass, page, pattern


@figure("a2-03-problem-verdict", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="On the left three bars at 400, 401 and 402 with 100, 25.4 and 4.3. A lens shows the two small ones on a larger "
            "scale. On the right a card says: verdict of the program, one sulfur atom, because 4.3 percent is nearly 4.5 "
            "percent.")
def problem_verdict(c):
    page(c, FULL, 2.7)
    calc = pattern("C23H28O6")
    peaks = [(m, calc[m]) for m in (400, 401, 402)]
    s = mass(c, (0.2, 4.0, 1.35, 5.7), peaks, 399.2, 402.8, (400, 401, 402), width=7, mark=False)
    s.name(400, 1, "100")
    c.rounded_rect(s.x(400.6), 1.2, s.x(402.5), 2.65, 0.1, color=GREY, width=1.0)
    c.segment((s.x(402.5), 2.65), (4.6, 5.95), color=GREY, width=0.8)
    c.segment((s.x(402.5), 1.2), (4.6, 0.75), color=GREY, width=0.8)
    c.rounded_rect(4.6, 0.75, 8.3, 5.95, 0.12, color=GREY, width=1.0, fill="white")
    c.segment((4.9, 1.6), (8.0, 1.6), color="ink", width=0.8)
    for x, (m, h) in zip((5.7, 7.2), peaks[1:], strict=True):
        y = 1.6 + 3.6 * h / 28
        c.polygon([(x - 0.2, 1.6), (x + 0.2, 1.6), (x + 0.2, y), (x - 0.2, y)], color=MASS, width=0.6, fill=MASS)
        c.text((x, y + 0.27), STRUT + f"{h:.1f}")
        c.text((x, 1.22), STRUT + str(m))
    c.rounded_rect(8.8, 1.2, 13.35, 5.4, 0.12, color="ink", width=1.2, fill=PAPER)
    for y, words in ((4.85, r"\textbf{Verdict of the program}"), (4.05, "M+2 is 4.3 percent."), (3.4, "$^{34}$S gives 4.5 percent."), (2.75, "So the molecule has"), (2.1, "one sulfur atom.")):
        c.text((11.07, y), STRUT + words)
