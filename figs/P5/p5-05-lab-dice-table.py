"""P5, Chapter 5, fig:hcl-lab-table. Two dice give the turning state of a molecule at 298 K."""

from _p5_05 import FULL, LIGHT, TURN, crowd, figure, page, say, says, tint

H = 3.3
ROWS = ("001111", "122222", "223333", "333444", "444555", "566678")


@figure("p5-05-lab-dice-table", size=(FULL, H), kind="drawing",
        alt="A table with six rows for the first die and six columns for the second die. The fields are, row by row: 0 0 1 1 1 1; 1 2 2 2 2 2; 2 2 3 3 3 3; 3 3 3 4 4 4; 4 4 4 5 5 5; 5 6 6 6 7 8. Beside it stands how many fields each state has: 2, 5, 7, 7, 6, 4, 3, 1, 1.")
def draw(c):
    page(c, FULL, H)
    every = "".join(ROWS)
    n = crowd(LIGHT[1], 298, LIGHT[3])
    assert all(abs(every.count(str(j)) - 36 * n[j]) < 0.75 for j in range(9))
    x0, y0, w, h = 1.7, 6.55, 1.02, 0.86
    say(c, x0 + 3 * w, y0 + 1.25, "second die", pos="center", color="mutedtext")
    say(c, 0.15, y0 - 3 * h + 0.2, "first", color="mutedtext")
    say(c, 0.15, y0 - 3 * h - 0.2, "die", color="mutedtext")
    for k in range(6):
        say(c, x0 + (k + 0.5) * w, y0 + 0.35, f"{k + 1}", pos="center")
        say(c, x0 - 0.35, y0 - (k + 0.5) * h, f"{k + 1}", pos="center")
        for m, j in enumerate(ROWS[k]):
            c.rounded_rect(x0 + m * w, y0 - (k + 1) * h, x0 + (m + 1) * w, y0 - k * h, 0.02, color="muted", width=0.7, fill=tint(TURN, 0.62) if int(j) % 2 else "white")
            say(c, x0 + (m + 0.5) * w, y0 - (k + 0.5) * h, j, pos="center")
    say(c, 9.2, y0 + 0.35, "$J$", pos="center")
    say(c, 10.0, y0 + 0.35, "fields of 36")
    for j in range(9):
        y = y0 - 0.25 - 0.6 * j
        say(c, 9.2, y, f"{j}", pos="center")
        for k in range(every.count(str(j))):
            c.rounded_rect(10.05 + 0.4 * k, y - 0.17, 10.37 + 0.4 * k, y + 0.17, 0.02, color="muted", width=0.6, fill=tint(TURN, 0.62) if j % 2 else "white")
    says(c, 13.2, 0.35, "calculated from the crowd at 298 K, in steps of 1/36")
