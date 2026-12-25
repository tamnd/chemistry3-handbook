"""F6, Chapter 7, fig:krl-lab-shares. A sheet for the bars of the reader, with one bar drawn."""

from _f6_07 import FULL, GREY, INKS, box, figure, page, say, share, tint


# (element, top of the scale, step of the thin lines, step of the numbers)
FIELDS = (("hydrogen", "H", 10, 1, 2), ("oxygen", "O", 48, 4, 8), ("carbon", "C", 48, 4, 12), ("chlorine", "Cl", 120, 10, 20), ("phosphorus", "P", 130, 10, 20))
assert share("oxygen", "oxygen") == 32


@figure("f6-07-milestone-your-shares", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Five empty fields side by side with upright scales: hydrogen from 0 to 10, oxygen from 0 to 48, carbon from 0 to 48, "
            "chlorine from 0 to 120, phosphorus from 0 to 130. In the field of oxygen one bar of the height 32 is drawn. Under each "
            "field a line for the brick.")
def milestone_your_shares(c):
    page(c, FULL, 2.85)
    low, high = 1.1, 6.4
    for k, (name, sign, top, step, mark) in enumerate(FIELDS):
        x0, x1 = 0.62 + 2.7 * k, 2.6 + 2.7 * k
        for m in range(0, top + 1, step):
            y = low + (high - low) * m / top
            c.segment((x0, y), (x1, y), color=tint(GREY, 0.55 if m % mark == 0 else 0.8), width=0.5)
            if m % mark == 0:
                say(c, x0 - 0.1, y, str(m), pos="left", color=GREY)
        c.path([(x0, high + 0.1), (x0, low), (x1, low)], color=GREY, width=1.2)
        say(c, (x0 + x1) / 2, 6.8, name, color=INKS[sign])
        say(c, x0 - 0.35, 0.45, "brick:", pos="right", color=GREY)
        c.segment((x0 + 0.65, 0.3), (x1, 0.3), color=GREY, width=0.8)
        if name == "oxygen":
            box(c, x0 + 0.1, low, x0 + 0.45, low + (high - low) * 32 / top, tint(INKS["O"], 0.6), INKS["O"], 1.0)
