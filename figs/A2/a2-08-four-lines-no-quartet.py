"""A2, Chapter 8, fig:cpl-no-quartet. Two close partners and a true quartet."""

from _a2_08 import FULL, GREY, RIGHT, STRUT, WRONG, comb, drawn, figure, page, solved, span

HZ = 0.135


@figure("a2-08-four-lines-no-quartet", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Two computed signals with four lines each. Left, the gaps are 8.0, 13.5 and 8.0 Hz, and the inner lines are about twice as high as the outer ones. Right, all gaps are 8.0 Hz, "
            "and the inner lines are three times as high.")
def four(c):
    page(c, FULL, 2.9)
    for x, lines, words, ink in ((3.45, solved((10, -10), {(0, 1): 8}), "two partners", WRONG), (10.0, comb(0, (8, 3)), "a quartet", RIGHT)):
        c.segment((x - 3.1, 1.1), (x + 3.1, 1.1), color="ink", width=0.7)
        drawn(c, lambda f, x=x: x - f * HZ, 1.1, 3.6, lines, -22, 22, 1.1)
        at = [f for f, _ in lines]
        for a, b in zip(at, at[1:], strict=False):
            span(c, x - b * HZ, x - a * HZ, 5.35, f"{b - a:.1f}", ink, gap=2)
        for f in at:
            c.segment((x - f * HZ, 4.95), (x - f * HZ, 5.6), color=GREY, width=0.6)
        c.text((x, 0.55), STRUT + words)
        c.text((x, 6.7), STRUT + ("gaps in hertz: not equal" if ink == WRONG else "gaps in hertz: all equal"), color=ink)
