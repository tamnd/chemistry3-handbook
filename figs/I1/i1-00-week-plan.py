"""I1, If you hate lists, fig:i1-week-plan. Six weeks as a table: the question, what to read, what to do with a pencil."""

from _i1_00 import BLUE, STRUT, W, page, tint
from chb.figlib import FULL, figure

ROWS = [("What does a place tell?", "1.1 to 1.3", "two neighbours: what is alike, what not?"),
        ("Which salt can exist?", "2.1, 2.2, 2.5", "the ladder of potassium chloride"),
        ("What falls apart into what?", "3.1 to 3.3", "the map of iodine, with one hill"),
        ("Why does one salt dissolve?", "6.1 to 6.3", "two arrows for strontium sulfate"),
        ("Why is sand a rock?", "8.1 to 8.3", "a formula from corners that meet"),
        ("Would you have bet?", "12.1 to 12.3", "the bet of 1962, before you read on")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.05, 5.4, 7.45)
H = 0.62


@figure("i1-00-week-plan", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="A table with six rows, one for each week. 1: What does a place tell? Read 1.1 to 1.3. Two neighbours: what is alike, what not? 2: Which salt can exist? 2.1, 2.2 and 2.5. The ladder of potassium chloride. "
            "3: What falls apart into what? 3.1 to 3.3. The map of iodine, with one hill. 4: Why does one salt dissolve? 6.1 to 6.3. Two arrows for strontium sulfate. 5: Why is sand a rock? 8.1 to 8.3. "
            "A formula from corners that meet. 6: Would you have bet? 12.1 to 12.3. The bet of 1962, before you read on.")
def week(c):
    page(c, FULL, 1.75)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 4.12), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 3.5 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(BLUE, 0.93), color=None)
        c.circle((0.5, y), 0.23, fill=BLUE, color=None)
        c.text((0.5, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
