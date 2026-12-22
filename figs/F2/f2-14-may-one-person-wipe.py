"""F2, Chapter 14, fig:emg-may-wipe. Four questions; yes leads down, one no leads to the door."""

from _f2_14 import BAD, GOOD, door_side, tint, words

from chb.figlib import FULL, figure

ROWS = [("Is it known what it is, and how it harms?", "the label, the data sheet"), ("Is it a small amount for this room?", "a sole of a shoe, not a knee"),
        ("Is the place free of flames and of a strong smell?", "the room around the puddle"), ("Was the person trained for it, and sure?", "the only question about a person")]


@figure("f2-14-may-one-person-wipe", size=(FULL, 2.6), kind="map",
        alt="Four questions in boxes, one under the other. Is it known what it is, and how it harms? Is it a small amount for this room? Is the place free of flames and of a strong smell? Was the person trained for it, and sure? A yes leads down to the next question and after the fourth yes to: this person may wipe, and a second one stays near. A no leads from each question to a door on the right: all leave, one calls.")
def questions(c):
    c.view(0, 13.4, 0.38, 6.95)
    x0, x1, h, d = 0.1, 7.9, 0.98, 1.32
    xd = 11.6
    c.segment((9.45, 6.95 - 0.1 - h / 2), (9.45, 6.95 - 0.1 - h / 2 - 3 * d), color=BAD, width=1.6)
    for i, (q, small) in enumerate(ROWS):
        y = 6.85 - i * d
        c.rounded_rect(x0, y - h, x1, y, 0.12, fill=tint(GOOD, 0.92), color=GOOD, width=1.0)
        c.circle((x0 + 0.42, y - h / 2), 0.25, fill=GOOD, color=None)
        c.text((x0 + 0.42, y - h / 2), r"\textbf{" + str(i + 1) + "}", color="white", gap=0)
        c.text((x0 + 0.88, y - 0.31), r"\strut " + q, pos="right", gap=0, size="footnotesize")
        c.text((x0 + 0.88, y - 0.7), r"\strut " + small, pos="right", gap=0, size="scriptsize", color="mutedtext")
        c.path([(2.4, y - h), (2.4, y - d)], color=GOOD, width=1.6, arrow="->")
        c.text((2.6, y - h - 0.16), r"\strut yes", pos="right", gap=0, size="scriptsize", color=GOOD)
        c.segment((x1, y - h / 2), (9.45, y - h / 2), color=BAD, width=1.6)
        c.text((8.67, y - h / 2 + 0.22), r"\strut no", gap=0, size="footnotesize", color=BAD)
    ym = 6.85 - 1.5 * d - h / 2
    c.path([(9.45, ym), (10.75, ym)], color=BAD, width=1.6, arrow="->")
    y = 6.85 - 4 * d
    c.rounded_rect(x0, y - 1.0, x1, y, 0.12, fill=GOOD, color=None)
    c.text(((x0 + x1) / 2, y - 0.31), r"\strut This person may wipe,", gap=0, size="footnotesize", color="white")
    c.text(((x0 + x1) / 2, y - 0.7), r"\strut and a second one stays near.", gap=0, size="footnotesize", color="white")
    door_side(c, xd, ym - 1.25, h=2.6, w=1.35)
    words(c, xd, ym + 1.8, "All leave,", color=BAD)
    words(c, xd, ym - 1.6, "one calls.", color=BAD)
