"""A2, Chapter 12, fig:hnd-check-areas. The OCH3 lines of three samples with the same helper, for the check question."""

from _a2_12 import FULL, GREY, figure, page, two_lines, words

SAMPLES = (("A", 0.10, 1.00), ("B", 1.00, 0.25), ("C", 0.0, 1.00))


@figure("a2-12-check-two-areas", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="Three small sheets. Sample A has a left line with the area 0.10 and a right line with 1.00. Sample B has a left line with 1.00 and a right line with 0.25. "
            "Sample C has one line only, at the right, with 1.00.")
def check(c):
    page(c, FULL, 2.2)
    w = 13.46 / 3
    for k, (name, left, right) in enumerate(SAMPLES):
        x0 = k * w + 0.05
        c.rounded_rect(x0, 0.75, x0 + w - 0.1, 5.5, 0.12, color=GREY, width=0.8, fill="white")
        two_lines(c, x0 + 0.25, x0 + w - 0.35, 1.05, 3.7, left, right, most=1.0)
        words(c, x0 + w / 2 - 0.05, 0.3, f"sample {name}")
