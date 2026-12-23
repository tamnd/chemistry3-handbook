"""F2, Empty sheets to copy, fig:f2-page-to-copy. The page of a notebook with its eight fields and room to write."""

from _f2_12 import FIELDS, OK, RULE

from chb.figlib import FULL, figure

HIGH = 8.98
ROW = {"date": 1, "aim": 1, "plan": 1.5, "risk": 1, "did": 4, "saw": 2.5, "numbers": 2.5, "think": 1.5}


@figure("f2-99-page-to-copy", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="An empty page of a notebook with eight fields and lines to write on. The fields are " + ", ".join(n.lower() for _, n, _ in FIELDS)
            + ". The fields for what I did, what I saw and the numbers are the largest.")
def page_to_copy(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    x0, x1, y0, y = 0.1, 13.3, 0.05, HIGH + 0.05
    unit = HIGH / sum(ROW.values())
    c.polygon([(x0, y0), (x1, y0), (x1, y), (x0, y)], fill="white", color=None)
    for key, name, _ in FIELDS:
        high = ROW[key] * unit
        lines = round(high / 0.58)
        for i in range(1, lines):
            c.segment((x0 + 2.95, y - i * high / lines), (x1 - 0.2, y - i * high / lines), color=RULE, width=0.7)
        c.text((x0 + 0.15, y - 0.29), r"\strut\textbf{" + name + "}", pos="right", gap=0, size="footnotesize", color=OK)
        y -= high
        if y > y0 + 0.01:
            c.segment((x0, y), (x1, y), width=0.8)
    c.segment((x0 + 2.75, y0), (x0 + 2.75, HIGH + 0.05), width=0.6)
    c.polygon([(x0, y0), (x1, y0), (x1, HIGH + 0.05), (x0, HIGH + 0.05)], width=1.1)
