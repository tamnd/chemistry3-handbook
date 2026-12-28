"""T3, Chapter 1, fig:www-check-who-knew-what. Five people and what each of them had in front of the eyes."""

from _t3 import GONE, GREY, WATER, page, tint, words
from _t3_01 import EARTH, VOICE, drum, grass, house, person, rect, school
from chb.figlib import BACK, FULL, figure


@figure("t3-01-check-who-knew-what", size=(FULL, 2.75), kind="drawing",
        alt="Five people in a row, each with a sheet or a thing over the head. The lawyer in 1953 has the contract. The architect "
            "in 1954 has a pit with drums. The driver from 1953 to 1955 has good brown earth. The planner of the sewer in 1957 has "
            "a map with new houses. The buyer of a house has a garden and a school.")
def views(c):
    page(c, FULL, 2.75)
    people = [("the lawyer", "1953", "contract"), ("the architect", "1954", "a pit"), ("the driver", "1953 to 1955", "good earth"), ("the planner", "of the sewer, 1957", "new houses"),
              ("the buyer", "of a house", "garden, school")]
    for i, (who, when, sees) in enumerate(people):
        x = 1.4 + 2.67 * i
        person(c, x, 1.45, 1.35)
        words(c, x, 0.8, [who, when], line=0.42)
        c.rounded_rect(x - 1.15, 3.3, x + 1.15, 6.7, 0.18, color=VOICE, width=0.9, layer=BACK)
        c.segment((x, 3.3), (x, 2.95), color=VOICE, width=0.9)
        words(c, x, 6.35, sees)
        y = 3.75
        if i == 0:
            rect(c, x - 0.6, y, x + 0.6, y + 1.9, "ink", GREY, 0.95, 0.9)
            for k in range(7):
                c.segment((x - 0.45, y + 1.65 - 0.2 * k), (x + (0.45 if k % 3 else 0.2), y + 1.65 - 0.2 * k), color=GONE if k in (3, 4) else GREY, width=1.6 if k in (3, 4) else 0.8)
            c.segment((x - 0.4, y + 0.2), (x + 0.1, y + 0.2), color="ink", width=1.0)
        elif i == 1:
            c.polygon([(x - 0.95, y + 1.3), (x - 0.6, y + 0.2), (x + 0.6, y + 0.2), (x + 0.95, y + 1.3)], fill=tint(EARTH, 0.6), color=EARTH, width=1.1)
            for a, t in ((-0.5, 5), (-0.12, -8), (0.24, 12)):
                drum(c, x + a, y + 0.27, 0.28, 0.4, lean=t)
        elif i == 2:
            c.polygon([(x - 0.95, y + 0.2), (x - 0.3, y + 1.0), (x + 0.15, y + 1.2), (x + 0.95, y + 0.2)], fill=tint(EARTH, 0.4), color=EARTH, width=1.1)
            c.segment((x + 0.2, y + 0.75), (x + 0.75, y + 1.85), color="ink", width=1.8)
        elif i == 3:
            rect(c, x - 0.95, y + 0.1, x + 0.95, y + 1.9, "ink", GREY, 0.95, 0.8)
            for a in (-0.6, 0.0, 0.6):
                for b in (0.4, 1.45):
                    rect(c, x + a - 0.13, y + b - 0.12, x + a + 0.13, y + b + 0.12, "ink", GREY, 0.6, 0.7)
            c.segment((x - 0.95, y + 0.92), (x + 0.95, y + 0.92), color=WATER, width=1.8, dash="dashed")
        else:
            c.segment((x - 1.0, y + 0.2), (x + 1.0, y + 0.2), color=EARTH, width=1.4)
            grass(c, x - 0.95, x + 1.0, y + 0.2, seed=2)
            house(c, x - 0.85, y + 0.2, 0.65, 0.5)
            school(c, x - 0.02, y + 0.2, 0.95, 0.55)
