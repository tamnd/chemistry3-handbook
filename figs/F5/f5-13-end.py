"""F5, Chapter 13, the lab, two problems, and the whole volume on one page."""

from _f5_13 import CHOSEN, FILL, FULL, GOOD, LOST, PAPER, RAW, YELLOW, arrow, card, cuvette, figure, mid, page, row, runs, say, screen, sheet, tick, tint, tt


@figure("f5-13-lab-rebuild-page", size=(FULL, 2.9), kind="apparatus",
        alt="A table with a computer. The screen shows the one command and seven lines with constants, the last one says: 5 files made. Beside the computer lies a sheet of paper with the first eight signs of the five checksums, and a pencil.")
def lab(c):
    page(c, FULL, 2.9)
    c.polygon([(0.05, 0.1), (13.4, 0.1), (13.4, 0.55), (0.05, 0.55)], fill="#CDB58F", color="ink", width=1.0)
    screen(c, 0.3, 1.2, 8.0, 6.95)
    c.polygon([(2.9, 0.55), (5.7, 0.55), (5.5, 0.72), (3.1, 0.72)], fill="#9AA3AF", color="ink", width=0.8)
    rows = ("$ go run ./F5/cmd/13-rebuild", "", "rate, 48.9 s  K_M   48.7 +- 3.6", "              V     37.7 +- 1.5", "law, 48.9 s   K_M   29.1 +- 2.0", "              V     32.3 +- 1.3",
            "whole runs    K_M   30.2 +- 2.3", "              V     33.0 +- 1.4", "              k_cat  918 +- 39", "", "5 files made")
    for k, words in enumerate(rows):
        row(c, 0.5, 6.55 - 0.49 * k, words, color=CHOSEN if k == 0 else GOOD if k == len(rows) - 1 else "ink", pitch=0.23)
    c.polygon([(8.7, 1.4), (13.35, 1.4), (13.35, 6.3), (8.7, 6.3)], fill=PAPER, color=RAW, width=1.1)
    say(c, 8.9, 5.8, "the first signs", 3.5, color=RAW)
    for k, (s, name) in enumerate((("9702200f", "rates.csv"), ("b141a5d7", "rate.svg"), ("98f9e113", "straight.svg"), ("41372758", "whole.svg"), ("80ad16f9", "table.txt"))):
        y = 5.0 - 0.75 * k
        row(c, 8.85, y, s, pitch=0.19)
        say(c, 10.65, y, name, 2.2, color=RAW)
        tick(c, 13.08, y, r=0.13)
    # a pencil on the table
    c.polygon([(9.3, 0.62), (12.3, 0.62), (12.3, 0.82), (9.3, 0.82)], fill=YELLOW, color="ink", width=0.8)
    c.polygon([(12.3, 0.62), (12.7, 0.72), (12.3, 0.82)], fill="#E9C9A6", color="ink", width=0.8)


@figure("f5-13-problem-lost-paper", size=(FULL, 2.6), kind="drawing",
        alt="A page of a paper with four sentences. 1: the peak at 6.2 minutes has an area of 4.20 millivolt minutes. 2: the signal was fitted with a sum of two decays, and the slower one has k = 0.031 per second. 3: the mean of random trials was 0.84. "
            "4: with boiling points from a database we found 88 joule per mole and kelvin.")
def lost(c):
    page(c, FULL, 2.6)
    c.path([(0.1, 0.1), (13.35, 0.1), (13.35, 6.0), (12.85, 6.5), (0.1, 6.5)], closed=True, color=RAW, width=1.2, fill=PAPER)
    c.path([(12.85, 6.5), (12.85, 6.0), (13.35, 6.0)], color=RAW, width=0.9)
    say(c, 0.5, 6.05, "How we did it", color=RAW)
    for k, (one, two, value) in enumerate((("The peak at 6.2 minutes was integrated.", "Its area was", "4.20 mV min"), ("The signal was fitted with a sum of two decays.", "The slower one has", r"$k = 0.031$ per second"),
                                           ("We averaged random trials.", "The mean was", "0.84"), ("Boiling points were taken from a database.", "The mean entropy was", "88 J/(mol K)"))):
        y = 5.35 - 1.35 * k
        c.circle((0.75, y - 0.22), 0.26, color=CHOSEN, width=1.2, fill="white")
        mid(c, 0.75, y - 0.22, str(k + 1), color=CHOSEN)
        say(c, 1.35, y, one, 8)
        say(c, 1.35, y - 0.48, two, 4, color=RAW)
        c.rounded_rect(9.2, y - 0.6, 13.0, y + 0.15, 0.12, color=CHOSEN, width=1.0, fill="white", layer=FILL)
        mid(c, 11.1, y - 0.22, value, 3.6)


@figure("f5-13-answer-map", size=(FULL, 2.3), kind="drawing",
        alt="The way of the number 0.427 from left to right: a yellow glass cell with a planned 22.1 micromole of dye per litre; a red one after the enzyme; the instrument reads 0.427 when nothing changes any more; the number stands in runs.csv; it goes into each reading "
            "of run 403. An orange question mark stands at the third place: how long did they wait?")
