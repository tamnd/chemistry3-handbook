"""O3, Chapter 8, fig:kie-milestone. The sheet for the second half of the milestone, with empty fields."""

from _o3_08 import FULL, GREY, figure, frame, page, say
@figure("o3-08-milestone-second-half", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A sheet with three rows: a base takes H in the slow step, X leaves first in the slow step, and found. The columns are the sign of rho, "
            "the ratio k H over k D, and still possible. All fields are empty.")
def milestone(c):
    page(c, FULL, 1.95)
    frame(c, 0.1, 0.15, 13.35, 4.85)
    for y in (3.95, 2.7, 1.45):
        c.segment((0.1, y), (13.35, y), color=GREY, width=0.8 if y < 3.9 else 1.1)
    for x in (5.6, 8.2, 10.8):
        c.segment((x, 0.15), (x, 4.85), color=GREY, width=0.7)
    say(c, 6.9, 4.4, r"sign of $\rho$")
    c.text((9.5, 4.4), "$k_\\mathrm{H}/k_\\mathrm{D}$")
    say(c, 12.07, 4.4, "still possible?")
    say(c, 0.35, 3.55, "a base takes H", pos="right")
    say(c, 0.35, 3.1, "in the slow step", pos="right")
    say(c, 0.35, 2.3, "X leaves first,", pos="right")
    say(c, 0.35, 1.85, "in the slow step", pos="right")
    say(c, 0.35, 0.8, r"\textbf{found}", pos="right")
    say(c, 12.07, 0.8, "(no entry)", "mutedtext")
