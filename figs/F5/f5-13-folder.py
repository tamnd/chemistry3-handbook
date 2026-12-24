"""F5, Chapter 13, Section 1: a folder that explains itself."""

from _f5_13 import BAD, CHOSEN, FINE, FULL, GOOD, LOST, PAPER, RAW, YELLOW, arrow, card, cross, cuvette, figure, folder, mid, page, row, say, sheet, tint, tt


@figure("f5-13-folder-from-the-drawer", size=(FULL, 2.45), kind="drawing",
        alt="Two folders with the same work. The left one has five entries: final, final2, final_new_really, plot (copy), and a table with only a date as its name. The right one has a page README and three folders: data with what was measured, "
            "programs with what a person wrote, and made with what a program makes.")
def drawer(c):
    page(c, FULL, 2.45)
    card(c, 0.05, 0.1, 6.2, 6.1, fill="#FBFCFD")
    card(c, 6.75, 0.1, 13.4, 6.1, fill="#FBFCFD")
    mid(c, 3.1, 5.7, "the drawer", color=BAD)
    mid(c, 10.07, 5.7, "three places and one page", color=GOOD)
    for k, name in enumerate(("final", "final2", "final_new_really", "plot (copy)", "2024-03-11")):
        y = 4.55 - 0.98 * k
        if k in (0, 1):
            folder(c, 0.5, y, w=0.75, h=0.62, color=LOST)
        else:
            sheet(c, 0.58, y - 0.06, w=0.58, h=0.72, kind="bad", fill="white")
        say(c, 1.6, y + 0.28, tt(name), size="")
    for k, (name, words, color, kind) in enumerate((("README", "says what is what", CHOSEN, "sheet"), ("data", "what a person measured", RAW, "solid"),
                                                    ("programs", "what a person wrote", CHOSEN, "solid"), ("made", "what a program made", "ink", "dashed"))):
        y = 4.4 - 1.22 * k
        if kind == "sheet":
            sheet(c, 7.28, y - 0.1, w=0.62, h=0.8, kind="written")
        else:
            folder(c, 7.15, y - 0.05, w=0.88, h=0.7, color=color, dash=kind, fill="white" if kind == "dashed" else None)
        say(c, 8.35, y + 0.42, tt(name))
        say(c, 8.35, y - 0.02, words, 4.9, color=RAW)


@figure("f5-13-folder-tree", size=(FULL, 3.0), kind="drawing",
        alt="A tree of folders. From the top folder, the repository of the book, one branch leads to data, P4, frere-enzyme with readings.csv, runs.csv and SHA256SUMS, in grey. The other leads to examples with F5 in blue, which holds rebuild and cmd/13-rebuild, "
            "and to the folder made with a broken frame, which holds rates.csv, three plots and table.txt.")
def tree(c):
    page(c, FULL, 3.0)

    def branch(x, y0, ys, x1):
        c.segment((x, y0), (x, min(ys)), color="muted", width=1.0)
        for y in ys:
            c.segment((x, y), (x1, y), color="muted", width=1.0)

    def item(x, y, name, color, kind="folder", dash="solid", note=""):
        if kind == "folder":
            folder(c, x, y - 0.25, w=0.68, h=0.52, color=color, dash=dash, fill="white" if dash == "dashed" else None)
        else:
            sheet(c, x + 0.1, y - 0.3, w=0.46, h=0.6, kind=kind, rows=2)
        say(c, x + 0.88, y, tt(name))
        if note:
            say(c, x + 1.0 + 0.19 * len(name), y, note, color=RAW)
    item(0.1, 7.2, "chemistry3-handbook", "ink", note="the repository of this book")
    branch(0.45, 6.95, (6.35, 4.0), 0.95)
    item(1.0, 6.35, "data/P4/frere-enzyme", RAW, note="what was measured")
    branch(1.35, 6.1, (5.55, 4.85), 1.85)
    item(1.9, 5.55, "extract/readings.csv, extract/runs.csv", RAW, kind="raw")
    item(1.9, 4.85, "SHA256SUMS", RAW, kind="raw", note="the list of their checksums")
    item(1.0, 4.0, "examples", "ink", note="here you type the command")
    branch(1.35, 3.75, (3.2, 1.1), 1.85)
    item(1.9, 3.2, "F5", CHOSEN, note="what a person wrote")
    branch(2.25, 2.95, (2.5, 1.85), 2.75)
    item(2.8, 2.5, "rebuild", CHOSEN, note="the steps, with their tests")
    item(2.8, 1.85, "cmd/13-rebuild", CHOSEN, note="the one command")
    item(1.9, 1.1, "made", "ink", dash="dashed", note="what the command makes")
    c.segment((2.25, 0.85), (2.25, 0.4), color="muted", width=1.0)
    c.segment((2.25, 0.4), (2.75, 0.4), color="muted", width=1.0)
    item(2.8, 0.4, "rates.csv, three plots, table.txt", "ink", kind="made")


