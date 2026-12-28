"""T4, Chapter 13: givers and takers of heat by temperature"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GREY, MASS, page, says, words, works

H = 3.25


@figure("t4-13-ladder-of-temperatures", size=(FULL, H), kind="drawing",
        alt="A ladder with eight rungs from 850 °C down to 20 °C. Streams that give heat stand on the left: gas behind a furnace at 850, steam behind a turbine at 150, hot water at 90, cooling water at 40. Jobs that take heat stand on the right: steam for a turbine at 500, boiling juice at 110, warming houses at 60, a fish farm at 20. The heat goes down in a zigzag.")
def f(c):
    page(c, FULL, H)
    c.segment((0.45, 0.4), (0.45, 7.75), width=1.8)
    c.segment((1.75, 0.4), (1.75, 7.75), width=1.8)
    steps = ((850, 7.35, "gas behind a furnace"), (500, 6.45, "steam for a turbine"), (150, 5.4, "steam behind the turbine"), (110, 4.5, "boil juice in a sugar works"),
             (90, 3.45, "hot water"), (60, 2.55, "warm houses"), (40, 1.5, "cooling water"), (20, 0.65, "fish farm"))
    box = {}
    for k, (t, y, text) in enumerate(steps):
        c.segment((0.45, y - 0.24), (1.75, y - 0.24), color=GREY, width=1.2)
        words(c, 1.1, y, f"{t} °C")
        left = k % 2 == 0
        box[t] = firm(c, 4.6 if left else 10.9, y, text, ENERGY if left else MASS, 4.5, 0.62)
    for a, b in ((850, 500), (150, 110), (90, 60), (40, 20)):
        arrow(c, [(6.85, box[a][1]), (8.65, box[b][1])], "energy", width=1.6)
    for a, b in ((500, 150), (110, 90), (60, 40)):
        arrow(c, [(8.65, box[a][1] - 0.16), (6.85, box[b][1] + 0.16)], colour=GREY, dash="dashed")
    words(c, 4.6, 7.95, "gives heat", colour=ENERGY)
    words(c, 10.9, 7.95, "takes heat", colour=MASS)
    says(c, 13.3, 0.12, "our round numbers")
