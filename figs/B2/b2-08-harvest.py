"""B2, Chapter 8, Section 3 and the lab: the harvest of one chain, the line of all chains, the bent chain, the bill with a mistake, the strip of paper."""

from _b2_08 import ACCENT, COA, ELECTRON, FAT, FULL, GREY, RIGHT, SMALL, WRONG, bar, chain, figure, harvest, page, pair, panel, say, tint, tray
from _b2_plot import Plot


@figure("b2-08-harvest-of-palmitate", size=(FULL, 2.4), kind="drawing",
        alt="A chain of 16 carbon atoms as eight pairs. Seven dashed lines cut between the pairs. Under each cut are a square and a round tray, both full. Under the pairs the sum: seven rounds of 4 are 28, eight acetyl groups of 10 are 80, minus 2 for the handle, together 106 ATP.")
def whole(c):
    page(c, FULL, 2.4)
    x0, w, y = 1.0, 1.4, 5.1
    for k in range(8):
        x = x0 + w * k
        pair(c, x, y, 0.2)
        say(c, x, y + 0.6, "acetyl", size=SMALL, color=ACCENT)
        if k:
            m = x - w / 2
            c.segment((m - 0.42, y), (m + 0.42, y), color=GREY, width=1.2)
            c.segment((m, y - 0.45), (m, y + 0.45), color=WRONG, width=1.4, dash="dashed")
            tray(c, m, 3.95, True, True, 0.23, "")
            tray(c, m, 3.25, True, False, 0.23, "")
    say(c, x0 + 7 * w + 0.55, y, "$-$" + COA, "right", size=SMALL)
    c.segment((0.5, 2.6), (12.9, 2.6), color="#D5D9DE", width=0.8)
    for x, a, b, ink in ((2.6, r"$7 \times 4 = 28$", "seven rounds", ELECTRON), (6.2, r"$8 \times 10 = 80$", "eight acetyl groups", ACCENT), (9.0, "$-2$", "the handle", FAT), (11.6, "106 ATP", "together", "ink")):
        say(c, x, 1.85, a, color=ink)
        say(c, x, 1.25, b, size=SMALL, color="mutedtext")
    for x, t in ((4.35, "+"), (10.2, "=")):
        say(c, x, 1.85, t)


@figure("b2-08-atp-against-length", size=(FULL, 2.7), kind="graph",
        alt="ATP for one molecule against the number of carbon atoms, computed. Crosses for the even chains from 4 to 24 lie on a straight line from 22 to 162. The chain of 16 has 106.")
def length(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.7, 1.2, 12.6, 6.0), (0, 25), (0, 180))
    p.axes(range(0, 25, 4), range(0, 181, 30), "carbon atoms in the chain", "ATP for one molecule", grid=True)
    n = range(4, 25, 2)
    p.points((4, 24), (harvest(4), harvest(24)), GREY, 0.9)
    for k in n:
        a, b = p.at(k, harvest(k))
        for s in (-1, 1):
            c.segment((a - 0.11, b - 0.11 * s), (a + 0.11, b + 0.11 * s), color=ELECTRON, width=1.4)
    a, b = p.at(16, 106)
    say(c, a + 0.25, b - 0.3, "palmitic acid: 106", "right", size=SMALL)
    say(c, *p.at(5, 128), "two more carbon atoms: 14 ATP more", "right", "mutedtext", SMALL)
    say(c, 12.6, 6.35, "computed", "left", "mutedtext", SMALL)


@figure("b2-08-bent-chain", size=(FULL, 3.0), kind="mechanism",
        alt="Above, oleic acid on coenzyme A: 18 carbon atoms, and a cis double bond from carbon atom 9 to 10 with a bend. Below left, after three rounds 12 carbon atoms are left, and the double bond begins at carbon atom 3. Below right, an enzyme has moved it to carbon atom 2 and made it trans.")
def bent(c):
    page(c, FULL, 3.0)
    panel(c, 0.1, 3.75, 13.36, 7.5, "at the start: C9")
    chain(c, 9.3, 6.75, 18, double=9, cis=True, b=0.42, numbers=(1, 3, 5, 7, 9))
    say(c, 1.4, 4.12, "three rounds", "right", RIGHT, SMALL)
    panel(c, 0.1, 0.1, 6.6, 3.6)
    say(c, 0.3, 3.12, "wrong place: C3", "right", "mutedtext", SMALL)
    chain(c, 4.6, 2.75, 12, double=3, cis=True, b=0.38, numbers=(1, 3))
    panel(c, 6.85, 0.1, 13.36, 3.6, "right place: C2")
    c.arrow((1.1, 4.2), (1.1, 3.55), color=RIGHT, width=1.8)
    chain(c, 11.8, 1.75, 12, double=2, b=0.42, numbers=(1, 2, 3))
    c.arrow((6.3, 0.7), (7.2, 0.7), color=RIGHT, width=1.8)
    say(c, 7.4, 0.7, "one enzyme moves it, no tray fills", "right", RIGHT, SMALL)


