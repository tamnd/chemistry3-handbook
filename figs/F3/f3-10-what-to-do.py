"""F3, Chapter 10, fig:odd-what-to-do. The steps for a far value, in their order."""

from _f3_10 import FAR, READ, tint

from chb.figlib import FULL, figure

STEPS = (("1  Look for a cause", "notebook, balance, sample, label", "Found: name it. Then repair or leave out."),
         ("2  Measure again", "the same sample, or a new one", "Use the new values with the old ones."),
         ("3  Calculate", "by the rule that you chose before", "With the value, and without it."),
         ("4  Ask what the number is for", "a typical piece, or all together?", "Choose the median or the mean."),
         ("5  Report", "both results, the rule, the cause", "Or the words: no cause was found."))


@figure("f3-10-what-to-do", size=(FULL, 3.5), kind="drawing",
        alt="Five boxes from top to bottom with arrows: look for a cause, measure again, calculate, ask what the number is for, report. Beside each "
            "stands what comes out of it. A bar below all five says: whatever comes out, the value stays in the table.")
def what_to_do(c):
    h, gap = 1.12, 0.42
    low = -4 * (h + gap)
    c.polygon([(0, low - 0.9), (13.2, low - 0.9), (13.2, low - 0.3), (0, low - 0.3)], fill=tint(FAR, 0.8), color=FAR, width=0.8)
    c.text((6.6, low - 0.6), "whatever comes out: the value stays in the table", pos="center", color=FAR, gap=0)
    for k, (head, how, out) in enumerate(STEPS):
        y = -k * (h + gap)
        c.rounded_rect(0, y, 6.0, y + h, 0.1, width=0.8, fill=tint(READ, 0.85), color=READ)
        c.text((0.2, y + 0.76), head, pos="right", gap=0)
        c.text((0.55, y + 0.32), how, pos="right", color="muted", gap=0)
        c.arrow((6.1, y + h / 2), (6.6, y + h / 2), color="muted", width=0.7)
        c.text((6.75, y + h / 2), out, pos="right", gap=0)
        if k:
            c.arrow((3.0, y + h + gap - 0.04), (3.0, y + h + 0.05), color=READ, width=0.9)
