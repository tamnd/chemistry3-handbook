"""F2, Chapter 9, fig:tlc-summary-plate-says. What one sees on a plate, what it says, and where it is silent."""

from _f2_09 import page
from _f2_09_plate import GLOW, SHADE, mix, oval

from chb.figlib import FULL, figure, tint

GOOD, SILENT = "#2F6F9F", "#A1381B"
ROWS = (((0.72, 0.36), ("Two spots",), ("Nearly always a mixture.",), ("how much there is of each",)),
        ((0.55,), ("One spot",), ("It passed this test.",), ("that it is one substance",)),
        ((), ("No spot",), ("Less than I can see.",), ("that there is nothing",)),
        (("pair",), ("Same height,", "side by side"), ("It may be the same.",), ("that it is the same",)),
        (("far",), ("Another height,", "side by side"), ("It is another substance.",), ("what it is",)))


@figure("f2-09-summary-plate-says", size=(FULL, 3.4), kind="map",
        alt="A table with five rows. Two spots say that it is nearly always a mixture, and not how much there is of each. One spot says that it passed this test, and not that it is one substance. No spot says less than I can see, and not that there is nothing. "
            "The same height side by side says that it may be the same, and not that it is the same. Another height side by side says that it is another substance, and not what it is.")
def plate_says(c):
    page(c, FULL, 3.4)
    top, step, h = 7.75, 1.52, 1.34
    for x, words, colour in ((2.2, "you see", "ink"), (6.85, "you may say", GOOD), (11.3, "the plate does not say", SILENT)):
        c.text((x, 8.25), words, gap=0, color=colour)
    for i, (spots, see, say, silent) in enumerate(ROWS):
        y = top - step * i - h
        c.path([(0.15, y), (1.25, y), (1.25, y + h), (0.15, y + h)], closed=True, fill=GLOW, color="muted", width=0.8)
        for s in ("start", "front"):
            v = y + (0.16 if s == "start" else h - 0.14)
            c.segment((0.23, v), (1.17, v), color="#6B6B6B", width=0.8)
        marks = [(0.7, v) for v in spots] if not spots or isinstance(spots[0], float) else [(0.45, 0.55), (0.95, 0.55 if spots[0] == "pair" else 0.32)]
        for a, v in marks:
            for r, t in ((0.15, 0.4), (0.11, 0.62), (0.07, 0.8)):
                oval(c, (a, y + h * v), r, 0.8 * r, color=None, fill=mix(GLOW, SHADE, t))
        for j, w in enumerate(see):
            c.text((1.5, y + h / 2 + 0.22 * (len(see) - 1) - 0.44 * j), w, pos="right", gap=0, size="small")
        c.path([(4.7, y), (9.0, y), (9.0, y + h), (4.7, y + h)], closed=True, fill=tint(GOOD, 0.87), color=GOOD, width=1.0)
        c.text((6.85, y + h / 2), say[0], gap=0, size="small")
        c.path([(9.2, y), (13.35, y), (13.35, y + h), (9.2, y + h)], closed=True, fill="white", color=SILENT, width=1.0, dash="dashed")
        c.text((11.28, y + h / 2), silent[0], gap=0, size="small")
