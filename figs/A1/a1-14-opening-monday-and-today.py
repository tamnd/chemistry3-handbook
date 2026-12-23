"""A1, Chapter 14, fig:qua-opening. One recipe on two days: the page is the same and the things around it are not."""

from _a1_14 import RIM, TITRANT, balance, bottle, flask, page, paper, thermometer, tint, tube, words

from chb.figlib import FULL, figure


@figure("a1-14-opening-monday-and-today", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rooms side by side with the same page of instructions on the wall. Monday: the bottle of base is full and new, 21 degrees, the balance stands on a heavy table of stone, the result is "
            "50.0 mg. Today: the bottle is nearly empty and four weeks old, 28 degrees, the balance stands on a thin table at the window, and the result is 51.3 mg.")
def opening(c):
    page(c, FULL, 2.6)
    for k, (x0, day, room, full, age, warm, deg, shown) in enumerate(((0.1, "Monday", "#F4F8FA", 0.95, "new", 0.35, "21 °C", "50.0 mg"),
                                                                      (6.83, "Today", "#FDF7EE", 0.25, "4 weeks", 0.75, "28 °C", "51.3 mg"))):
        x1 = x0 + 6.5
        c.polygon([(x0, 0.75), (x1, 0.75), (x1, 6.0), (x0, 6.0)], fill=room, color="light", width=0.8)
        words(c, ((x0 + x1) / 2, 6.3), r"\textbf{" + day + "}")
        paper(c, x0 + 0.25, 3.75, 1.55, 2.0, fold=0.3)
        words(c, (x0 + 0.98, 5.35), "recipe")
        for j in range(5):
            c.segment((x0 + 0.42, 5.0 - 0.22 * j), (x0 + (1.6 if j % 2 else 1.45), 5.0 - 0.22 * j), color="muted", width=0.7)
        c.polygon([(x0 + 0.1, 1.45), (x0 + 3.85, 1.45), (x0 + 3.85, 1.62), (x0 + 0.1, 1.62)], fill="#D8C3A5", color="#8B6B43", width=0.7)
        bottle(c, x0 + 0.85, 1.62, w=1.3, h=1.95, words=("base", age), fill=tint(TITRANT, 0.7), full=full, line=0.37)
        flask(c, x0 + 2.75, 1.62, h=1.15, fill=tint(TITRANT, 0.85), level=0.45)
        tube(c, x0 + 2.75, 2.85, h=2.9, w=0.28, full=0.55, fill=tint(TITRANT, 0.65))
        thermometer(c, x0 + 3.75, 3.8, h=1.75, part=warm)
        words(c, (x0 + 3.95, 5.72), deg, pos="right")
        if k == 0:
            c.polygon([(x0 + 4.1, 0.78), (x1 - 0.15, 0.78), (x1 - 0.15, 1.62), (x0 + 4.1, 1.62)], fill="#C9CDD2", color="#6B7280", width=0.8)
        else:
            c.polygon([(x0 + 4.35, 3.4), (x1 - 0.25, 3.4), (x1 - 0.25, 5.25), (x0 + 4.35, 5.25)], fill="#DCEFF9", color=RIM, width=1.0)
            c.segment(((x0 + x1 + 4.1) / 2, 3.4), ((x0 + x1 + 4.1) / 2, 5.25), color=RIM, width=0.8)
            c.circle((x1 - 0.75, 4.75), 0.24, n=30, fill="#F7C948", color="#B7791F", width=0.7)
            c.polygon([(x0 + 4.05, 1.52), (x1 - 0.1, 1.52), (x1 - 0.1, 1.62), (x0 + 4.05, 1.62)], fill="#D8C3A5", color="#8B6B43", width=0.7)
            for x in (x0 + 4.3, x1 - 0.35):
                c.segment((x, 0.78), (x, 1.52), color="#8B6B43", width=1.6)
        balance(c, x0 + 5.25, 1.62, w=2.0, show="")
        words(c, ((x0 + x1) / 2, 0.36), "result: " + shown)
