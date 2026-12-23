"""F5, Chapter 13, Section 5: a stranger at the door, homes for a folder, a number that stays, and what others may do."""

from _f5_13 import (BAD, CHOSEN, FILL, FULL, GOOD, LOST, PAPER, RAW, YELLOW, arrow, card, cross, cuvette, figure, folder, mid, np, page, person, say, screen, sheet, tick, tint,
                    tt)


@figure("f5-13-stranger-at-the-door", size=(FULL, 2.7), kind="drawing",
        alt="On the left a person at a table with a new computer, and the screen says: go, command not found. On the right a sheet with five lines and a minute for each: what is Go, minute 1; which folder do I stand in, minute 4; which of the two files, minute 6; "
            "is it still running, minute 9; is this number right, minute 14.")
def stranger(c):
    page(c, FULL, 2.7)
    person(c, 1.45, 1.35, h=3.0, color=GOOD)
    c.polygon([(0.05, 1.05), (6.0, 1.05), (6.0, 1.4), (0.05, 1.4)], fill="#CDB58F", color="ink", width=1.0)
    for x in (0.4, 5.4):
        c.polygon([(x, 0.05), (x + 0.25, 0.05), (x + 0.25, 1.05), (x, 1.05)], fill="#CDB58F", color="ink", width=1.0)
    screen(c, 3.05, 2.05, 5.75, 3.75)
    say(c, 3.2, 3.3, tt("$ go run"), 2.6)
    say(c, 3.2, 2.8, tt("not found"), 2.6, color=BAD)
    say(c, 2.75, 5.3, "What is Go?", 3, color=GOOD)
    c.arrow((2.7, 5.05), (2.2, 4.5), color=GOOD, width=1.0)
    x0 = 6.5
    c.polygon([(x0, 0.15), (13.35, 0.15), (13.35, 6.7), (x0, 6.7)], fill=PAPER, color="ink", width=1.0)
    say(c, x0 + 0.25, 6.25, "minute", 1.5, color=RAW)
    say(c, x0 + 1.75, 6.25, "what was missing", 5, color=RAW)
    c.segment((x0 + 0.2, 5.9), (13.15, 5.9), color="muted", width=0.8)
    for k, (m, words, cure) in enumerate(((1, "What is Go?", "a list of what one needs"), (4, "Where must I stand?", "the name of the folder"), (6, "Which file is the right one?", "a better name"),
                                          (9, "Is it still running?", "it takes a few seconds"), (14, "Is this number right?", "what should come out"))):
        y = 5.45 - 1.1 * k
        say(c, x0 + 0.5, y, str(m))
        say(c, x0 + 1.75, y, words, 5)
        say(c, x0 + 1.75, y - 0.45, cure, 5, color=CHOSEN)


@figure("f5-13-error-same-computer", size=(FULL, 2.55), kind="drawing",
        alt="Two boxes. On the left, with a cross, a folder with a program, and arrows from the program to three things outside of the folder: a program of other people, a path on the own disk, a value from the memory. On the right, with a tick, the same three things lie "
            "inside the folder: a list of versions, a path from the folder on, a file with the number.")
def same(c):
    page(c, FULL, 2.55)
    for x0, color, head in ((0.05, BAD, "It runs on my computer."), (6.9, GOOD, "It runs from the folder.")):
        card(c, x0, 0.1, x0 + 6.5, 6.35, color=color, fill=tint(color, 0.96))
        say(c, x0 + 0.25, 5.95, head, 5.4, color=color)
    cross(c, 6.1, 5.95)
    tick(c, 12.95, 5.95)
    # left: the program leans on things outside
    folder(c, 0.35, 2.0, w=2.3, h=1.9, color=RAW, fill=tint(RAW, 0.88))
    sheet(c, 1.1, 2.2, w=0.8, h=1.0, kind="written")
    for y, one, two in ((4.75, "another program", "installed long ago"), (2.75, "a path on my disk", tt("/home/me/run3")), (0.95, "a number", "typed by hand")):
        say(c, 3.5, y + 0.23, one, 3)
        say(c, 3.5, y - 0.23, two, 3, color=RAW)
        arrow(c, (1.95, 2.75 + 0.12 * (y - 2.75)), (3.35, y), color=BAD, dash="dashed")
    # right: all inside
    folder(c, 7.15, 0.35, w=6.0, h=5.1, color=GOOD, fill="white")
    sheet(c, 7.45, 1.95, w=0.8, h=1.0, kind="written")
    for y, one, two in ((3.75, "a list of versions", tt("go 1.26")), (2.45, "a path from here on", tt("../data/run3")), (1.15, "a file with it", tt("settings.csv"))):
        sheet(c, 9.35, y - 0.33, w=0.5, h=0.66, kind="written", rows=2)
        say(c, 10.05, y + 0.23, one, 3.1)
        say(c, 10.05, y - 0.23, two, 3.1, color=RAW)
        arrow(c, (8.35, 2.45 + 0.12 * (y - 2.45)), (9.2, y), color=GOOD)


