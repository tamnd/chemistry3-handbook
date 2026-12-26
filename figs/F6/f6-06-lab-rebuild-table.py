"""F6, Chapter 6, fig:atw-lab-table. A sheet for the fifteen sums: square boxes for the simple weights and a round field for the sum."""

from _f6_06 import CREAM, FULL, GREY, INK, SOURCE, TABLE, W, WOOD, box, figure, page, say


@figure("f6-06-lab-rebuild-table", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A sheet with fifteen lines in two columns. Each line has a name, four square boxes with plus signs between them, an "
            "equals sign and a round field. The line of water is done: 1 and 5.5 stand in the first two boxes and 6.5 in the round "
            "field. All other boxes are empty.")
def lab_rebuild_table(c):
    page(c, FULL, 3.35)
    box(c, 0.05, 0.05, W - 0.05, 8.45, CREAM, WOOD, 0.9)
    for k, (name, printed, atoms) in enumerate(TABLE):
        x0, y = (0.25, 8.1 - 1.02 * k) if k < 8 else (6.95, 8.1 - 1.02 * (k - 8))
        done = name == "water"
        say(c, x0, y, name.replace("hydrogen from stagnant water", "gas from stagnant water"), pos="right", color=INK)
        z = y - 0.5
        for q in range(4):
            x = x0 + 0.1 + 1.15 * q
            box(c, x, z - 0.23, x + 0.72, z + 0.23, "white", SOURCE if done and q < 2 else GREY, 0.9)
            if done and q < 2:
                say(c, x + 0.36, z, ("1", "5.5")[q], color=SOURCE)
            say(c, x + 0.935, z, "+" if q < 3 else "=", color=GREY)
        c.rounded_rect(x0 + 4.75, z - 0.24, x0 + 5.75, z + 0.24, 0.23, color=SOURCE if done else GREY, width=1.0, fill="white")
        if done:
            say(c, x0 + 5.25, z, f"{printed}", color=SOURCE)
    say(c, 6.95, 0.42, "boxes that you do not need stay empty", pos="right", color=GREY)
