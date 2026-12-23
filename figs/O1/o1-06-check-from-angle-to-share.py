"""O1, Chapter 6, fig:mir-check-share. Three samples on one scale from -40 to +40."""

from _o1_06 import IN, LIGHT, ONE, OTHER, grey, page, words

from chb.figlib import FULL, figure

PURE = 40
SAMPLES = (("A", 30), ("B", -10), ("C", 0))


@figure("o1-06-check-from-angle-to-share", size=(FULL, 1.45), aspect="auto", kind="graph",
        alt="A scale from -40 to +40 with a mark at each 5. The pure hands stand at the two ends. Sample A stands at +30, sample B at -10 and sample C "
            "at 0.")
def scale(c):
    page(c, FULL, 1.45)
    x = lambda a: 6.73 + 0.145 * a  # noqa: E731
    y = 1.35
    c.segment((x(-PURE), y), (x(PURE), y), color="ink", width=1.2)
    for a in range(-40, 41, 5):
        c.segment((x(a), y), (x(a), y - (0.25 if a % 10 == 0 else 0.14)), color="ink", width=0.9)
        if a % 10 == 0:
            words(c, x(a), y - 0.5, f"$+{a}$" if a > 0 else f"${a}$")
    for a, col, text in ((-40, OTHER, "pure ($-$) hand"), (40, ONE, "pure (+) hand")):
        c.circle((x(a), y), 0.13, n=30, fill=col, color="ink", width=0.8)
        words(c, x(a), y + 0.5, text, col)
    for (name, a), col in zip(SAMPLES, (LIGHT, IN, "#475569")):
        c.path([(x(a), y + 1.15), (x(a), y + 0.08)], color=col, width=1.6, arrow="->")
        words(c, x(a), y + 1.5, rf"\textbf{{{name}}}", col)
    assert [(100 + 100 * a / PURE) / 2 for _, a in SAMPLES] == [87.5, 37.5, 50]
    grey(c, 6.73, 0.2, "specific rotation")
