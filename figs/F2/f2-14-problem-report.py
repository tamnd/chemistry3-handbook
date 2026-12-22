"""F2, Chapter 14, fig:emg-problem-report. A report with blame in three fields and nothing in the other two."""

from _f2_14 import BAD, GOOD, SPILL, STEEL, WATER, tint, words

from chb.figlib import FULL, figure

FIELDS = [
    (STEEL, ["What happened"], ["A student was dreaming and dropped a flask. Typical!"]),
    (BAD, ["What could have", "happened"], []),
    (SPILL, ["Why it had", "looked normal"], ["The student."]),
    (GOOD, ["What is repaired"], ["Everybody must be more careful."]),
    (WATER, ["Who is told"], []),
]


@figure("f2-14-problem-report", size=(FULL, 2.3), kind="drawing",
        alt="A page with five fields. What happened: a student was dreaming and dropped a flask, typical! What could have happened: empty. Why it had looked normal: the student. What is repaired: everybody must be more careful. Who is told: empty.")
def report(c):
    c.view(0, 13.4, 0, 5.81)
    x0, x1, top, h = 0.15, 13.25, 5.7, 0.98
    y = top - 0.66
    c.polygon([(x0, y - 5 * h), (x1, y - 5 * h), (x1, top), (x0, top)], fill="white", width=1.2)
    words(c, x0 + 0.25, top - 0.33, r"\textbf{Report}", pos="right")
    for i, (colour, head, lines) in enumerate(FIELDS):
        a = y - i * h
        c.polygon([(x0, a - h), (x0 + 0.55, a - h), (x0 + 0.55, a), (x0, a)], fill=colour, color=None)
        c.text((x0 + 0.275, a - h / 2), r"\textbf{" + str(i + 1) + "}", color="white", gap=0)
        words(c, x0 + 0.72, a - h / 2 + 0.2 * (len(head) - 1), head, color=colour, pos="right", step=0.4)
        if lines:
            words(c, x0 + 3.45, a - h / 2, r"\textit{" + lines[0] + "}", pos="right")
        else:
            c.polygon([(x0 + 3.4, a - h + 0.14), (x1 - 0.15, a - h + 0.14), (x1 - 0.15, a - 0.14), (x0 + 3.4, a - 0.14)], fill=tint(STEEL, 0.88), color=None)
        c.segment((x0, a), (x1, a), width=0.7)
    c.polygon([(x0, y - 5 * h), (x1, y - 5 * h), (x1, top), (x0, top)], width=1.2)
