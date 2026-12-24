"""F7, Chapter 8, fig:wig-error-take-away. The nine movements of water: read as nine vibrations, and sorted."""

from _f7 import RIGHT, SAME, TURN, WRONG, functions, page, row
from _f7_08 import STRETCH, WATER, counted, cross, hook, square, tint

from chb.figlib import FULL, figure


@figure("f7-08-error-forgot-to-take-away", size=(FULL, 2.1), kind="drawing",
        alt="Nine boxes with the rows of the movements of water: A1 three times, A2, B1 twice and B2 three times. Above, with a cross, all nine are called vibrations. Below, with a hook, three boxes are grey with the words z, x and y for travel, three are blue with R z, R y and R x for turning, and only three, A1, A1 and B2, are vibrations.")
def nine(c):
    page(c, FULL, 2.1)
    n = counted("C2v", WATER)
    words = functions("C2v")
    boxes = []
    for r, many in n["rows"][0].items():
        kinds = [("travel", f) for f in ("x", "y", "z") if f in words[r][0].split(", ")] + [("turning", f) for f in ("R_x", "R_y", "R_z") if f in words[r][0].split(", ")]
        kinds += [("vibrations", "")] * (many - len(kinds))
        boxes += [(r, *k) for k in kinds]
    order = {"travel": 0, "turning": 1, "vibrations": 2}
    boxes.sort(key=lambda b: order[b[1]])
    assert len(boxes) == 9 and [b[0] for b in boxes if b[1] == "vibrations"] == ["A1", "A1", "B2"]
    cross(c, (0.6, 4.45))
    hook(c, (0.6, 1.85))
    for y, right in ((4.45, False), (1.85, True)):
        for k, (r, kind, f) in enumerate(boxes):
            x = 1.35 + 1.03 * k + (0.35 * order[kind] if right else 0.35)
            color = {"travel": SAME, "turning": TURN, "vibrations": STRETCH}[kind] if right else STRETCH
            square(c, (x, y - 0.42), (x + 0.92, y + 0.42), color=color, fill=tint(color, 0.8), width=1.0)
            c.label((x + 0.46, y), row(r), pos="center")
            if right:
                c.label((x + 0.46, y + 0.72), f, pos="center", size="small", color="mutedtext") if f else None
        if right:
            for k, kind in enumerate(order):
                c.text((1.35 + 1.03 * (3 * k + 1.5) + 0.35 * k, 0.95), kind, size="small", color=RIGHT if k == 2 else "mutedtext")
        else:
            c.text((6.35, 3.6), "nine vibrations", size="small", color=WRONG)
