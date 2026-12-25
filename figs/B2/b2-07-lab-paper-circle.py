"""B2, Chapter 7, fig:cit-lab-circle. The sheet of the paper game: six rings, a box and eight steps."""

from _b2_07 import CARBON, FULL, LABEL, SMALL, bend, figure, lines, page, say

H = 3.3


@figure("b2-07-lab-paper-circle", size=(FULL, H), kind="drawing",
        alt="A sheet of paper. In the middle a row of six rings with 1, 2, 3, 4, M and C under them; a coloured counter lies on M. Right of them a large box for carbon dioxide; arrows lead to it from rings 1 and 4. Around the row stand the steps: step 1, lay two guests on M and C; step 2, the OH moves, nothing to do; steps 3 and 4, a counter goes into the box; steps 5 and 6, read the row 3, 2, M, C; step 7, throw the coin; step 8, lay the row on 1 to 4.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.15, 0.15, 13.3, 8.2, 0.15, color="#D5D9DE", width=0.9)
    y = 4.3
    xs = [1.5 + 1.25 * k for k in range(6)]
    for k, (x, t) in enumerate(zip(xs, "1234MC", strict=True)):
        c.circle((x, y), 0.42, color="ink", width=1.1, fill="white")
        c.circle((x, y), 0.3, fill=LABEL if t == "M" else "#E5E7EB", color=CARBON, width=0.8)
        say(c, x, y - 0.7, t)
        if k and k != 4:
            c.segment((xs[k - 1] + 0.42, y), (x - 0.42, y), width=0.9)
    c.rounded_rect(10.3, 3.45, 12.9, 5.15, 0.1, width=1.2)
    say(c, 11.6, 4.3, r"$\mathrm{CO_2}$", size="large")
    bend(c, (xs[0], y + 0.5), (10.9, 5.25), 0.95, LABEL, 1.4)
    bend(c, (xs[3], y - 0.95), (10.9, 3.35), -0.5, LABEL, 1.4)
    say(c, 5.0, 6.2, "step 3", color=LABEL)
    say(c, 8.6, 2.75, "step 4", color=LABEL)
    for x, yy, head, words in ((2.0, 7.7, "Step 1", ("Two guests come", "to M and C.")), (6.7, 7.7, "Step 2", ("Nothing moves", "on the sheet.")),
                               (11.3, 7.7, "Steps 3 and 4", ("Two counters go", "into the box.")), (10.9, 2.1, "Steps 5 and 6", ("Read the row:", "3, 2, M, C.")),
                               (6.4, 2.1, "Step 7", ("Throw the coin.", "Tails turns the row.")), (2.0, 2.1, "Step 8", ("Lay the row", "on 1, 2, 3, 4."))):
        say(c, x, yy, head, color="#0F6868")
        lines(c, x, yy - 0.45, words, size=SMALL, line=0.4)