@figure("f5-13-map-of-one-number", size=(FULL, 2.6), kind="drawing",
        alt="The way of a number in five stations: a cell with a solution, a table of readings, readings in micromoles, a fit, and a page with K M equals 31. Under the way stand five signs with a cross, the things that get lost: which cell it was, that the first "
            "reading was left out, which constant was used, where the fit began, and that somebody rounded.")
def way(c):
    page(c, FULL, 2.6)
    xs = (1.15, 3.95, 6.75, 9.5, 12.2)
    cuvette(c, xs[0] - 0.33, 4.0, w=0.66, h=1.75, fill=YELLOW)
    c.path([(0.1, 4.7), (xs[0] - 0.36, 4.7)], color="#E3B505", width=2.4)
    c.path([(xs[0] + 0.36, 4.7), (2.1, 4.7)], color="#E3B505", width=1.2)
    sheet(c, xs[1] - 0.55, 4.05, w=1.1, h=1.5, kind="raw", rows=5)
    sheet(c, xs[2] - 0.55, 4.05, w=1.1, h=1.5, kind="made", rows=5)
    c.polygon([(xs[3] - 0.8, 4.05), (xs[3] + 0.8, 4.05), (xs[3] + 0.8, 5.55), (xs[3] - 0.8, 5.55)], fill="white", color="ink", width=1.0)
    c.path([(xs[3] - 0.65, 4.3), (xs[3] - 0.35, 4.85), (xs[3] + 0.05, 5.15), (xs[3] + 0.65, 5.35)], color=CHOSEN, width=1.6, smooth=True)
    for d, e in ((-0.55, 4.55), (-0.2, 4.95), (0.2, 5.22), (0.55, 5.28)):
        c.point((xs[3] + d, e), color=RAW, r=1.8)
    c.polygon([(xs[4] - 0.75, 3.95), (xs[4] + 0.75, 3.95), (xs[4] + 0.75, 5.7), (xs[4] - 0.75, 5.7)], fill="white", color="ink", width=1.0)
    c.label((xs[4], 4.95), r"K_\mathrm{M} = 31", pos="center", size=FINE)
    for k in (5.4, 4.4, 4.2):
        c.segment((xs[4] - 0.55, k), (xs[4] + 0.5, k), color="muted", width=1.0)
    for x, words in zip(xs, ("the cell", "the readings", "micromoles", "the fit", "the page"), strict=True):
        mid(c, x, 6.15, words, color=RAW)
    for k in range(4):
        gap = 1.0
        arrow(c, (xs[k] + gap, 4.35), (xs[k + 1] - gap, 4.35), color="ink")
    for x, two in zip(xs, (("which cell", "it was"), ("the first one", "was left out"), ("which constant", "was used"), ("where it", "began"), ("that somebody", "rounded")), strict=True):
        cross(c, x, 2.85, r=0.2, color=LOST)
        c.segment((x, 3.8), (x, 3.2), color=LOST, width=1.0, dash="dashed")
        mid(c, x, 2.2, two[0], 2.7)
        mid(c, x, 1.75, two[1], 2.7)
    c.segment((0.1, 1.2), (13.36, 1.2), color="muted", width=0.8)
    mid(c, 6.73, 0.65, "Five small things that nobody wrote down. None of them is a mistake.", 13.2, color=LOST)


