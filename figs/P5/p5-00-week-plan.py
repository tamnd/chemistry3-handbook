"""P5, If you had it once, fig:p5-week-plan. Eight weeks with half an hour on each day."""

from _p5_14 import FULL, figure, page, table

H = 2.45
WEEKS = (("1", "1", "five strips without names", "Why does one line need two states?"),
         ("2", "2", "the ten strips", "Why is nitrogen silent?"),
         ("3", "3 and 4", "the ladder of strips", "Which constant gives the length?"),
         ("4", "5", "the bond without a ruler", "Why is there a hole?"),
         ("5", "6 and 7", "the slider for every lamp", "What shows in which light?"),
         ("6", "8 and 9", "the cloud that slides", "Why is one jump many bands?"),
         ("7", "10 and 12", "three waves on paper", "What did the machine do?"),
         ("8", "14", "the six strips", "Do I have two witnesses?"))


@figure("p5-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with eight weeks. Week 1: Chapter 1, five strips without names, why does one line need two states. Week 2: Chapter 2, the ten strips, why is nitrogen silent. Week 3: Chapters 3 and 4, the ladder of strips, which constant gives the length. Week 4: Chapter 5, the bond without a ruler, why is there a hole. "
            "Week 5: Chapters 6 and 7, the slider for every lamp, what shows in which light. Week 6: Chapters 8 and 9, the cloud that slides, why is one jump many bands. Week 7: Chapters 10 and 12, three waves on paper, what did the machine do. Week 8: Chapter 14, the six strips, do I have two witnesses.")
def draw(c):
    page(c, FULL, H)
    table(c, (0.15, 1.4, 3.5, 8.0), 5.75, ("week", "chapters", "the lab on Saturday", "say it aloud on Sunday"), WEEKS, step=0.6)
