"""P3, If you had it once, fig:p3-week-plan. Eight weeks as a table: the question, what to read, what to do with a pencil."""

from _p3 import GIBBS, STRUT, page, tint
from _p3_00 import CONTENT, W

from chb.figlib import FULL, figure

ROWS = [("Whose energy is it?", "1.3, 1.4, 2.2, 2.3", "the signs for ten events"),
        ("What does a table of heats tell?", "3.3, 3.4", "ammonia: its heat at 450 °C"),
        ("Why does no film run back?", "4.1, 4.2, 4.4, 4.5", "coffee: the cup and the room"),
        (r"What is $\Delta G$?", "5.5, 6.1, 6.2", "two bags, two accounts"),
        ("Where do the slopes come from?", "6.3 to 6.5", r"water at 1000 bar: $V\Delta p$"),
        ("What pushes a substance?", "7.1 to 7.3", r"$\mu$ of the oxygen in the air"),
        ("Where does a reaction stop?", "12.1 to 12.4", r"$K$ from one row of a table"),
        ("How much, and how sure?", "13.1 to 13.3, 13.5", "the ammonia of 1923")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.35, 9.25)
H = 0.6
for _, read, _ in ROWS:                   # every section of the plan is there
    for part in read.split(", "):
        for s in part.split(" to "):
            ch, sec = s.split(".")
            assert len(list(CONTENT.glob(f"{int(ch):02d}-*/{int(sec):02d}-*.md"))) == 1, s


@figure("p3-00-week-plan", size=(FULL, 2.15), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week. 1: Whose energy is it? Read 1.3, 1.4, 2.2 and 2.3. The signs for ten events. 2: What does a table of heats tell? 3.3 and 3.4. The heat of the ammonia reaction at 450 degrees. "
            "3: Why does no film run back? 4.1, 4.2, 4.4 and 4.5. Coffee, the cup and the room. 4: What is Delta G? 5.5, 6.1 and 6.2. Two bags, two accounts. 5: Where do the slopes come from? 6.3 to 6.5. Water at 1000 bar. "
            "6: What pushes a substance? 7.1 to 7.3. The chemical potential of the oxygen in the air. 7: Where does a reaction stop? 12.1 to 12.4. The constant from one row of a table. 8: How much, and how sure? 13.1 to 13.3 and 13.5. "
            "The ammonia of 1923.")
def week(c):
    page(c, FULL, 2.15)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.18), STRUT + t, pos="right", size="small", color="mutedtext", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.6 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(GIBBS, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=GIBBS, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
