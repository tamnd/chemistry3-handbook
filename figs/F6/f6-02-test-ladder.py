"""F6, Chapter 2, fig:alc-ladder. Four tests one above the other, and what each can say."""

from _f6_02 import FULL, GREY, SLIP, TODAY, card, figure, page, say

STEPS = (("look", "yellow or not", "whether it is gold or brass"), ("scratch", "no: not pyrite", "whether it is gold or brass"),
         ("weigh in water", "no: not lead, silver or copper", "whether it is gold or tungsten"),
         ("assay by fire", "how much gold, as a mass", "what the lost part was like"))


@figure("f6-02-test-ladder", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four steps that rise to the right. Look: it says yellow or not, it cannot tell gold from brass. Scratch: it says that this is not pyrite, it cannot tell gold from brass. "
            "Weigh in water: it says that this is not lead, silver or copper, it cannot tell gold from tungsten. Assay by fire: it says how much gold there is, and a part of the piece is lost.")
def ladder(c):
    page(c, FULL, 2.55)
    say(c, 3.95, 6.1, "it can say", pos="right", color=TODAY)
    say(c, 8.75, 6.1, "it cannot say", pos="right", color=SLIP)
    for k, (name, yes, no) in enumerate(STEPS):
        y = 0.25 + 1.4 * k
        card(c, 0.1, y, 13.3, y + 1.2, GREY, 0.96)
        for i in range(k + 1):
            c.polygon([(0.3 + 0.22 * i, y + 0.3), (0.46 + 0.22 * i, y + 0.3), (0.46 + 0.22 * i, y + 0.55 + 0.17 * i), (0.3 + 0.22 * i, y + 0.55 + 0.17 * i)],
                      color=GREY, fill=GREY, width=0.4)
        say(c, 1.35, y + 0.6, r"\textbf{" + name + "}", pos="right")
        say(c, 3.95, y + 0.6, yes, pos="right", color=TODAY)
        say(c, 8.75, y + 0.6, no, pos="right", color=SLIP)
