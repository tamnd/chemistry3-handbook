"""F5, Chapter 3, Section 5 and the summary: raw and clean folder, the three mended files, four steps, and the whole way in one line."""

from _f5_03 import CHOSEN, FINE, GOOD, LOST, RAW, STRUT, card, lines, page, run, tint, tt

from chb.figlib import FILL, FULL, figure


def sheet(c, x, y, w=1.1, h=1.4, color="ink", fill="white", rows=5):
    """A sheet of a file with a folded corner. (x, y) is its lower left corner."""
    f = 0.28 * w
    c.polygon([(x, y), (x + w, y), (x + w, y + h - f), (x + w - f, y + h), (x, y + h)], fill=fill, color=color, width=1.1, layer=FILL)
    c.path([(x + w - f, y + h), (x + w - f, y + h - f), (x + w, y + h - f)], color=color, width=0.9)
    for k in range(rows):
        v = y + h - f - 0.12 - k * (h - f - 0.25) / max(rows - 1, 1) * 0.9
        c.segment((x + 0.15 * w, v), (x + 0.8 * w, v), color="muted", width=0.9)


def folder(c, x, y, w, h, name, color):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x + 1.7, y + h), (x + 1.4, y + h + 0.35), (x, y + h + 0.35)], closed=True, color=color, width=1.6, fill=tint(color, 0.9), layer=FILL)
    c.text((x + 0.25, y + h - 0.08), tt(name), pos="right", gap=0, color=color)


def lock(c, x, y, color=RAW):
    c.path([(x - 0.13, y + 0.2), (x - 0.13, y + 0.38), (x, y + 0.48), (x + 0.13, y + 0.38), (x + 0.13, y + 0.2)], color=color, width=1.5, smooth=True)
    c.polygon([(x - 0.22, y - 0.15), (x + 0.22, y - 0.15), (x + 0.22, y + 0.2), (x - 0.22, y + 0.2)], fill=color, color=color, width=0.8)


@figure("f5-03-one-way-street", size=(FULL, 2.0), kind="drawing",
        alt="Left a grey folder raw with three sheets and a lock, read only. An arrow leads to a program, 03-mend, and from there an arrow leads to a blue folder clean with three sheets, which can be made again. No arrow leads back.")
def one_way(c):
    page(c, FULL, 2.0)
    folder(c, 0.15, 1.0, 4.2, 2.9, "raw", RAW)
    folder(c, 9.1, 1.0, 4.2, 2.9, "clean", CHOSEN)
    for k in range(3):
        sheet(c, 0.45 + 1.28 * k, 1.35, color="ink")
        sheet(c, 9.4 + 1.28 * k, 1.35, color=CHOSEN)
    lock(c, 3.95, 3.45)
    c.text((2.25, 0.5), STRUT + "read only: it stays", size=FINE)
    c.text((11.2, 0.5), STRUT + "it can be made again", size=FINE, color=CHOSEN)
    card(c, 5.5, 1.5, 7.95, 3.3, color="ink", width=1.4)
    c.text((6.73, 2.65), STRUT + "a program")
    c.text((6.73, 2.1), tt("03-mend"))
    c.arrow((4.5, 2.4), (5.4, 2.4), color="ink", width=2.0)
    c.arrow((8.05, 2.4), (8.95, 2.4), color="ink", width=2.0)
    c.text((4.95, 2.8), STRUT + "reads", size=FINE)
    c.text((8.5, 2.8), STRUT + "writes", size=FINE)


@figure("f5-03-mended-list", size=(FULL, 2.0), kind="graph",
        alt="Three bars for the three files, on one scale of time from 0 to 80 s. vo201 has 133 readings, ends at 66.0 s, and 13 times were mended. vo401 has 160 readings, ends at 79.5 s, 40 mended. vo604 has 143 readings, ends at 71.0 s, 23 mended. In each bar the mended part begins at 60 s.")
