"""B2, Chapter 7, fig:cit-stations. The eight stations of the citric acid cycle, with what goes in and what comes out."""

import math

from _b2_07 import COA, FULL, LABEL, PHOSPHATE, SMALL, carbon, figure, page, say, tray

H = 3.55
X, Y, A, B = 6.73, 4.45, 4.0, 3.15
STATIONS = (("citrate", 6), ("isocitrate", 6), ("2-oxoglutarate", 5), ("succinyl−CoA", 4), ("succinate", 4), ("fumarate", 4), ("malate", 4),
            ("oxaloacetate", 4))


def at(a, k=1.0):
    return X + k * A * math.cos(math.radians(a)), Y + k * B * math.sin(math.radians(a))


@figure("b2-07-eight-stations", size=(FULL, H), kind="mechanism",
        alt="A ring of eight stations, clockwise from the top: citrate and isocitrate with six carbon atoms, 2-oxoglutarate with five, then succinyl coenzyme A, succinate, fumarate, malate and oxaloacetate with four. Numbered arrows join them. At step 1 an acetyl group and water come in. At steps 3 and 4 carbon dioxide and a tray NADH go out. At step 5 GTP goes out, at step 6 a square tray FADH2, at step 7 water comes in, and at step 8 a tray NADH goes out.")
def draw(c):
    page(c, FULL, H)
    # where the arrow of a step starts and ends, so that it does not run through the words
    ends = {1: (103, 80), 2: (49, 33), 3: (11, -11), 4: (-33, -50), 5: (-83, -98), 6: (-127, -147), 7: (-169, -191), 8: (145, 129)}
    for s, (a, b) in ends.items():
        c.path([at(a + (b - a) * k / 20) for k in range(21)], width=1.6, arrow="->")
        p = at((a + b) / 2, 0.86 if s not in (1, 5) else 0.82)
        c.circle(p, 0.23, fill="#0F6868", color="#0F6868")
        c.text(p, rf"\strut {s}", color="white", size=SMALL)
    for k, (name, n) in enumerate(STATIONS):
        x, y = at(67.5 - 45 * k)
        x += (0.35, 0, 0, 0.35, -0.35, 0, 0, -0.35)[k]
        say(c, x, y + 0.17, name)
        for j in range(n):
            carbon(c, x + 0.25 * (j - (n - 1) / 2), y - 0.24, False, 0.085)
    # what comes in and goes out
    c.path([(X - 0.55, 8.75), (X - 0.1, 7.75)], color=LABEL, width=1.6, arrow="->")
    say(c, X - 0.7, 8.7, "acetyl−CoA, " + r"$\mathrm{H_2O}$", "left", LABEL)
    c.path([(X + 0.15, 7.75), (X + 0.55, 8.75)], width=1.2, arrow="->")
    say(c, X + 0.7, 8.7, COA + "−SH", "right")
    for a, ys in ((0, Y), (-41, None)):
        x, y = at(a, 1.04)
        c.path([(x, y), (x + 0.75, y)], width=1.2, arrow="->")
        say(c, x + 0.85, y, r"$\mathrm{CO_2}$", "right")
        tray(c, x + 2.05, y, True, r=0.26)
    x, y = at(-90, 1.03)
    c.path([(x, y), (x, y - 0.6)], color=PHOSPHATE, width=1.3, arrow="->")
    say(c, x, 0.4, "GTP, " + COA + "−SH", color=PHOSPHATE)
    x, y = at(-137, 1.04)
    c.path([(x, y), (x - 0.75, y)], width=1.2, arrow="->")
    tray(c, x - 1.1, y, True, True, r=0.26, words="")
    say(c, x - 1.45, y, r"$\mathrm{FADH_2}$", "left")
    x, y = at(180, 1.04)
    c.path([(x - 0.8, y), (x, y)], width=1.2, arrow="->")
    say(c, x - 0.9, y, r"$\mathrm{H_2O}$", "left")
    x, y = at(136, 1.04)
    c.path([(x, y), (x - 0.75, y)], width=1.2, arrow="->")
    tray(c, x - 1.1, y, True, r=0.26, words="")
    say(c, x - 1.45, y, "NADH", "left")
    say(c, X, Y + 0.25, "eight steps,")
    say(c, X, Y - 0.2, "and back again")
