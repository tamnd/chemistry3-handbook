"""F5, Chapter 3, Section 1: six questions for a new file, a value that jumps out in a window, the number of lines, and a cup."""

from _f5_03 import CHOSEN, FINE, LOST, RAW, READINGS, STRUT, TIMES, Plot, code, cup, lines, number, page, text_of, tint

from chb.figlib import FILL, FULL, figure

FILE = text_of("data", "F5", "frere-raw", "raw", "vo201.csv")
PLACE, WRONG = 38, 0.0972                      # the reading that we changed, and what we wrote
CHANGED = [WRONG if k == PLACE else y for k, y in enumerate(READINGS)]
FIRST, WIDTH = 29, 20                          # the window on the right: from the 30th reading, twenty of them
assert READINGS[PLACE] == 0.0927 and FILE[PLACE + 10].endswith(";0.0927")


def share(values, first, width):
    """The size of the fault as a part of the height of the window."""
    part = values[first:first + width]
    return (WRONG - READINGS[PLACE]) / (max(part) - min(part))


assert 0.04 < share(CHANGED, 0, 133) < 0.045 and 0.2 < share(CHANGED, FIRST, WIDTH) < 0.3


@figure("f5-03-look-first-list", size=(FULL, 2.3), kind="drawing",
        alt="Left, six questions with numbers. Right, the file with the same numbers at the places where the answers are: 1 at its whole length of 145 lines, 2 at the first lines, 3 at the last lines, "
            "4 at a semicolon and at a point, 5 at the readings 0.0534 and 0.1598, 6 at a line with a semicolon only and at 1.100.000.")
def look_first(c):
    page(c, FULL, 2.3)
    asks = ("How many lines?", "How do the first ten look?", "How do the last ten look?", "Which sign between the fields?", "And which decimal sign?",
            "The smallest and largest value?", "Which fields are no numbers?")
    y = 5.35
    k = 0
    for words in asks:
        if not words.startswith("And"):
            k += 1
            number(c, 0.35, y, k)
        c.text((0.8, y), STRUT + words, pos="right", gap=0)
        y -= 0.52 if words.startswith("Which sign") else 0.82
    shown = [FILE[0], "...", FILE[9], FILE[10], FILE[11], "...", FILE[142], FILE[143], FILE[144]]
    x, w, step, top = 7.6, 4.1, 0.52, 5.7
    marks = {(3, 8, 8): CHOSEN, (3, 9, 14): LOST, (6, 10, 15): LOST, (7, 0, 0): "#6B7280", (8, 0, 4): "#6B7280"}
    low = code(c, x, top, shown, w, step=step, marks=marks)
    at = [top - 0.12 - step * (j + 0.5) for j in range(9)]
    c.brace((x - 0.1, low), (x - 0.1, top), amplitude=5)
    number(c, x - 0.62, (low + top) / 2, 1)
    r = x + w
    c.brace((r + 0.1, top), (r + 0.1, at[4] - 0.2), amplitude=4)
    number(c, r + 0.6, (top + at[4] - 0.2) / 2, 2)
    c.brace((r + 0.1, at[6] + 0.2), (r + 0.1, low), amplitude=4)
    number(c, r + 0.6, (at[6] + 0.2 + low) / 2, 3)
    number(c, x + 3.65, at[3], 4)
    c.segment((x + 3.4, at[3]), (x + 3.08, at[3]), color="muted", width=0.7)
    number(c, x + 3.65, at[6], 5)
    number(c, x + 3.65, at[8], 6)
    c.text((x + w / 2, 0.38), STRUT + "145 lines in all", size=FINE, color=RAW)


def window(c, box, first, width, xticks, yticks, words):
    part = CHANGED[first:first + width]
    low, high = min(part), max(part)
    room = 0.05 * (high - low)
    times = TIMES[first:first + width]
    pad = 0.02 * (times[-1] - times[0])
    p = Plot(c, box, (times[0] - pad, times[-1] + pad), (low - room, high + room))
    return p, list(zip(times, part, strict=True)), words, xticks, yticks


@figure("f5-03-find-the-odd-one", size=(FULL, 2.3), kind="graph",
        alt="Two graphs of absorbance against time with measured points. Left, all 133 readings from 0 to 66 s, a smooth rising curve with a hardly visible tooth near 19 s. Right, twenty readings from 14.5 to "
            "24 s, where the point at 19.0 s lies above the line of the others.")
