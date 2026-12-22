"""F4, Chapter 3, fig:sal-problem-tube. A tube of toothpaste with the fluoride on its label. The brand does not exist."""

from _f4_tags import MARK, page, tint

from chb.figlib import WIDE, figure


@figure("f4-03-problem-label-fluoride", size=(WIDE, 1.45), aspect="auto", kind="drawing",
        alt="A lying tube of toothpaste with a cap. The label says: Morning mint, 100 g, contains sodium fluoride, 1450 ppm "
            "fluoride. A line of paste lies on a brush beside it.")
def problem_label_fluoride(c):
    page(c, WIDE, 1.45)
    c.polygon([(0.3, 0.5), (0.65, 0.5), (0.65, 3.2), (0.3, 3.2)], fill=tint(MARK, 0.55), width=0.9)
    for k in range(1, 7):
        c.segment((0.35, 0.5 + 2.7 * k / 7), (0.6, 0.5 + 2.7 * k / 7), color="muted", width=0.6)
    c.polygon([(0.65, 0.5), (6.9, 0.95), (7.15, 1.35), (7.15, 2.35), (6.9, 2.75), (0.65, 3.2)], fill=tint(MARK, 0.86), width=1.0)
    c.polygon([(7.15, 1.3), (8.0, 1.2), (8.0, 2.5), (7.15, 2.4)], fill="white", width=1.0)
    for k in range(1, 6):
        c.segment((7.15 + 0.03, 1.3 + 1.1 * k / 6), (7.97, 1.25 + 1.2 * k / 6), color="muted", width=0.5)
    c.text((3.8, 2.4), r"\strut \textbf{Morning mint}", color=MARK)
    c.text((3.8, 1.85), r"\strut 100 g, with sodium fluoride")
    c.text((3.8, 1.33), r"\strut 1450 ppm fluoride")
    c.rounded_rect(8.7, 0.75, 10.6, 1.0, 0.1, fill=tint("muted", 0.7), width=0.8)
    for k in range(9):
        x = 8.85 + 0.12 * k
        c.segment((x, 1.0), (x, 1.5), color="muted", width=1.6)
    c.rounded_rect(8.75, 1.5, 9.92, 1.78, 0.13, fill=tint(MARK, 0.6), width=0.8)
