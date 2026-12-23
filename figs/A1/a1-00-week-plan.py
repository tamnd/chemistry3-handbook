"""A1, Before the course with the burette, fig:a1-week-plan. Six evenings as a table: the question, what to read, what to do with a pencil."""

from _a1_00 import ANALYTE, STRUT, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("Who told the bottle its number?", "3.1 to 3.3", "the salt for 25 mL of base"),
        ("Which form is in the flask?", "4.1, 4.2", "the shares of citric acid at pH 5"),
        ("What does each drop do?", "5.1, 5.4", "the last two drops; the dye"),
        ("Why must the pH be 10?", "7.1, 7.2, 7.4", "millilitres of EDTA to hardness"),
        ("Where did the iodine come from?", "8.1, 8.2", "one chain of three reactions"),
        ("When is a solid pure enough?", "9.1, 9.3", "from the mass of a solid to its ion")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.6, 8.45)
H = 0.62


@figure("a1-00-week-plan", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="A table with six rows, one for each evening. 1: Who told the bottle its number? Read 3.1 to 3.3. The salt for 25 mL of base. 2: Which form is in the flask? 4.1 and 4.2. The shares of citric acid at pH 5. "
            "3: What does each drop do? 5.1 and 5.4. The last two drops, and the dye. 4: Why must the pH be 10? 7.1, 7.2 and 7.4. Millilitres of EDTA to hardness. 5: Where did the iodine come from? 8.1 and 8.2. "
            "One chain of three reactions. 6: When is a solid pure enough? 9.1 and 9.3. From the mass of a solid to its ion.")
def week(c):
    page(c, FULL, 1.75)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 4.12), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 3.5 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(ANALYTE, 0.93), color=None)
        c.circle((0.65, y), 0.23, fill=ANALYTE, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
