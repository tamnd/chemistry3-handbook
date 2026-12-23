"""A2, Chapter 9, fig:exh-problem-leaves. One molecule of ethanol and eight of heavy water before the first swap."""

from _a2_09 import FULL, WRONG, balls, figure, frame, page

WATER = ((1.5, 4.2, 20), (4.1, 4.7, 160), (9.3, 4.6, -30), (11.9, 4.1, 80), (1.7, 1.4, 200), (4.7, 1.15, -15), (9.1, 1.2, 130), (11.8, 1.5, 10))


@figure("a2-09-problem-who-leaves", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="A box with one molecule of ethanol in the middle and eight molecules of heavy water round it. Each molecule of water has two grey balls with the letter D. "
            "The ethanol has six white balls with the letter H, five on carbon atoms and one on the oxygen atom, and the last one has a red ring.")
def leaves(c):
    page(c, FULL, 2.4)
    frame(c, 0.2, 0.2, 13.26, 5.85)
    balls(c, "ethanol", 6.7, 3.0, last="H", ring=WRONG)
    for x, y, turn in WATER:
        balls(c, "water", x, y, turn=turn)