def mended(c):
    page(c, FULL, 2.0)
    x0, u = 1.6, 0.077
    for k, (name, ends, count, bad) in enumerate((("vo201", 66.0, 133, 13), ("vo401", 79.5, 160, 40), ("vo604", 71.0, 143, 23))):
        times, _, mends = run(name)
        assert (round(times[-1], 3), len(times), mends) == (ends, count, bad) and round(times[count - bad], 3) == 60.0
        y = 3.75 - 0.95 * k
        c.text((0.15, y), tt(name), pos="right", gap=0)
        for a, b, colour in ((0, 60, RAW), (60, ends, LOST)):
            c.polygon([(x0 + a * u, y - 0.26), (x0 + b * u, y - 0.26), (x0 + b * u, y + 0.26), (x0 + a * u, y + 0.26)], fill=tint(colour, 0.6), color=colour, width=0.9, layer=FILL)
        c.text((x0 + 30 * u, y), STRUT + f"{count - bad} times as they were", size=FINE)
        c.text((8.15, y), STRUT + f"{count} readings", pos="right", gap=0)
        c.text((10.75, y), STRUT + f"{bad} mended", pos="right", gap=0, color=LOST)
    c.text((8.15, 4.65), STRUT + "in all", pos="right", gap=0, size=FINE)
    c.text((10.75, 4.65), STRUT + "second point out", pos="right", gap=0, size=FINE)
    c.segment((x0, 1.2), (x0 + 80 * u, 1.2), color="ink", width=0.8)
    for t in (0, 20, 40, 60, 80):
        c.segment((x0 + t * u, 1.2), (x0 + t * u, 1.11), color="ink", width=0.6)
        c.text((x0 + t * u, 0.88), str(t), size=FINE, tick=True)
    c.segment((x0 + 60 * u, 1.2), (x0 + 60 * u, 4.35), color=LOST, width=1.1, dash="dashed")
    c.text((x0 + 60 * u, 4.6), STRUT + "one minute", size=FINE, color=LOST)
    c.text((x0 + 40 * u, 0.4), STRUT + "time in s")
    lines(c, 8.15, 0.85, ["Each step in each file is 0.5 s.", "One empty line was left out in each."], step=0.42, size=FINE)


@figure("f5-03-check-raw", size=(FULL, 2.0), kind="drawing",
        alt="Four steps as cards. 1: copy the files into the folder raw and make it read-only. 2: a program reads raw/run.csv and writes clean/run.csv. 3: open raw/run.csv in an editor, delete the last two lines, save. 4: a program reads clean/run.csv and draws the curve.")
def check_raw(c):
    page(c, FULL, 2.0)
    steps = ((["Copy the files", "into the folder"], "raw/", ["Make it read-only."]), (["A program", "reads"], "raw/run.csv", ["and writes", "clean/run.csv"]),
             (["In an editor open"], "raw/run.csv", ["Delete the last", "two lines. Save."]), (["A program", "reads"], "clean/run.csv", ["and draws", "the curve."]))
    for k, (before, name, after) in enumerate(steps):
        x = 0.1 + 3.4 * k
        card(c, x, 0.3, x + 3.05, 4.1)
        c.circle((x + 1.52, 4.55), 0.3, n=40, fill=tint(CHOSEN, 0.85), color=CHOSEN, width=1.1)
        c.text((x + 1.52, 4.55), str(k + 1))
        y = 3.65
        for words in [*before, "=" + name, *after]:
            typed = words[0] == "=" or "/" in words
            c.text((x + 1.52, y), tt(words.lstrip("=")) if typed else STRUT + words, size="" if typed else FINE)
            y -= 0.6
        if k < 3:
            c.arrow((x + 3.08, 2.2), (x + 3.37, 2.2), color="muted", width=1.4)


@figure("f5-03-summary-files", size=(FULL, 1.75), kind="drawing",
        alt="Five boxes in a row with arrows: look, with the six questions; read, a strict reader; ask, what the file does not say; mend, by a program into a new file; and a card beside it. Under them a grey line says that the raw file stays.")
def summary(c):
    page(c, FULL, 1.75)
    steps = (("look", ["six questions,", "five minutes"], CHOSEN), ("read", ["stop at what is", "not understood"], CHOSEN), ("ask", ["unit, setting,", "date, licence"], CHOSEN), ("mend", ["by a program,", "into a new file"], LOST), ("card", ["what is known,", "what is open"], GOOD))
    for k, (name, words, colour) in enumerate(steps):
        x = 0.1 + 2.72 * k
        card(c, x, 1.35, x + 2.4, 4.0, color=colour, fill=tint(colour, 0.93), width=1.3)
        c.text((x + 1.2, 3.5), STRUT + name, size="large", color=colour)
        c.text((x + 1.2, 2.55), STRUT + words[0], size=FINE)
        c.text((x + 1.2, 2.08), STRUT + words[1], size=FINE)
        if k < 4:
            c.arrow((x + 2.42, 2.7), (x + 2.7, 2.7), color="muted", width=1.5)
    c.segment((0.1, 0.95), (13.38, 0.95), color=RAW, width=3.0)
    c.text((6.73, 0.45), STRUT + "all the time: the raw file stays as it came", color=RAW)
