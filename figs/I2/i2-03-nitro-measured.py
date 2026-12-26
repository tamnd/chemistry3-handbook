"""I2, Chapter 3, fig:cis-nitro-measured. The yellow ion of record 2006152 with its distances."""

from _i2_03 import ELEMENT, page, rows, space

from chb.figlib import FULL, figure
from chb.figlib import table as tb


@figure("i2-03-nitro-measured", size=(FULL, 2.85), aspect="auto", kind="molecule-3d",
        alt="On the left the ion as balls and sticks: cobalt in the middle, five nitrogen atoms of ammonia, and above it a nitrogen with two oxygen atoms. On the "
            "right a table: cobalt to the N of the nitrite 192.5, to the four N beside it 195.7 and 195.9, to the N across 198.9, N to O 123.1 "
            "picometres, and the angle Co to N to O 120.2 degrees.")
def nitro_measured(c):
    page(c, FULL, 2.85)
    data, size = rows("2006152"), {"Co": 0.4, "N": 0.3, "O": 0.28}
    middle = next(k for k, r in enumerate(data) if r[0] == "Co")
    n4 = next(k for k, r in enumerate(data) if r[1] == "N4")
    sticks = [(middle, k, "#475569") for k, r in enumerate(data) if r[0] == "N"] + [(n4, k, "#475569") for k, r in enumerate(data) if r[0] == "O"]
    assert len(data) == 9 and len(sticks) == 8
    space(c, (3.0, 3.05), [(p, e, ELEMENT[e], size[e]) for e, _, _, p in data], sticks, 25, 14, 0.0112)
    tb.Table(c, [["Co to N of the nitrite", "192.5"], ["Co to N beside, two", "195.7"], ["Co to N beside, two", "195.9"], ["Co to N across", "198.9"],
                 ["N to O", "123.1"], ["angle Co, N, O", "120.2°"]], head=["what", "pm"], height=0.9, widths=[4.9, 1.9], at=(6.3, 6.85),
             align=["left", "center"])
