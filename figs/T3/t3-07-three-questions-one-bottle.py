"""T3, Chapter 7, fig:cgr-three-questions-one-bottle. Four plastics and three questions in a table."""

from _t3 import BACK, GONE, ROUND, page, says, tint, words
from _t3_07 import SUGAR, YOUNG, best, cane, molar

from chb.figlib import FULL, figure


@figure("t3-07-three-questions-one-bottle", size=(FULL, 3.4), kind="drawing",
        alt="A table. Polyethylene from oil: share of young carbon 0, sugar for 1 kg none, lasts as long as the one from cane. "
            "Polyethylene from cane: 1.00, at least 3.2 kg of glucose, lasts as long as the one from oil. PET with glycol from "
            "plants: 0.20, at least 0.47 kg, still there after 231 days in the sea. Polylactide: 1.00, at least 1.25 kg, still "
            "there after 231 days in the sea.")
def views(c):
    page(c, FULL, 3.4)
    need = SUGAR / (2 * molar("C2H4")), 0.5 * SUGAR / molar("C10H8O4"), SUGAR / (2 * molar("C3H4O2"))
    assert [round(v, 2) for v in need] == [3.21, 0.47, 1.25]
    X = (4.2, 6.75, 9.3, 11.9)
    heads = (["polyethylene", "from oil"], ["polyethylene", "from cane"], ["PET, glycol", "from plants"], ["polylactide"])
    rows = [("1", "from where?", ["share of", "young carbon"], YOUNG, ["0", "1.00", "0.20", "1.00"]),
            ("2", "how much?", ["glucose for 1 kg", "at the best yield"], GONE, ["none", "3.2 kg", "0.47 kg", "1.25 kg"]),
            ("3", "where to?", ["cloth in the sea,", "after 231 days"], ROUND, [["not", "measured"], ["not", "measured"], ["still", "there"], ["still", "there"]])]
    for x, t in zip(X, heads, strict=True):
        words(c, x, 7.9, t)
    for k, (n, q, sub, ink, cells) in enumerate(rows):
        y = 6.1 - 2.05 * k
        c.polygon([(0.2, y - 0.92), (13.25, y - 0.92), (13.25, y + 0.92), (0.2, y + 0.92)], fill=tint(ink, 0.92), color=None, layer=BACK)
        words(c, 0.4, y + 0.55, f"{n}  {q}", pos="right", colour=ink)
        words(c, 0.4, y - 0.25, sub, pos="right", size="small", line=0.36)
        for x, t in zip(X, cells, strict=True):
            words(c, x, y, t)
    says(c, 13.25, 0.45, "computed (rows 1 and 2), measured (row 3)")
