"""F6, Chapter 10, fig:dye-tea-cloth. The three pieces in the tea and the tray with their dry partners; all three have the same brown."""

from _f6_10 import FULL, GREY, TEA, bold, box, cloth, figure, page, say, tint

NAMES = ("wool", "cotton", "filter")


@figure("f6-10-lab-tea-on-cloth", size=(FULL, 2.2), aspect="auto", kind="apparatus",
        alt="Left: a flat box with brown tea, seen from above, with three pieces of the same brown in it: wool, cotton, filter. Right: a tray with white paper and three white dry pieces with the same names. An arrow with the words one hour and rinse leads from left to right.")
def tea(c):
    page(c, FULL, 2.2)
    box(c, 0.1, 0.8, 6.0, 4.6, GREY, "white", 1.6, r=0.3)
    box(c, 0.3, 1.0, 5.8, 4.4, TEA, tint(TEA, 0.45), 0.8, r=0.2)
    box(c, 7.75, 0.8, 13.35, 4.6, GREY, "#EEF0F3", 1.6, r=0.2)
    box(c, 8.0, 1.05, 13.1, 4.35, "#D1D5DB", "white", 0.8, r=0.05)
    for k, name in enumerate(NAMES):
        for x0, k0 in ((0.6, 0.62), (8.2, 0.99)):
            x = x0 + (1.72 if x0 < 1 else 1.62) * k
            if name == "filter":
                c.circle((x + 0.72, 2.95), 0.74, n=60, color=GREY, fill=tint(TEA, k0), width=0.9)
            else:
                cloth(c, x, 2.25, x + 1.42, 3.65, TEA, k0)
            say(c, x + 0.71, 1.65, name)
    say(c, 3.05, 5.05, bold("in the tea, one hour"), size="small")
    say(c, 10.55, 5.05, bold("dry partners on white paper"), size="small")
    c.arrow((6.2, 2.9), (7.55, 2.9), color="ink", width=1.8)
    say(c, 6.87, 3.3, "rinse")
    say(c, 6.87, 2.5, ["compare"])
    say(c, 6.7, 0.35, "The three pieces have the same brown in this drawing. Your pieces will tell.", color=GREY)