@figure("f5-13-made-or-measured", size=(FULL, 2.3), kind="drawing",
        alt="Two boxes. The left box is closed with a lock and holds readings, a notebook page and a program: a person measured or wrote them. The right box is open and holds a table and a plot with a broken edge: a program made them. An arrow with the "
            "word command leads from the left box to the right one, and another arrow from the right box to a bin.")
def made(c):
    page(c, FULL, 2.3)
    # the locked box
    c.polygon([(0.2, 1.3), (5.2, 1.3), (5.2, 4.1), (0.2, 4.1)], fill="#EFE7D6", color="ink", width=1.4)
    c.polygon([(0.05, 4.1), (5.35, 4.1), (5.35, 4.55), (0.05, 4.55)], fill="#D9C9A8", color="ink", width=1.4)
    c.path([(2.5, 4.15), (2.5, 4.5), (2.9, 4.5), (2.9, 4.15)], color="ink", width=1.8)
    c.polygon([(2.35, 3.65), (3.05, 3.65), (3.05, 4.2), (2.35, 4.2)], fill="#E0B73A", color="ink", width=1.1)
    for x, kind, words in ((0.6, "raw", "readings"), (2.35, "written", "notebook"), (4.0, "written", "program")):
        sheet(c, x, 2.05, w=0.8, h=1.1 if x != 2.35 else 1.1, kind=kind, rows=4)
        mid(c, x + 0.4, 1.68, words, 1.7, size=FINE)
    mid(c, 2.7, 5.2, "measured or written: once", 5.4, color=RAW)
    mid(c, 2.7, 0.75, "Lock it.", 5, color=RAW)
    # the open box
    c.polygon([(8.0, 1.3), (11.3, 1.3), (11.3, 4.1), (8.0, 4.1)], fill="white", color="ink", width=1.4, dash="dashed")
    c.path([(8.0, 4.1), (7.35, 4.75)], color="ink", width=1.4)
    c.path([(11.3, 4.1), (11.95, 4.75)], color="ink", width=1.4)
    sheet(c, 8.55, 2.05, w=0.8, h=1.1, kind="made", rows=4)
    c.path([(9.95, 2.05), (10.95, 2.05), (10.95, 3.15), (9.95, 3.15)], closed=True, color="ink", width=1.1, dash="dashed", fill="white")
    c.path([(10.1, 2.25), (10.3, 2.65), (10.8, 2.95)], color=CHOSEN, width=1.5, smooth=True)
    mid(c, 8.95, 1.68, "table", size=FINE)
    mid(c, 10.45, 1.68, "plot", size=FINE)
    mid(c, 9.65, 5.2, "made: again and again", 5.4, color=CHOSEN)
    mid(c, 9.65, 0.75, "Empty it often.", 5, color=CHOSEN)
    arrow(c, (5.45, 2.7), (7.8, 2.7), color=CHOSEN, width=2.0)
    mid(c, 6.6, 3.1, "command", 2.2, color=CHOSEN)
    c.path([(12.25, 2.6), (12.42, 1.3), (13.08, 1.3), (13.25, 2.6)], closed=True, color="ink", width=1.2, fill="#D8DDE3")
    c.segment((12.15, 2.72), (13.35, 2.72), color="ink", width=1.6)
    c.path([(11.45, 3.3), (12.2, 3.55), (12.72, 2.95)], color="ink", width=1.3, arrow="->", smooth=True)
    mid(c, 12.6, 0.98, "bin", size=FINE)


PAGE = ["Figure 2 of a paper on an enzyme, made from its readings.", "", "../data/P4/frere-enzyme   the 18 runs, measured in Liege", "F5/rebuild                the programs, with their tests",
        "made                      what the command makes, may go", "", "Stand in the folder examples, and type", "    go run ./F5/cmd/13-rebuild", "You need Go 1.26 and no network.", "",
        "You should see: law, whole runs, K_M 30.2 +- 2.3 umol/L", "", "Text: CC BY-NC-SA 4.0. Programs: MIT.", "Readings: Frere, Verlaine, Matagne 2023, CC BY 4.0,", "10.5281/zenodo.10059024"]


