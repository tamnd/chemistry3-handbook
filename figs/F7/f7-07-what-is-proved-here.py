"""F7, Chapter 7, fig:apt-proved. What the chapter proves, what it checks, and what it leans on."""

from _f7_07 import MIRROR, RIGHT, TURN, page, square, tint

from chb.figlib import FULL, figure

HEADS = (("proved on these pages", RIGHT), ("checked, table by table", TURN), ("taken from earlier", MIRROR))
WORDS = (
    (("The mean of the", "characters counts", "what stays."), ("Each set is a sum of rows."), ("The number of things", "is a mean number", "of drawings.")),
    (("The rows stand at", "right angles: fifteen", "tables, by a program,", "and ammonia by hand."), ("The formula for any row", "leans on this.")),
    (("The mean of a pattern is", "changed by no move", "(Chapter 6)."), ("The sum of the diagonal", "does not depend on the", "directions (Chapter 5).")),
)


@figure("f7-07-what-is-proved-here", size=(FULL, 2.3), kind="drawing",
        alt="Three columns. Proved on these pages: the mean of the characters counts what stays, each set is a sum of rows, and the number of things is a mean number of drawings. Checked for fifteen tables: the rows stand at right angles, and the formula leans on this. Taken from earlier chapters: the mean of a pattern is changed by no move, and the sum of the diagonal does not depend on the directions.")
def proved(c):
    page(c, FULL, 2.3)
    for k, ((head, color), parts) in enumerate(zip(HEADS, WORDS, strict=True)):
        x = 0.15 + 4.45 * k
        square(c, (x, 0.2), (x + 4.25, 5.6), color=color, fill=tint(color, 0.93), width=1.2)
        square(c, (x, 4.9), (x + 4.25, 5.6), color=color, fill=tint(color, 0.72), width=1.2)
        c.text((x + 2.12, 5.25), head, size="small")
        y = 4.45
        for part in parts:
            lines = (part,) if isinstance(part, str) else part
            c.circle((x + 0.25, y), 0.06, fill=color, color=None)
            for w in lines:
                c.text((x + 0.42, y), w, pos="right", gap=0, size="small")
                y -= 0.48
            y -= 0.28