def odd_one(c):
    page(c, FULL, 2.3)
    p, points, *_ = window(c, (1.35, 1.1, 6.45, 5.1), 0, 133, None, None, "")
    x0, y0 = p.at(TIMES[FIRST] - 0.25, p.ys[0])
    x1, y1 = p.at(TIMES[FIRST + WIDTH - 1] + 0.25, p.ys[1])
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(CHOSEN, 0.85), color=None, layer=FILL)
    p.axes((0, 20, 40, 60), (0.06, 0.08, 0.10, 0.12, 0.14, 0.16)[:5], "time in s", "absorbance", fy="{:.2f}".format)
    p.dots(points, r=0.85, color="ink")
    c.text((6.4, 1.45), STRUT + "all 133", pos="left", gap=0, size=FINE)
    q, points, *_ = window(c, (8.3, 1.1, 13.3, 5.1), FIRST, WIDTH, None, None, "")
    q.axes((16, 18, 20, 22, 24), (0.085, 0.090, 0.095, 0.100), "time in s", "absorbance", fy="{:.3f}".format)
    q.dots(points, r=1.7, color="ink")
    c.text((13.25, 1.45), STRUT + "twenty of them", pos="left", gap=0, size=FINE)
    c.arrow((6.6, 3.1), (7.05, 3.1), color=CHOSEN, width=1.6)
    c.text((3.9, 5.43), STRUT + "4 \\% of the height", size=FINE, pos="right", gap=0)
    c.text((10.85, 5.43), STRUT + "about a quarter", size=FINE, pos="right", gap=0)


@figure("f5-03-line-count-tells", size=(FULL, 2.75), kind="graph",
        alt="Above, a fence: 66 s divided by half a second gives 132 steps, and 132 steps need 133 posts. Below, two graphs that look alike. Left the raw file with 133 readings, right a copy with 132, in which one "
            "line is lost. The left one ends at 66.0 s, the right one at 65.5 s.")
def line_count(c):
    page(c, FULL, 2.75)
    for k in range(5):
        c.segment((0.6 + 0.9 * k, 5.75), (0.6 + 0.9 * k, 6.45), color=CHOSEN, width=2.2)
        c.segment((9.2 + 0.9 * k, 5.75), (9.2 + 0.9 * k, 6.45), color=CHOSEN, width=2.2)
    c.segment((0.6, 6.15), (4.5, 6.15), color="muted", width=1.0)
    c.segment((8.9, 6.15), (12.8, 6.15), color="muted", width=1.0)
    c.text((6.7, 6.42), STRUT + "66.0 s / 0.5 s = 132 steps")
    c.text((6.7, 5.95), STRUT + "132 steps need 133 posts", color=CHOSEN)
    for x, words in ((0.6, "0"), (1.5, "0.5"), (2.4, "1.0"), (3.3, "1.5"), (4.2, "2.0"), (9.2, "64.0"), (10.1, "64.5"), (11.0, "65.0"), (11.9, "65.5"), (12.8, "66.0")):
        c.text((x, 5.47), words, size=FINE, tick=True)
    lost = 70
    for x, values, words in ((1.3, READINGS, "the raw file: 133 readings"), (8.2, READINGS[:lost] + READINGS[lost + 1:], "a copy: 132 readings")):
        p = Plot(c, (x, 1.05, x + 5.0, 4.4), (-1, 69), (0.045, 0.165))
        p.axes((0, 20, 40, 60), (0.06, 0.10, 0.14), "number of the line times 0.5 s", "", fy="{:.2f}".format)
        p.dots([(0.5 * k, y) for k, y in enumerate(values)], r=0.85, color="ink")
        c.text((x + 2.6, 4.7), STRUT + words, color=LOST if len(values) == 132 else "ink")
        u, v = p.at(0.5 * (len(values) - 1), values[-1])
        c.arrow((u + 0.02, v - 1.15), (u, v - 0.14), color="muted", width=1.0)
        c.text((5 + x, v - 1.4), STRUT + f"ends at {0.5 * (len(values) - 1):.1f} s", pos="left", gap=0, size=FINE)
    assert len(READINGS[:lost] + READINGS[lost + 1:]) == 132


@figure("f5-03-check-odd", size=(4.25, 2.15), kind="drawing",
        alt="A sheet with eleven lines. The names are time_min and temp_C. The rows are 0;48.2, 1;47.1, 2;46.0, 3;49.4, 4;43.9, then 5;42,9 with a comma, 6;41.9, 7;40.9, 7;40.0 and 9;39.1. Beside it stands a cup of warm water.")
def check_odd(c):
    page(c, 4.25, 2.15)
    rows = text_of("examples", "F5", "data", "03-ten-lines.csv")[1:]
    assert len(rows) == 11
    code(c, 0.3, 5.3, rows, 4.3, step=0.45)
    x = 7.8
    cup(c, x, 1.2, 2.5, 2.2, 0.75, "#D8E6F2")
    c.path([(x + 1.24, 2.95), (x + 1.95, 2.9), (x + 1.95, 1.9), (x + 1.17, 1.95)], color="ink", width=1.0, smooth=True)
    for d in (-0.55, 0.05, 0.65):
        c.path([(x + d, 3.65), (x + d + 0.16, 3.95), (x + d - 0.1, 4.25), (x + d + 0.08, 4.6)], color="muted", width=0.9, smooth=True)
    lines(c, 6.2, 0.75, ["water, one reading", "each minute"], step=0.42, size=FINE)
