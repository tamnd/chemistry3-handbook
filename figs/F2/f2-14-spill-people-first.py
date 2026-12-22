"""F2, Chapter 14, fig:emg-people-first. Four pictures: say it aloud, step back, look after people, then the thing."""

from _f2_14 import CLOTH, GOOD, SPILL, WAY, blob, bubble, person, shards, tint, words

from chb.figlib import FULL, figure

UP = [(0.12, 0.7), (0.2, 0.86), (0.17, 1.0)]
DOWN = [(-0.12, 0.7), (-0.17, 0.56), (-0.14, 0.44)]


@figure("f2-14-spill-people-first", size=(FULL, 2.45), kind="drawing",
        alt="Four pictures in a row. 1, Say it aloud: a person beside a broken bottle calls Acetone, by the window. 2, Step back: two people move away from the puddle. 3, Look after people: a helper stands with another person and one holds a phone. 4, Then the thing: the person in charge looks at the puddle, and the others are gone.")
def order(c):
    c.view(0, 13.4, 0, 6.19)
    f, w = 0.95, 3.2
    for i, head in enumerate(("Say it aloud", "Step back", "Look after people", "Then the thing")):
        x = 0.1 + i * 3.35
        c.rounded_rect(x, 0.72, x + w - 0.05, 5.3, 0.14, fill=tint(GOOD if i < 3 else SPILL, 0.93), color=GOOD if i < 3 else SPILL, width=1.0)
        c.circle((x + 0.32, 5.75), 0.26, fill=GOOD if i < 3 else SPILL, color=None)
        c.text((x + 0.32, 5.75), r"\textbf{" + str(i + 1) + "}", color="white", gap=0)
        c.text((x + 0.7, 5.75), r"\strut " + head, pos="right", gap=0)
        c.segment((x + 0.1, f), (x + w - 0.15, f), width=0.8)
    # 1
    person(c, 0.85, f, 2.6, cloth=CLOTH[0], arms=[DOWN, UP])
    blob(c, 2.3, f + 0.05, 0.75, 0.13)
    shards(c, 2.2, f + 0.05, 0.75)
    bubble(c, 1.72, 4.45, 2.4, 1.36, ["Acetone!", "A full bottle,", "by the window!"], (1.05, 3.55), size="scriptsize")
    # 2
    x = 3.45
    blob(c, x + 0.75, f + 0.05, 0.62, 0.12)
    shards(c, x + 0.72, f + 0.05, 0.65)
    person(c, x + 1.75, f, 2.5, cloth=CLOTH[1], arms=[DOWN, [(0.12, 0.7), (0.17, 0.56), (0.14, 0.44)]])
    person(c, x + 2.62, f, 2.6, cloth=CLOTH[3], arms=[DOWN, [(0.12, 0.7), (0.17, 0.56), (0.14, 0.44)]])
    c.path([(x + 0.6, 4.2), (x + 2.7, 4.2)], color=WAY, width=1.8, arrow="->")
    # 3
    x = 6.8
    person(c, x + 0.62, f, 2.5, cloth=CLOTH[2], arms=[[(-0.12, 0.7), (-0.05, 0.56), (0.05, 0.6)], [(0.12, 0.7), (0.1, 0.55), (0.0, 0.55)]])
    person(c, x + 1.33, f, 2.65, cloth=CLOTH[0], arms=[[(-0.12, 0.7), (-0.2, 0.64), (-0.25, 0.7)], [(0.12, 0.7), (0.17, 0.56), (0.14, 0.44)]])
    person(c, x + 2.35, f, 2.6, cloth=CLOTH[3], arms=[DOWN, [(0.12, 0.7), (0.21, 0.72), (0.13, 0.86)]])
    c.rounded_rect(x + 2.35 + 0.3, f + 2.17, x + 2.35 + 0.42, f + 2.52, 0.03, fill="ink", color=None)
    words(c, x + 1.6, 4.35, ["Is somebody hurt?", "Then help is called."], size="scriptsize", step=0.4)
    # 4
    x = 10.15
    blob(c, x + 2.1, f + 0.05, 0.7, 0.13)
    shards(c, x + 2.05, f + 0.05, 0.7)
    person(c, x + 0.75, f, 2.65, cloth="#6B7280", arms=[DOWN, [(0.12, 0.7), (0.2, 0.6), (0.3, 0.64)]])
    words(c, x + 1.6, 4.35, ["Who is in charge", "decides what is done."], size="scriptsize", step=0.4)
    c.path([(0.3, 0.32), (13.1, 0.32)], color="muted", width=1.2, arrow="->")
    c.polygon([(5.3, 0.1), (8.1, 0.1), (8.1, 0.55), (5.3, 0.55)], fill="white", color=None)
    words(c, 6.7, 0.32, "in this order", color="mutedtext")


