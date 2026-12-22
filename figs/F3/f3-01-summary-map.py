"""F3, Chapter 1, fig:val-summary-map. Five steps from a question to a result, with the paper of B. G."""

from _f3_01 import LATER, MEAN, READ, SHEET_MM, SHEETS, U_STEP, math, tint

from chb.figlib import FULL, figure

MEAN_MM = sum(SHEET_MM) / 4
S = math.sqrt(sum((v - MEAN_MM) ** 2 for v in SHEET_MM) / 3)
assert f"{MEAN_MM:.4f}" == "0.0770" and f"{S / 2:.4f}" == "0.0006" and f"{0.1 * U_STEP / SHEETS[0]:.4f}" == "0.0002"
assert (min(SHEET_MM), max(SHEET_MM)) == (0.0760, 0.0785)
W = 6.5                                                # from one box to the next
STEPS = [("What exactly?", "one sheet,", "pressed"), ("How many units?", "0.0760 mm", "to 0.0785 mm"),
         ("Which step?", "0.0002 mm", "for one sheet"), ("Which zero?", "begin at a mark,", "and subtract"),
         ("Which range?", "0.0770 mm", "")]


@figure("f3-01-summary-map", size=(FULL, 2.0), kind="story",
        alt="Five boxes in a row with arrows between them. What exactly: one sheet, pressed. How many units: four stacks "
            "give 0.0760 to 0.0785 mm. Which step: it leaves 0.0002 mm for one sheet. Which zero: begin at a mark and subtract. "
            "Which range: 0.0770 with 0.0006 mm.")
def summary_map(c):
    for i, (head, one, two) in enumerate(STEPS):
        x = W * i
        last = i == 4
        c.rounded_rect(x - 2.9, 0, x + 2.9, 4.6, 0.25, color=MEAN if last else READ, width=1.0, fill=tint(MEAN if last else READ, 0.88))
        c.text((x, 5.15), head, pos="center", color=MEAN if last else "ink")
        c.text((x, 1.35), one, pos="center", size="footnotesize")
        if last:
            c.label((x, 0.65), r"\pm\ 0.0006\ \mathrm{mm}", pos="center", size="footnotesize")
        else:
            c.text((x, 0.65), two, pos="center", size="footnotesize")
        if not last:
            c.arrow((x + 2.95, 2.3), (x + W - 2.95, 2.3), width=1.0)
    # 1: a pressed stack between two fingers.
    for k in range(9):
        c.segment((-1.3, 2.55 + 0.14 * k), (1.3, 2.55 + 0.14 * k), color=READ, width=0.8)
    c.arrow((0, 4.45), (0, 3.8), color=MEAN, width=1.2)
    c.arrow((0, 1.75), (0, 2.42), color=MEAN, width=1.2)
    # 2: a row of equal pieces beside the stack.
    c.polygon([(W - 1.75, 3.4), (W + 1.6, 3.4), (W + 1.6, 4.0), (W - 1.75, 4.0)], color=READ, width=0.8, fill=tint(READ, 0.55))
    for k in range(7):
        c.polygon([(W - 1.75 + 0.5 * k, 2.6), (W - 1.25 + 0.5 * k, 2.6), (W - 1.25 + 0.5 * k, 3.1), (W - 1.75 + 0.5 * k, 3.1)],
                  width=0.7, fill="white")
    # 3: one step and what it hides.
    c.polygon([(2 * W - 1.0, 2.7), (2 * W + 1.0, 2.7), (2 * W + 1.0, 3.5), (2 * W - 1.0, 3.5)], color=None, fill=tint(READ, 0.45))
    c.segment((2 * W - 1.9, 2.7), (2 * W + 1.9, 2.7), width=0.9)
    for d in (-1, 0, 1):
        c.segment((2 * W + d, 2.7), (2 * W + d, 2.4), width=0.8)
    c.segment((2 * W, 2.7), (2 * W, 3.9), color=MEAN, width=1.4)
    # 4: a worn end, and a stack that begins at a mark.
    c.path([(3 * W - 1.55, 2.4), (3 * W + 1.9, 2.4), (3 * W + 1.9, 3.1), (3 * W - 1.8, 3.1), (3 * W - 1.9, 2.75), (3 * W - 1.55, 2.4)],
           closed=True, width=0.8, fill="white")
    for k in range(6):
        c.segment((3 * W - 1.2 + 0.55 * k, 3.1), (3 * W - 1.2 + 0.55 * k, 2.8), width=0.7)
    c.polygon([(3 * W - 0.65, 3.2), (3 * W + 1.0, 3.2), (3 * W + 1.0, 3.9), (3 * W - 0.65, 3.9)], color=LATER, width=0.8, fill=tint(LATER, 0.6))
    # 5: the result as a band.
    c.polygon([(4 * W - 0.9, 2.7), (4 * W + 0.9, 2.7), (4 * W + 0.9, 3.7), (4 * W - 0.9, 3.7)], color=None, fill=tint(MEAN, 0.6))
    c.segment((4 * W - 1.9, 2.7), (4 * W + 1.9, 2.7), width=0.9)
    c.segment((4 * W, 2.7), (4 * W, 3.7), color=MEAN, width=1.4)
