"""M2, Chapter 14, fig:flp-two-lives. Five solids on one scale of temperature. Each bar changes its colour where the form changes."""

from _m2_14 import COLD, FULL, HOT, MAIN, SECOND, figure, math, page, say, tint

ROWS = (("barium titanate", ((183, 278, 393), None), "shifted a little", (COLD, SECOND, "#6D28D9", HOT)),
        ("tin", ((286.4,), 505.1), "all bonds new", (COLD, HOT)),
        ("sulfur", ((368.7,), 388.4), "all molecules move", (COLD, HOT)),
        ("quartz", ((846.2,), 1143), "turned a little", (COLD, HOT)),
        ("zirconia", ((1443, 2643), None), "shifted in step", (COLD, SECOND, HOT)))
LOW, HIGH = 100, 3123


@figure("m2-14-solids-with-two-lives", size=(FULL, 2.9), kind="graph",
        alt="Five solids as bars on one scale of temperature from minus 173 to about 2700 degrees Celsius. The colour of a bar changes where the solid takes another form: barium titanate three "
            "times, at minus 90, 5 and 120 degrees; tin at 13; sulfur at 96; quartz at 573; zirconia at 1170 and 2370. At the right a few words say what happens.")
def lives(c):
    page(c, FULL, 2.9)

    def at(k):
        return 2.75 + 7.2 * math.log(k / LOW) / math.log(HIGH / LOW)

    for t in (-100, 0, 100, 500, 1000, 2000):
        x = at(t + 273.15)
        c.segment((x, 1.15), (x, 6.35), color="muted", width=0.5, dash="dashed")
        say(c, x, 0.8, f"{t}".replace("-", "\N{MINUS SIGN}"))
    say(c, 6.35, 0.3, "temperature in °C")
    say(c, 10.2, 6.8, "what happens", pos="right", color="mutedtext")
    for j, (name, (steps, end), words, inks) in enumerate(ROWS):
        y = 5.9 - 0.98 * j
        say(c, 2.6, y, name, pos="left")
        say(c, 10.2, y, words, pos="right")
        cuts = [LOW, *steps, end or HIGH]
        for a, b, ink in zip(cuts, cuts[1:], inks, strict=False):
            c.rounded_rect(at(a), y - 0.2, at(b), y + 0.2, 0.02, color="ink", width=0.7, fill=tint(ink, 0.45))
        for k in steps:
            word = f"{k - 273.15:.0f}".replace("-", "\N{MINUS SIGN}") if name != "tin" else "13"
            half = 0.09 * len(word) + 0.04
            left = name == "barium titanate" and k == 278
            x = at(k) - (0.05 if left else 0)
            c.rounded_rect(x - half, y + 0.25, x + half, y + 0.6, 0.02, color=None, fill="white", layer=MAIN)
            say(c, x, y + 0.42, word)