@figure("f5-13-three-homes", size=(FULL, 2.55), kind="drawing",
        alt="A table with three rows: the laptop, a second disk at home, an archive. Three columns: the bag stays in a bus, a fire at home, nobody knows your password. The laptop has a cross in all three. The disk at home has a tick for the bus and a cross for the "
            "fire and for the last column. The archive has three ticks.")
def homes(c):
    page(c, FULL, 2.55)
    xs = (6.3, 9.0, 11.85)
    for x, one, two in ((xs[0], "the bag stays", "in a bus"), (xs[1], "a fire", "at home"), (xs[2], "nobody knows", "your password")):
        mid(c, x, 6.05, one, 2.8)
        mid(c, x, 5.6, two, 2.8)
    rows = ((4.4, "the laptop", (0, 0, 0)), (2.75, "a second disk", (1, 0, 0)), (1.1, "an archive", (1, 1, 1)))
    for k, (y, name, marks) in enumerate(rows):
        c.polygon([(0.05, y - 0.72), (13.4, y - 0.72), (13.4, y + 0.72), (0.05, y + 0.72)], fill=PAPER if k % 2 == 0 else "white", color=None, layer=FILL)
        say(c, 2.0, y + (0.22 if k == 1 else 0), name, 3)
        if k == 1:
            say(c, 2.0, y - 0.24, "at home", 3, color=RAW)
        for x, ok in zip(xs, marks, strict=True):
            tick(c, x, y, r=0.24) if ok else cross(c, x, y, r=0.2)
    # laptop, disk, archive
    c.rounded_rect(0.42, 4.08, 1.68, 4.98, 0.08, color="ink", width=1.1, fill="#3F4754")
    c.polygon([(0.52, 4.17), (1.58, 4.17), (1.58, 4.88), (0.52, 4.88)], fill="white", color="ink", width=0.7)
    c.polygon([(0.2, 3.84), (1.9, 3.84), (1.68, 4.08), (0.42, 4.08)], fill="#9AA3AF", color="ink", width=0.9)
    c.rounded_rect(0.6, 2.35, 1.5, 3.15, 0.1, color="ink", width=1.1, fill=tint(RAW, 0.6))
    c.point((1.3, 2.52), color=GOOD, r=1.6)
    for j in range(3):
        c.rounded_rect(0.45, 0.6 + 0.35 * j, 1.65, 0.9 + 0.35 * j, 0.05, color="ink", width=0.9, fill=tint(CHOSEN, 0.75))
        c.point((1.45, 0.75 + 0.35 * j), color=GOOD, r=1.3)


@figure("f5-13-error-safe-on-my-laptop", size=(FULL, 2.5), kind="drawing",
        alt="A line of ten years with five places. Year 0: the file is on the laptop. Year 2: a new laptop, and the file is on a stick. Year 5: the stick lies in a drawer. Year 7: the work moves, and the old address of the author is dead. Year 10: a question comes, and "
            "nobody has the file. The sheet turns paler from place to place and has a cross at the end.")
