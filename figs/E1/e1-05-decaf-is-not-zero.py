"""E1, Chapter 5, fig:tea-decaf. Caffeine in 237 mL of coffee and of decaffeinated coffee, from the page of the FDA (August 2024)."""

from _e1_05 import CAFFEINE, page, quad, ruler, say, tint

from chb.figlib import FULL, figure

ROWS = (("coffee", 75, 165), ("without caffeine", 2, 15))


@figure("e1-05-decaf-is-not-zero", size=(FULL, 1.35), kind="graph",
        alt="Two lying bars in milligrams of caffeine for a cup of 237 mL. Coffee has 75 to 165 mg. Coffee without caffeine has 2 to 15 mg.")
def decaf(c):
    page(c, FULL, 1.35)
    x0, k = 3.3, 0.049
    ruler(c, x0, k, (0, 50, 100, 150), 0.75, 2.75, "mg")
    for i, (name, a, b) in enumerate(ROWS):
        y = 2.3 - 0.95 * i
        say(c, x0 - 0.2, y, name, pos="left")
        quad(c, x0, y - 0.27, x0 + k * b, y + 0.27, fill=tint(CAFFEINE, 0.8), colour=CAFFEINE)
        quad(c, x0, y - 0.27, x0 + k * a, y + 0.27, fill=tint(CAFFEINE, 0.35), colour=CAFFEINE)
        say(c, x0 + k * b + 0.2, y, f"{a} to {b}", pos="right")