@figure("f5-13-first-page-of-a-folder", size=(FULL, 3.3), kind="drawing",
        alt="A text file with the name README. Its fifteen lines say: Figure 2 of a paper on an enzyme, made from its readings. Then one line for each of three folders. Then the command go run ./F5/cmd/13-rebuild, and that Go 1.26 is needed and no network. "
            "Then: you should see K M 30.2 plus or minus 2.3. Then the licences and the source of the readings. Beside the lines stand five questions: What is this? Where is what? How do I make it? What should come out? What may I do, and whom do I name?")
def first(c):
    page(c, FULL, 3.3)
    pitch, step, x0, top = 0.163, 0.5, 0.25, 7.55
    assert len(PAGE) == 15
    x1 = x0 + 0.3 + pitch * max(map(len, PAGE))
    c.polygon([(x0 - 0.1, 0.12), (x1, 0.12), (x1, 8.2), (x0 - 0.1, 8.2)], fill=PAPER, color="muted", width=0.9)
    mid(c, (x0 + x1) / 2, 7.95, "README", size=FINE, color=RAW)
    groups = (((0, 0), "What is this?"), ((2, 4), "Where is what?"), ((6, 8), "How do I make it?"), ((10, 10), "What should"), ((12, 14), "What may I do,"))
    for k, words in enumerate(PAGE):
        row(c, x0 + 0.05, top - step * (k + 0.1), words, size=FINE, pitch=pitch)
    for n, ((a, b), words) in enumerate(groups):
        ya, yb = top - step * (a + 0.1) + 0.22, top - step * (b + 0.1) - 0.22
        c.polygon([(x0 - 0.02, yb), (x1 - 0.08, yb), (x1 - 0.08, ya), (x0 - 0.02, ya)], fill=tint(CHOSEN, 0.86 if n % 2 == 0 else 0.78), color=None)
        y = (ya + yb) / 2
        c.segment((x1 + 0.05, y), (x1 + 0.3, y), color=CHOSEN, width=1.2)
        say(c, x1 + 0.38, y, f"{n + 1} " + words, 13.46 - x1 - 0.38, color=CHOSEN)
        if n == 3:
            say(c, x1 + 0.68, y - 0.45, "come out?", color=CHOSEN)
        if n == 4:
            say(c, x1 + 0.68, y - 0.45, "whom do I name?", 13.46 - x1 - 0.68, color=CHOSEN)


@figure("f5-13-check-folder", size=(FULL, 2.3), kind="drawing",
        alt="A folder with the name melting-points and seven things in it: film.mp4, the film of the melting tubes; readings.csv, typed by hand from the film; fit.go, a program; note.txt, what happened on the day; table.txt, printed by fit.go; plot.svg, drawn by "
            "fit.go; and plot-with-arrow.svg, the plot, with an arrow that somebody put in with the mouse.")
def check(c):
    page(c, FULL, 2.3)
    folder(c, 0.1, 4.85, w=0.9, h=0.7, color=RAW)
    say(c, 1.25, 5.15, tt("melting-points"))
    items = (("film.mp4", "the film of the tubes"), ("readings.csv", "typed from the film"), ("fit.go", "a program"), ("note.txt", "what happened that day"),
             ("table.txt", "printed by fit.go"), ("plot.svg", "drawn by fit.go"), ("plot-with-arrow.svg", "the plot, and an arrow put in with the mouse"))
    for k, (name, words) in enumerate(items):
        y = 4.35 - 0.64 * k
        c.path([(0.5, 4.8 if k == 0 else y + 0.64), (0.5, y), (0.85, y)], color="muted", width=1.0)
        c.path([(0.95, y - 0.24), (1.35, y - 0.24), (1.35, y + 0.12), (1.23, y + 0.24), (0.95, y + 0.24)], closed=True, color=RAW, width=1.0, fill="white")
        say(c, 1.6, y, tt(name))
        say(c, 5.6, y, words, 7.8, color=RAW)