def safe(c):
    page(c, FULL, 2.5)
    y = 2.55
    c.arrow((0.4, y), (13.35, y), color=RAW, width=1.5)
    stops = ((0, "the file is", "on the laptop", 0.0), (2, "new laptop,", "file on a stick", 0.3), (5, "the stick is", "in a drawer", 0.55), (7, "a new job, the", "old address ends", 0.75),
             (10, "somebody asks,", "nobody has it", 1.0))
    for k, (year, one, two, pale) in enumerate(stops):
        x = 1.35 + 2.62 * k
        c.circle((x, y), 0.1, color=RAW, width=1.2, fill="white")
        mid(c, x, 2.05, f"year {year}", 2, color=RAW)
        mid(c, x, 1.4, one, 2.6)
        mid(c, x, 0.95, two, 2.6)
        if pale < 1:
            ink = tint(CHOSEN, pale)
            w, h = 0.85, 1.1
            xx, yy = x - w / 2, 3.4
            c.path([(xx, yy), (xx + w, yy), (xx + w, yy + h - 0.25), (xx + w - 0.25, yy + h), (xx, yy + h)], closed=True, color=ink, width=1.4, fill="white")
            for j in range(4):
                c.segment((xx + 0.15, yy + 0.2 + 0.2 * j), (xx + (0.7 if j % 2 else 0.55), yy + 0.2 + 0.2 * j), color=ink, width=1.0)
        else:
            cross(c, x, 3.95, r=0.32)
    mid(c, 6.73, 5.75, "Nothing bad happened in these ten years.", 12, color=LOST)
    mid(c, 6.73, 0.3, "invented", 3, color=RAW)


@figure("f5-13-number-that-stays", size=(FULL, 2.6), kind="drawing",
        alt="Above: a paper has the address of a web page of a group. After twenty years the arrow ends at a door that is crossed out: nobody is here. Below: a paper has the number 10.5281/zenodo.10059024. An arrow leads to a list, and from the list a new arrow leads to "
            "the door where the files are today. The old arrow from the list is grey and broken.")
def number(c):
    page(c, FULL, 2.6)

    def door(x, y, color, fill):
        c.polygon([(x, y), (x + 0.8, y), (x + 0.8, y + 1.45), (x, y + 1.45)], fill=fill, color=color, width=1.4)
        c.point((x + 0.62, y + 0.7), color=color, r=1.7)

    say(c, 0.1, 6.2, "an address", 4, color=BAD)
    sheet(c, 0.2, 4.35, w=1.0, h=1.3, kind="raw")
    say(c, 1.45, 5.0, tt("a-lab.example/files"), 4.2)
    arrow(c, (5.55, 5.0), (10.2, 5.0), color=BAD, dash="dashed")
    mid(c, 7.9, 5.4, "twenty years later", color=RAW)
    door(10.45, 4.3, RAW, "#E5E7EB")
    cross(c, 10.85, 5.0, r=0.33)
    say(c, 11.45, 5.0, "moved", 1.9, color=BAD)
    c.segment((0.05, 3.85), (13.4, 3.85), color="light", width=1.0)
    say(c, 0.1, 3.4, "a number", 4, color=GOOD)
    sheet(c, 0.2, 1.3, w=1.0, h=1.3, kind="raw")
    say(c, 1.45, 2.2, "10.5281/", 2.2)
    say(c, 1.45, 1.75, "zenodo.10059024", 3.1)
    arrow(c, (4.6, 1.95), (5.7, 1.95), color=GOOD)
    card(c, 5.85, 0.9, 8.75, 3.05, color=CHOSEN, fill=PAPER)
    mid(c, 7.3, 2.65, "a list of numbers", 2.8, color=CHOSEN)
    for j in range(3):
        yy = 2.15 - 0.4 * j
        c.segment((6.05, yy), (7.1, yy), color=RAW if j != 1 else GOOD, width=1.5)
        c.arrow((7.25, yy), (8.5, yy), color=RAW if j != 1 else GOOD, width=1.1)
    arrow(c, (8.9, 2.1), (10.2, 2.75), color=RAW, dash="dashed", width=1.0)
    door(10.45, 2.2, RAW, "#E5E7EB")
    say(c, 11.45, 2.9, "in old times", 1.95, color=RAW)
    arrow(c, (8.9, 1.6), (10.2, 0.95), color=GOOD)
    door(10.45, 0.25, GOOD, tint(GOOD, 0.8))
    say(c, 11.45, 0.95, "today", 1.9, color=GOOD)


