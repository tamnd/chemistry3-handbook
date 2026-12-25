"""B2, Chapter 7, fig:cit-check-turn. The bill of one turn with four empty boxes."""

from _b2_07 import COA, FULL, figure, page, road, say, tray

H = 2.55


@figure("b2-07-check-one-turn", size=(FULL, H), kind="graph",
        alt="A bill. Left, what goes in: one acetyl coenzyme A, three empty round trays, one empty square tray, GDP with phosphate, two water. In the middle a ring with an arrow. Right, what comes out: an empty box before carbon dioxide, before NADH, before FADH2 and before GTP, and one coenzyme A with its H.")
def draw(c):
    page(c, FULL, H)
    ys = [5.35 - 0.95 * k for k in range(5)]
    say(c, 2.6, 6.15, "goes in", color="mutedtext")
    say(c, 10.8, 6.15, "comes out", color="mutedtext")
    for y, n, t in zip(ys, "11312", ("acetyl−CoA", "GDP and " + r"$\mathrm{P_i}$", r"$\mathrm{NAD^+}$", "FAD", r"$\mathrm{H_2O}$"), strict=True):
        say(c, 1.4, y, n, "left")
        say(c, 1.7, y, t, "right")
    tray(c, 3.7, ys[2], False, r=0.27, words="")
    tray(c, 3.7, ys[3], False, True, r=0.27, words="")
    for k in range(4):
        road(c, 6.7, 3.45, 1.35, 130 - 90 * k, 55 - 90 * k, width=1.8)
    say(c, 6.7, 3.45, "one turn")
    c.arrow((4.3, 3.45), (5.1, 3.45), width=1.4)
    c.arrow((8.3, 3.45), (9.1, 3.45), width=1.4)
    for y, t in zip(ys, (COA + "−SH", "GTP", "NADH", r"$\mathrm{FADH_2}$", r"$\mathrm{CO_2}$"), strict=True):
        if "SH" in t:
            say(c, 10.35, y, "1", "left")
        else:
            c.rounded_rect(9.6, y - 0.32, 10.45, y + 0.32, 0.06, width=1.1, fill="white")
        say(c, 10.7, y, t, "right")
    tray(c, 12.6, ys[2], True, r=0.27, words="")
    tray(c, 12.6, ys[3], True, True, r=0.27, words="")
