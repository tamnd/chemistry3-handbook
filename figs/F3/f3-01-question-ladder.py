"""F3, Chapter 1, fig:val-question-ladder. A question about an orange, made sharper in four steps."""

from _f3_01 import MEAN, READ, tint

from chb.figlib import FULL, figure

STEPS = (("How healthy is an orange?", "no quantity"),
         ("How much vitamin C is in an orange?", "in which one, and in which part of it?"),
         ("How much vitamin C is in the juice of this orange?", "in all of it, or in each millilitre?"),
         ("Which mass of vitamin C is in 100 mL of its juice, an hour after pressing?", "ready to be measured"))


@figure("f3-01-question-ladder", size=(FULL, 2.6), kind="drawing",
        alt="Four boxes, each a step further to the right and longer than the one above. How healthy is an orange: no quantity. How much "
            "vitamin C is in an orange: in which one, and in which part of it. How much vitamin C is in the juice of this orange: in "
            "all of it, or in each millilitre. Which mass of vitamin C is in 100 millilitres of its juice, an hour after pressing: "
            "ready to be measured.")
def question_ladder(c):
    widths = (5.6, 7.6, 10.2, 14.8)
    for i, ((question, gap), w) in enumerate(zip(STEPS, widths, strict=True)):
        x, y = 0.9 * i, -2.0 * i
        last = i == len(STEPS) - 1
        colour = MEAN if last else READ
        c.polygon([(x, y), (x + w, y), (x + w, y + 1.0), (x, y + 1.0)], color=colour, width=1.0, fill=tint(colour, 0.85))
        c.text((x + w / 2, y + 0.5), question, pos="center")
        c.text((x + (0.9 if not last else 0.4) + 0.3, y - 0.45), gap, pos="right", gap=0, color=colour if last else "ink")
        if not last:
            c.arrow((x + 0.45, y), (x + 0.95, y - 0.95), color="muted", width=0.8)
