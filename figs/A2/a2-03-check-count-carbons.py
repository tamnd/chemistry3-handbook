"""A2, Chapter 3, fig:twp-check-carbons. Two groups of peaks without a halogen, for a question."""

from _a2_03 import FULL, MASS, STRUT, figure, group, mass, page, pattern


@figure("a2-03-check-count-carbons", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Group A has a bar of 100 at 78 and 6.58 at 79. Group B has a bar of 100 at 226, 17.2 at 227 and 5.9 at 228. The "
            "small bars are drawn again, open and ten times as high, beside the numbers.")
def check_count_carbons(c):
    page(c, FULL, 2.35)
    calc = pattern("C15H14S")
    for k, (letter, peaks) in enumerate((("A", group("BENZENE", 78, 79)), ("B", [(m, calc[m]) for m in (226, 227, 228)]))):
        x0 = 0.3 + 6.9 * k
        m0 = peaks[0][0]
        top = 200.0
        s = mass(c, (x0, x0 + 5.8, 1.35, 5.2), [(m, h / top * 100) for m, h in peaks], m0 - 1, m0 + 3, [m for m, _ in peaks], width=9, mark=False)
        s.name(m0, 100 / top, "100")
        for m, h in peaks[1:]:
            a, b = s.x(m), s.y(10 * h / top)
            c.polygon([(a - 0.16, s.y(0)), (a + 0.16, s.y(0)), (a + 0.16, b), (a - 0.16, b)], color=MASS, width=1.0, dash="dashed")
            c.text((a, b + 0.26), STRUT + (f"{h:.2f}" if letter == "A" else f"{h:.1f}"))
        c.text((x0 + 0.25, 5.4), STRUT + r"\textbf{" + letter + "}", size="large")
        c.text((s.x(m0 + 2.85), 4.6 if letter == "A" else 5.4), STRUT + r"open: $\times 10$", pos="left", gap=0)
