"""F3, Chapter 10, fig:odd-causes. Five causes of a far value with their traces, and chance, which leaves none."""

from _f3_10 import FAR, READ, tint

from chb.figlib import FULL, figure

W, H = 3.0, 2.15


def note(c, x, y, words, colour="ink"):
    c.text((x, y), words, pos="right", color=colour, gap=0)


def lines(c, x0, y0):
    """The small notebook page of one card, with its ruled lines."""
    c.polygon([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], fill="#FBF9F3", color="muted", width=0.7)


@figure("f3-10-causes-of-a-far-value", size=(FULL, 3.55), kind="drawing",
        alt="Six cards. A slip of the pen: the display shows 2.895 and the notebook 28.95. A mishap in the run: run 3 gave 24.60 "
            "millilitres, with the note bubble in the tip. The wrong sample: set A has 3.1, 3.0 and 7.9, set B has 7.7, 7.8 and "
            "3.2, and an arrow joins the 7.9 and the 3.2. The instrument: a standard of 5.00 reads 5.01 before and 5.62 after. The "
            "thing itself: the piece gives 9.1, and analysed again 9.3. Chance: run 3 gave 3.9, and nothing is noted.")
def causes(c):
    titles = ("a slip of the pen", "a mishap in the run", "the wrong sample", "the instrument", "the thing itself", "chance")
    at = [(k % 3 * (W + 0.35), -(k // 3) * (H + 0.75)) for k in range(6)]
    for (x, y), t in zip(at, titles, strict=True):
        lines(c, x, y)
        c.text((x + W / 2, y + H + 0.2), t, pos="center")
    # 1: the display and the page
    x, y = at[0]
    c.rounded_rect(x + 0.35, y + 1.2, x + 1.75, y + 1.8, 0.08, width=0.8, fill=tint("ink", 0.85))
    c.label((x + 1.05, y + 1.5), "2.895", pos="center")
    note(c, x + 1.9, y + 1.5, "display")
    note(c, x + 0.72, y + 0.6, "28.95", FAR)
    note(c, x + 1.9, y + 0.6, "notebook")
    c.arrow((x + 1.05, y + 1.12), (x + 1.05, y + 0.82), color="muted", width=0.7)
    # 2: the remark
    x, y = at[1]
    for k, (v, remark) in enumerate((("24.15", ""), ("24.20", ""), ("24.60", "bubble in the tip"))):
        yy = y + 1.7 - 0.5 * k
        note(c, x + 0.2, yy, str(k + 1), "muted")
        note(c, x + 0.5, yy, v, FAR if remark else "ink")
        note(c, x + 1.2, yy, remark, FAR)
    note(c, x + 0.2, y + 0.2, "volumes in mL", "muted")
    # 3: two sets
    x, y = at[2]
    for j, (name, vals) in enumerate((("set A", ("3.1", "3.0", "7.9")), ("set B", ("7.7", "7.8", "3.2")))):
        c.text((x + 0.8 + 1.4 * j, y + 1.8), name, pos="center", color="muted")
        for k, v in enumerate(vals):
            c.text((x + 0.8 + 1.4 * j, y + 1.35 - 0.45 * k), v, pos="center", color=FAR if k == 2 else "ink")
    c.arrow((x + 1.12, y + 0.45), (x + 1.88, y + 0.45), color=FAR, width=0.8, both=True)
    # 4: the standard before and after
    x, y = at[3]
    note(c, x + 0.25, y + 1.7, "standard, known 5.00")
    note(c, x + 0.25, y + 1.2, "read before: 5.01")
    note(c, x + 0.25, y + 0.7, "read after: 5.62", FAR)
    # 5: the same piece again
    x, y = at[4]
    note(c, x + 0.25, y + 1.7, "the others: 3.0 to 3.4")
    note(c, x + 0.25, y + 1.2, "this piece: 9.1", FAR)
    note(c, x + 0.25, y + 0.7, "the same piece again: 9.3", FAR)
    # 6: nothing
    x, y = at[5]
    for k, v in enumerate(("3.3", "3.2", "3.9")):
        yy = y + 1.7 - 0.5 * k
        note(c, x + 0.2, yy, str(k + 1), "muted")
        note(c, x + 0.5, yy, v, FAR if k == 2 else "ink")
    note(c, x + 0.2, y + 0.2, "nothing noted", "muted")