def answer(c):
    page(c, FULL, 2.3)
    r = runs()["403"]
    assert (r.plan, r.endtext) == (22.1, "0.427")
    xs = (0.95, 3.75, 6.6, 9.55, 12.3)
    cuvette(c, xs[0] - 0.35, 2.6, w=0.7, h=1.9)
    cuvette(c, xs[1] - 0.35, 2.6, w=0.7, h=1.9, fill="#C8452F")
    card(c, xs[2] - 0.95, 2.75, xs[2] + 0.95, 4.35, color="ink", fill=tint(RAW, 0.75))
    c.polygon([(xs[2] - 0.7, 3.35), (xs[2] + 0.7, 3.35), (xs[2] + 0.7, 4.05), (xs[2] - 0.7, 4.05)], fill=PAPER, color="ink", width=0.9)
    mid(c, xs[2], 3.7, tt(r.endtext))
    sheet(c, xs[3] - 0.5, 2.85, w=1.0, h=1.3, kind="raw")
    sheet(c, xs[4] - 0.5, 2.85, w=1.0, h=1.3, kind="made")
    for a, b, words in ((xs[0] + 0.5, xs[1] - 0.5, "enzyme"), (xs[1] + 0.5, xs[2] - 1.1, "light"), (xs[2] + 1.1, xs[3] - 0.65, ""), (xs[3] + 0.65, xs[4] - 0.65, "program")):
        arrow(c, (a, 3.5), (b, 3.5), color=CHOSEN)
        if words:
            mid(c, (a + b) / 2, 3.9, words, 1.8, color=CHOSEN)
    for x, one, two in ((xs[0], "planned", "22.1 µmol/L"), (xs[1], "all the dye", "has reacted"), (xs[2], "nothing", "changes now"), (xs[3], tt("runs.csv"), "one number"), (xs[4], "each reading", "of run 403")):
        mid(c, x, 2.05, one, 2.6)
        mid(c, x, 1.6, two, 2.6, color=RAW)
    c.circle((xs[2], 5.2), 0.3, color=LOST, width=1.6, fill="white")
    mid(c, xs[2], 5.2, r"\textbf{?}", color=LOST)
    c.arrow((xs[2], 4.85), (xs[2], 4.42), color=LOST, width=1.2)
    say(c, xs[2] + 0.5, 5.2, "How long did they wait?", 5, color=LOST)
    say(c, 0.05, 0.5, "Four of the five places stand in the files. For the third one a stranger has to ask.", 13.3, color=RAW)


@figure("f5-13-map-of-the-volume", size=(FULL, 3.6), kind="drawing",
        alt="Thirteen boxes. On the left, from an instrument: 3 files, then 6 peaks and 7 waves, then 4 plots and 5 fits. On the right, from a law: 8 small steps, 9 equilibrium, 10 dice. Below them 11 molecules and 12 data of the world. A long box at the bottom, 1 a "
            "program runs and 2 somebody tests it, carries all. A blue frame round the others is 13, one command, and an arrow leads from it to the screen of a stranger.")
def volume(c):
    page(c, FULL, 3.6)
    c.rounded_rect(0.1, 1.5, 13.35, 9.0, 0.3, color=CHOSEN, width=1.8)
    say(c, 0.5, 8.6, "13 one command", color=CHOSEN)

    def box(x, y, n, one, two, color=RAW, w=3.1):
        card(c, x, y, x + w, y + 1.05, color=color, fill=tint(color, 0.93), width=1.2)
        say(c, x + 0.15, y + 0.75, f"{n} {one}", w - 0.2)
        say(c, x + 0.15, y + 0.3, two, w - 0.2, color=RAW)

    say(c, 0.5, 7.85, "from an instrument", 4, color=RAW)
    say(c, 9.75, 8.1, "from a law", 3.4, color=RAW)
    box(0.5, 6.4, 3, "files", "read, never touch")
    box(4.4, 7.05, 6, "peaks", "area and place")
    box(4.4, 5.75, 7, "waves", "the frequency")
    box(9.75, 6.75, 8, "small steps", "how it goes", LOST)
    box(9.75, 5.5, 9, "equilibrium", "where it ends", LOST)
    box(9.75, 4.25, 10, "dice", "what chance does", LOST)
    box(1.9, 3.8, 4, "plots", "people see it", CHOSEN)
    box(5.6, 3.8, 5, "fits", "a constant and \u00b1", CHOSEN)
    arrow(c, (3.65, 7.05), (4.3, 7.5), color=RAW)
    arrow(c, (3.65, 6.8), (4.3, 6.35), color=RAW)
    arrow(c, (2.2, 6.3), (2.9, 4.95), color=RAW)
    arrow(c, (6.4, 5.65), (6.9, 4.95), color=RAW)
    arrow(c, (5.3, 5.65), (4.5, 4.95), color=RAW)
    c.segment((9.4, 7.27), (9.4, 4.45), color=LOST, width=1.0)
    for y in (7.27, 6.02, 4.77):
        c.segment((9.4, y), (9.72, y), color=LOST, width=1.0)
    arrow(c, (9.4, 4.45), (8.8, 4.45), color=LOST, width=1.0)
    box(0.5, 1.8, 11, "molecules", "a program knows them", CHOSEN, w=4.0)
    box(4.75, 1.8, 12, "data of the world", "what others measured", CHOSEN, w=4.0)
    arrow(c, (6.8, 2.95), (7.0, 3.7), color=CHOSEN)
    arrow(c, (2.7, 2.95), (3.1, 3.7), color=CHOSEN)
    screen(c, 10.5, 2.65, 12.4, 3.65)
    mid(c, 11.45, 3.15, tt("30.2"))
    mid(c, 11.45, 1.8, "a stranger", 2.5, color=GOOD)
    arrow(c, (8.8, 3.95), (10.2, 3.3), color=GOOD, width=1.6)
    c.polygon([(0.1, 0.15), (13.35, 0.15), (13.35, 1.2), (0.1, 1.2)], fill=tint(GOOD, 0.88), color=GOOD, width=1.3)
    mid(c, 3.4, 0.68, "1 a program runs", 5)
    c.segment((6.73, 0.15), (6.73, 1.2), color=GOOD, width=1.0)
    mid(c, 10.05, 0.68, "2 somebody tests it", 5)
