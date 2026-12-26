"""O2, Chapter 8, fig:mic-two-doors. The pull of oxygen reaches two carbon atoms through one row of clouds."""

from _o2_08 import FAR, FULL, NEAR, figure, general, go, page, say, tint

H = 2.7
XY = {4: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0)}


@figure("o2-08-two-doors-one-hall", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A long hall with four places in a row: O, C, C and C. Over the three carbon atoms and oxygen lie rounded clouds that touch, and an arrow over them points to oxygen with the word pull. Below the first carbon atom there is an open orange door with the word near, below the last one an open blue door with the word far. "
            "Below the carbon atom in the middle there is a wall. A pair of dots with an arrow stands before each door.")
def hall(c):
    page(c, FULL, H)
    x = {4: 2.6, 1: 5.2, 2: 7.8, 3: 10.4}
    y, floor = 3.6, 2.1
    c.polygon([(1.2, floor), (11.8, floor), (11.8, 6.1), (1.2, 6.1)], fill="#F8FAFC", color=None)
    for n in x:
        for s in (1, -1):
            c.ellipse((x[n], y + 0.62 * s), 1.18, 0.42, fill=tint("#0F6868", 0.8), color="#0F6868", width=0.7) if hasattr(c, "ellipse") else cloud(c, x[n], y + 0.62 * s)
    general(c, "[CH2:3]=[CH:2][CH:1]=[O:4]", x[4], y, xy={k: (v[0] * 2.6, 0) for k, v in XY.items()}, bond=1.0, anchor=4, letters=[1, 2, 3], h={3: "right", 2: "right", 1: "right"})
    go(c, (10.6, 5.35), (2.7, 5.35), "#BE123C", 2.0)
    say(c, 6.6, 5.7, "the pull of the oxygen atom", "#BE123C")
    wall = [(1.2, x[1] - 0.75), (x[1] + 0.75, x[3] - 0.75), (x[3] + 0.75, 11.8)]
    for a, b in wall:
        c.segment((a, floor), (b, floor), color="ink", width=4)
    for a in (1.2, 11.8):
        c.segment((a, floor), (a, 6.1), color="ink", width=4)
    c.segment((1.2, 6.1), (11.8, 6.1), color="ink", width=4)
    for n, colour, name, text in ((1, NEAR, "near", "the C=O carbon"), (3, FAR, "far", "the beta carbon")):
        c.polygon([(x[n] - 0.75, floor), (x[n] - 0.75, floor - 1.0), (x[n] - 0.35, floor - 1.25), (x[n] - 0.35, floor - 0.25)], fill=tint(colour, 0.6), color=colour, width=1.0)
        go(c, (x[n] + 0.12, 1.05), (x[n] + 0.12, 2.55), colour, 1.8)
        for d in (-0.09, 0.09):
            c.circle((x[n] + 0.12 + d, 0.88), 0.06, fill=colour, color=None)
        say(c, x[n], 0.45, r"\textbf{" + name + "}: " + text, colour)
    say(c, x[2], 1.65, "a wall: the alpha carbon", "mutedtext")


def cloud(c, x, y):
    c.rounded_rect(x - 1.26, y - 0.36, x + 1.26, y + 0.36, 0.34, fill=tint("#0F6868", 0.8), color="#0F6868", width=0.7)