@figure("b2-08-check-harvest", size=(FULL, 1.95), kind="drawing",
        alt="A bill for a chain of 14 carbon atoms in four lines. A: 7 rounds of 4 ATP, 28. B: 7 acetyl groups of 10 ATP, 70. C: the handle, minus 2. D: together 96 ATP.")
def check(c):
    page(c, FULL, 1.95)
    panel(c, 2.4, 0.15, 11.0, 4.8, "one chain of 14 carbon atoms")
    for k, (a, b, d) in enumerate((("7 rounds", r"$7 \times 4$", "28"), ("7 acetyl groups", r"$7 \times 10$", "70"), ("the handle", "", "$-2$"), ("together", "", "96 ATP"))):
        y = 3.65 - 0.85 * k - (0.15 if k == 3 else 0)
        say(c, 2.75, y, "ABCD"[k], "right", "mutedtext")
        say(c, 3.5, y, a, "right")
        if b:
            say(c, 8.2, y, b)
        say(c, 10.6 if k < 3 else 10.6, y, d, "left")
    c.segment((2.7, 1.5), (10.7, 1.5), width=0.9)


@figure("b2-08-lab-paper-strip", size=(FULL, 1.9), kind="drawing",
        alt="Above, a strip of 16 squares with numbers from 16 on the left to 1 on the right, and a piece with the letters CoA at the right end. A dashed line stands between the squares 2 and 3. Below, a strip of 14 squares with the handle at its new end, and a pair of squares at the side.")
def strip(c):
    page(c, FULL, 1.9)
    s = 0.62

    def squares(x, y, n, first):
        for k in range(n):
            a = (x + s * k, y)
            bar(c, a, (a[0] + s, y + s), FAT, 0.88 if (first - k) % 4 in (1, 2) else 0.72, 0.8)
            say(c, a[0] + s / 2, y + s / 2, str(first - k), size=SMALL)

    def handle(x, y):
        c.rounded_rect(x, y - 0.06, x + 0.95, y + s + 0.06, 0.12, color=ACCENT, fill=tint(ACCENT, 0.85), width=1.1)
        say(c, x + 0.475, y + s / 2, COA, size=SMALL)

    x0 = 0.8
    say(c, x0, 4.4, "before the first cut", "right", "mutedtext", SMALL)
    squares(x0, 3.2, 16, 16)
    handle(x0 + 16 * s + 0.08, 3.2)
    m = x0 + 14 * s
    c.segment((m, 2.95), (m, 4.15), color=WRONG, width=1.6, dash="dashed")
    say(c, m, 2.65, "cut", size=SMALL, color=WRONG)
    say(c, x0, 1.95, "after it", "right", "mutedtext", SMALL)
    squares(x0, 0.75, 14, 16)
    handle(x0 + 14 * s + 0.08, 0.75)
    squares(x0 + 14 * s + 1.75, 0.75, 2, 2)
    say(c, x0 + 15 * s + 1.75, 0.4, "a pair", size=SMALL, color="mutedtext")


@figure("b2-08-lab-count-line", size=(FULL, 2.5), kind="graph",
        alt="ATP against squares, computed. Three rings: 12 squares and 78, 16 and 106, 18 and 120. Three crosses: 8 and 50, 14 and 92, 20 and 134. All lie on one straight line that meets the axis of zero squares at minus 6.")
def count(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.9, 1.2, 12.6, 5.6), (0, 21), (-20, 150))
    p.axes(range(0, 21, 4), (0, 30, 60, 90, 120, 150), "squares in the strip", "ATP", grid=True)
    p.points((0, 21), (-6, 141), GREY, 0.9, "dashed")
    for n in (12, 16, 18):
        c.circle(p.at(n, harvest(n)), 0.13, color=ELECTRON, fill="white", width=1.6)
        say(c, p.u(n) + 0.2, p.v(harvest(n)) - 0.28, f"{n}: {harvest(n)}", "right", size=SMALL)
    for n in (8, 14, 20):
        a, b = p.at(n, harvest(n))
        for t in (-1, 1):
            c.segment((a - 0.11, b - 0.11 * t), (a + 0.11, b + 0.11 * t), color=FAT, width=1.4)
    say(c, p.u(0) + 0.3, p.v(-6) - 0.14, "$-6$", "right", size=SMALL)
    say(c, 12.6, 5.95, "computed, nobody has cut these strips yet", "left", "mutedtext", SMALL)
