"""F2, Chapter 1, fig:rsk-who-knew-what. Five messages between the people of the case, and where each of them stopped. From the report."""

from _f2_01 import CALM, HOT, WAY, number, tint, words

from chb.figlib import FULL, figure

BOX = {"lead": (3.2, 3.9, 2.5, ["the two leaders", "of the groups"]), "stud": (3.2, 0.75, 2.5, ["the students"]), "dep": (7.6, 3.9, 2.4, ["the department"]),
       "safe": (7.6, 0.75, 2.4, ["the inspectors", "of the rooms"]), "house": (11.95, 0.75, 2.5, ["the office for", "buildings", "and money"]),
       "res": (11.95, 3.9, 2.5, ["the office", "for research"])}
SAY = [(1, "the limit: said to some, and remembered as another number"), (2, "a batch of 10 g: nobody asked"), (3, "the 30 g: not told outside the groups"),
       (4, "faults in the rooms: reported, often not repaired"), (5, "nobody who can close a laboratory hears of them")]


@figure("f2-01-who-knew-what", size=(FULL, 3.1), kind="map",
        alt="Six boxes: the two leaders, the students, the department, the inspectors of the rooms, the office for buildings and money, the office for research. One, from the leaders to the "
            "students, broken: the limit. Two, from the students to the leaders, broken: a batch of ten grams. Three, from the leaders to the department, broken: the "
            "thirty grams. Four, from the inspectors to the leaders and the department, whole, but nothing changed. Five, from the inspectors to the office for research, broken; a "
            "whole arrow goes to the office for buildings and money.")
def who_knew(c):
    c.view(0, 13.4, -2.9, 4.85)
    for x, y, w, lines in BOX.values():
        c.rounded_rect(x - w / 2, y - 0.62, x + w / 2, y + 0.62, 0.12, fill=tint(CALM, 0.86), color=CALM, width=1.0)
        words(c, x, y + 0.18 * (len(lines) - 1), lines)
    dash = {"dash": "dashed", "color": HOT, "width": 1.6, "arrow": "->"}
    full = {"color": WAY, "width": 1.6, "arrow": "->"}

    def message(n, pts, kind):
        c.path(pts, **kind)
        (a, b), (u, v) = pts[0], pts[-1]
        number(c, ((a + u) / 2, (b + v) / 2), n, kind["color"])
    message(1, [(2.6, 3.22), (2.6, 1.43)], dash)
    message(2, [(3.7, 1.43), (3.7, 3.22)], dash)
    message(3, [(4.5, 4.1), (6.35, 4.1)], dash)
    message(4, [(6.6, 1.43), (4.55, 3.3)], full)
    message(4, [(7.6, 1.43), (7.6, 3.22)], full)
    message(5, [(8.65, 1.43), (10.75, 3.25)], dash)
    c.path([(8.85, 0.75), (10.65, 0.75)], **full)
    for i, (n, line) in enumerate(SAY):
        y = -0.55 - 0.5 * i
        number(c, (0.35, y), n, WAY if n == 4 else HOT)
        words(c, 0.75, y, line, pos="right")
