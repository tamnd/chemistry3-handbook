"""E1, Chapter 14, fig:day-next. From the kind of a question to the volume that goes on with it."""

from _e1 import page
from _e1_14 import say
from _e1_ideas import box, link

from chb.figlib import FULL, figure

DOORS = (("How much is in it?", "A1", "titration, weighing"), ("How sure is the number?", "F3", "doubt and statistics"), ("How do I write it down?", "F2", "bench, labels, notebook"),
         ("Why does it react?", "P2", "reactions and energy"), ("What is it made of?", "P1", "atoms and bonds"), ("What does its name say?", "F4", "names of molecules"))


@figure("e1-14-which-room-next", size=(FULL, 2.3), kind="map",
        alt="Your page in the middle left with six arrows to six questions and their volumes. How much is in it: A1. How sure is the number: F3. How do I write it down: F2. Why does it react: P2. What is "
            "it made of: P1. What does its name say: F4.")
def doors(c):
    page(c, FULL, 2.3)
    start = box(c, 1.25, 2.92, 2.2, 1.3, ["your", "question"], "#E8862E", strong=True)
    for n, (words, vol, about) in enumerate(DOORS):
        y = 5.35 - 0.97 * n
        b = box(c, 6.0, y, 4.5, 0.72, words, "#1D4ED8")
        c.arrow((start[0] + 1.15, start[1] + 0.2 * (2.5 - n)), (3.7, y), color="ink", width=0.9)
        d = box(c, 9.25, y, 0.95, 0.72, vol, "#0F6868", strong=True)
        link(c, b, d)
        say(c, 9.9, y, about, "muted", "right")
