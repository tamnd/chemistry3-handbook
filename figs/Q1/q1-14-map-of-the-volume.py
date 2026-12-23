"""Q1, Chapter 14, fig:mis-map-of-the-volume. The fourteen chapters in five steps, from one electron to a molecule."""

from _q1_14 import BETTER, FULL, INK, ONE, POTENTIAL, SQUARE, WALL, page, text, tint

from chb.figlib import figure

H = 4.0
STEPS = (("one electron,", "one line", POTENTIAL, ("1  Why atoms do not collapse", "2  Waves in boxes", "3  States and operators", "4  Vibrating and turning")),
         ("one electron,", "one nucleus", POTENTIAL, ("5  The hydrogen atom",)),
         ("two electrons", "and more", SQUARE, ("6  Spin and Pauli", "7  The variational principle", "8  Helium", "9  Small disturbances")),
         ("two nuclei", "and more", BETTER, ("10  The hydrogen molecule ion", "11  Two pictures of hydrogen", r"12  H\"uckel theory")),
         ("all of it,", "by machine", ONE, ("13  The Hartree-Fock method", "14  What is missing")))


@figure("q1-14-map-of-the-volume", size=(FULL, H), kind="drawing",
        alt="Five boxes from top to bottom, joined by arrows: one electron on one line, Chapters 1 to 4; one electron and one nucleus, Chapter 5; two electrons and more, Chapters 6 to 9; two nuclei and more, Chapters 10 to 12; all of it by machine, Chapters 13 and 14.")
def way(c):
    page(c, FULL, H)
    y = 9.95
    for i, (a, b, col, names) in enumerate(STEPS):
        lines = (len(names) + 1) // 2
        h = max(0.45 * lines + 0.35, 1.15)
        c.rounded_rect(0.2, y - h, 13.25, y, 0.14, color=col, fill=tint(col, 0.92), width=1.0)
        text(c, 1.65, y - h / 2 + 0.24, a, INK)
        text(c, 1.65, y - h / 2 - 0.24, b, INK)
        c.segment((3.1, y - h + 0.15), (3.1, y - 0.15), color=col, width=0.8)
        for k, t in enumerate(names):
            text(c, 3.35 + 4.95 * (k % 2), y - h / 2 + 0.46 * ((lines - 1) / 2 - k // 2), t, INK, "right", gap=0)
        y -= h
        if i < 4:
            c.arrow((1.65, y - 0.02), (1.65, y - 0.85), color=WALL, width=1.6)
            y -= 0.87