@figure("f5-13-licence-ladder", size=(FULL, 2.75), kind="drawing",
        alt="Four steps that rise from left to right. Nothing is said: read only, ask for the rest. CC BY-SA: share and change, name the author, give your version the same licence. CC BY: share and change, name the author. CC0: do what you want.")
def ladder(c):
    page(c, FULL, 2.75)
    steps = (("nothing is said", ("read it", "ask for the rest"), RAW, 1.2), ("CC BY-SA", ("share, change", "name the author", "same licence"), CHOSEN, 2.3),
             ("CC BY", ("share, change", "name the author"), CHOSEN, 3.4), ("CC0", ("share, change", "no conditions"), GOOD, 4.5))
    for k, (name, words, color, h) in enumerate(steps):
        x = 0.05 + 3.36 * k
        c.polygon([(x, 0.1), (x + 3.3, 0.1), (x + 3.3, h), (x, h)], fill=tint(color, 0.85), color=color, width=1.3)
        mid(c, x + 1.65, h - 0.4, name, 3.1, color=color)
        for j, w in enumerate(words):
            mid(c, x + 1.65, h + 0.35 + 0.47 * (len(words) - 1 - j), w, 3.2)
    arrow(c, (0.4, 5.0), (5.6, 6.55), color=RAW, width=1.1)
    say(c, 0.4, 6.4, "more is allowed", 4, color=RAW)


@figure("f5-13-check-licence", size=(FULL, 2.7), kind="drawing",
        alt="Five cards. A: a photograph of a red solution, CC BY 4.0, with a name. B: a drawing of a flask, with nothing beside it. C: a photograph of a yellow solution, CC BY-NC 4.0, with a name. D: a drawing of a molecule, CC0. E: a picture of a crystal with the words "
            "free download.")
def check(c):
    page(c, FULL, 2.7)
    cards = (("A", ("photograph", "CC BY 4.0", "by An Example")), ("B", ("drawing", "nothing is said", "")), ("C", ("photograph", "CC BY-NC 4.0", "by Bo Example")), ("D", ("drawing", "CC0", "")),
             ("E", ("picture", "\u201cfree download\u201d", "")))
    for k, (name, words) in enumerate(cards):
        x = 0.05 + 4.5 * k if k < 3 else 2.3 + 4.5 * (k - 3)
        y = 3.55 if k < 3 else 0.1
        card(c, x, y, x + 4.35, y + 3.2, fill="#FBFCFD")
        say(c, x + 0.2, y + 2.8, r"\textbf{" + name + "}")
        for j, w in enumerate(words):
            if w:
                say(c, x + 1.85, y + 2.1 - 0.55 * j, w, 2.5, color="ink" if j == 1 else RAW)
        px, py = x + 0.95, y + 1.3
        if name in "AC":
            c.polygon([(px - 0.75, py - 1.05), (px + 0.75, py - 1.05), (px + 0.75, py + 1.05), (px - 0.75, py + 1.05)], fill="#E9EDF2", color=RAW, width=0.8, layer=FILL)
            cuvette(c, px - 0.3, py - 0.75, w=0.6, h=1.5, fill="#C8452F" if name == "A" else YELLOW)
        elif name == "B":
            c.path([(px - 0.17, py + 0.9), (px - 0.17, py + 0.25), (px - 0.65, py - 0.8), (px + 0.65, py - 0.8), (px + 0.17, py + 0.25), (px + 0.17, py + 0.9)], closed=True, color="ink",
                   width=1.3, fill="white")
            c.segment((px - 0.5, py - 0.45), (px + 0.5, py - 0.45), color="ink", width=1.0)
        elif name == "D":
            for d in (-0.45, 0.45):
                c.segment((px, py + 0.2), (px + 1.1 * d, py - 0.35), color="ink", width=2.0)
                c.circle((px + 1.1 * d, py - 0.35), 0.2, color="ink", width=1.0, fill="white")
            c.circle((px, py + 0.2), 0.32, color="ink", width=1.0, fill="#D9534F")
        else:
            a = np.radians(np.arange(6) * 60 + 30)
            p = [(px + 0.75 * np.cos(t), py + 0.85 * np.sin(t)) for t in a]
            c.polygon(p, fill=tint(CHOSEN, 0.8), color="ink", width=1.1)
            for q in p[::2]:
                c.segment((px, py), q, color="ink", width=0.9)
