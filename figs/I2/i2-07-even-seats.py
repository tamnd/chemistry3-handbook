"""I2, Chapter 7, fig:hmp-even-seats. Eight electrons on five even places, and on three low and two high ones."""

from _i2_07 import AIMS, BETWEEN, METAL, boxes, fill, page, say
from chb.figlib import FULL, figure


@figure("i2-07-even-seats", size=(FULL, 2.95), aspect="auto", kind="energy-profile",
        alt="Left, eight d electrons spread over five places of the same height. Right, the shelves of an octahedron: six electrons 0.4 of the gap below the mean and two electrons 0.6 above it. The sum is 6 times 0.4 minus 2 times 0.6, 1.2 gaps below "
            "the even seats.")
def even_seats(c):
    page(c, FULL, 2.95)
    mean, gap_ = 3.75, 3.6
    w = 0.72
    for k in range(5):
        c.rounded_rect(0.7 + k * w, mean - w / 2, 0.7 + (k + 1) * w, mean + w / 2, 0.02, color=METAL, width=1.2, fill="white")
        boxes.spin(c, 0.7 + (k + 0.5) * w, mean, "ud" if k < 3 else "u", height=0.5)
    c.segment((4.3, mean), (12.0, mean), color="muted", width=0.9, dash="dashed")
    low, high = mean - 0.4 * gap_, mean + 0.6 * gap_
    held = fill(8)
    for shelf, y, hue in ((held[0], low, BETWEEN), (held[1], high, AIMS)):
        left = 7.0 - len(shelf) * w / 2
        for k, arrows in enumerate(shelf):
            c.rounded_rect(left + k * w, y - w / 2, left + (k + 1) * w, y + w / 2, 0.02, color=hue, width=1.2, fill="white")
            boxes.spin(c, left + (k + 0.5) * w, y, arrows, height=0.5)
    for y, words, hue in ((high, r"+0.6\,\Delta_\mathrm{o}", AIMS), (low, r"-0.4\,\Delta_\mathrm{o}", BETWEEN)):
        c.arrow((8.75, mean), (8.75, y), color=hue, width=1.4)
        c.label((8.95, (mean + y) / 2), words, pos="right", gap=0, color=hue)
    say(c, 10.75, high, "2 electrons up", pos="right", hue=AIMS)
    say(c, 10.75, low, "6 electrons down", pos="right", hue=BETWEEN)
    say(c, 2.5, 2.9, "eight on even seats", hue="muted")
    c.label((6.73, 0.55), r"6 \times (-0.4\,\Delta_\mathrm{o}) + 2 \times (+0.6\,\Delta_\mathrm{o}) = -1.2\,\Delta_\mathrm{o}", pos="center", gap=0)
