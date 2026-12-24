"""F5, Chapter 12, the lab: the two windows on one computer, and the log of the practice server as a picture.

LOG is copied from the run that is printed in the lab. The picture shows its times and does not make them up.
"""

from _f5_12 import CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, Frame, box, dot, page, tint, tt

from chb.figlib import BACK, FULL, figure

LOG = ((0.0, 200, "robots.txt"), (1.0, 200, "water"), (2.0, 200, "salt"), (3.0, 301, "table-salt"), (4.0, 200, "caffeine"), (8.4, 429, "sugar"),
       (9.4, 429, "sugar"), (11.4, 200, "sugar"), (12.4, 429, "ice"), (13.5, 429, "ice"), (15.6, 429, "ice"), (19.7, 429, "ice"), (27.9, 429, "ice"),
       (29.1, 200, "aspirin"), (30.2, 500, "quartz"), (31.2, 404, "vinegar"))
COLOUR = {200: GOOD, 301: CHOSEN, 404: LOST, 429: LOST, 500: LOST}


@figure("f5-12-lab-practice-server", size=(FULL, 2.45), kind="apparatus",
        alt="One computer with two windows. In the left window the practice server writes a line for each question, for example 1.0 s, 200, /record/water. In the right window the asking program prints water H2O 18.015 g/mol. The questions go from right to left and the "
            "answers from left to right. The cable to the network lies beside the computer and is not plugged in.")
def windows(c):
    page(c, FULL, 2.45)
    c.rounded_rect(0.2, 1.15, 13.1, 6.05, 0.2, color="ink", width=1.6, fill="#E2E8F0", layer=BACK)
    for x0, x1, name, colour, rows in (
            (0.5, 6.15, "first window: the server", RAW, ("0.0 s  200  /robots.txt", "1.0 s  200  /record/water", "2.0 s  200  /record/salt")),
            (7.65, 12.8, "second window: you ask", CHOSEN, ("water H2O 18.015", "salt NaCl 58.44", ""))):
        box(c, x0, 1.5, x1, 5.75, color=colour, fill="white", width=1.2)
        box(c, x0, 5.1, x1, 5.75, color=colour, fill=tint(colour), width=1.2)
        c.text((x0 + 0.2, 5.42), STRUT + name, pos="right", gap=0)
        for k, words in enumerate(rows):
            if words:
                c.text((x0 + 0.2, 4.55 - 0.6 * k), STRUT + tt(words), pos="right", gap=0, size=FINE)
    c.arrow((7.5, 3.95), (6.3, 3.95), color=CHOSEN, width=1.5)
    c.arrow((6.3, 2.95), (7.5, 2.95), color=GOOD, width=1.5)
    c.text((6.9, 4.3), STRUT + "ask", size=FINE)
    c.text((6.9, 2.6), STRUT + "answer", size=FINE)
    c.text((3.3, 2.0), STRUT + "Ctrl and C stop it", size=FINE, color="muted")
    c.path([(9.3, 0.55), (10.3, 0.45), (11.2, 0.6), (13.3, 0.5)], color="ink", width=2.0)
    box(c, 8.75, 0.37, 9.3, 0.73, fill=PAPER)
    c.text((8.55, 0.55), STRUT + "the network cable may stay out", pos="left", gap=0)


@figure("f5-12-lab-log-of-the-server", size=(FULL, 3.1), kind="graph",
        alt="The log of the practice server as a graph. The time from 0 to 31 seconds goes to the right, and each address has a row. Sixteen dots, each with its three digits: the page of rules, water, salt and table-salt one second apart, caffeine at 4 s, sugar three times, ice "
            "five times at 12, 14, 16, 20 and 28 s with longer and longer gaps, then aspirin, quartz and vinegar.")
def log(c):
    page(c, FULL, 3.1)
    names = list(dict.fromkeys(name for _, _, name in LOG))
    f = Frame(c, 2.35, 1.25, 10.7, 6.3, (-1.4, 33), (-0.6, len(names) - 0.4))
    f.bottom((0, 5, 10, 15, 20, 25, 30), name="time in the log, in seconds")
    where = {name: len(names) - 1 - k for k, name in enumerate(names)}
    for name, row in where.items():
        x, y = f.at(-1.4, row)
        c.path([(x, y), (x + f.w, y)], color="light", width=0.8, layer=BACK)
        c.text((x - 0.15, y), STRUT + tt(name), pos="left", gap=0, size=FINE)
    before = {}
    for t, status, name in LOG:
        x, y = f.at(t, where[name])
        if name in before:
            c.segment((before[name] + 0.09, y), (x - 0.09, y), color=LOST, width=2.0)
        before[name] = x
        dot(c, (x, y), 0.09, color=COLOUR[status])
        c.text((x, y - 0.27 if t in (9.4, 13.5) else y + 0.27), STRUT + str(status), size=FINE, color=COLOUR[status])
    x0, y = f.at(4, where["caffeine"])
    x1, _ = f.at(7, where["caffeine"])
    c.segment((x0 + 0.09, y), (x1, y), color=GOOD, width=2.0)
    c.text((x1 + 0.12, y + 0.24), STRUT + "the answer takes 3 s", pos="right", gap=0, size=FINE)
    x, y = f.at(23.8, where["ice"])
    c.text((x, y - 0.27), STRUT + "waits 8 s", size=FINE)
    x, y = f.at(17.6, where["ice"])
    c.text((x, y - 0.27), STRUT + "waits 4 s", size=FINE)
