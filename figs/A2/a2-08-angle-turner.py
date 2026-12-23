"""A2, Chapter 8, fig:cpl-angle-turner. The still picture of the moving figure: four angles and their steps."""

from _a2_08 import FULL, GREY, PROTON, STRUT, figure, karplus, page, projection


@figure("a2-08-angle-turner", size=(FULL, 2.5), aspect="auto", kind="molecule-3d",
        alt="Four views along a bond between two carbon atoms, with one hydrogen in front and one behind. The angles are 0, 60, 90 and 180 degrees. Under them bars "
            "show the steps 8.1, 2.8, 1.4 and 10.3 Hz.")
def turner(c):
    page(c, FULL, 2.5)
    for k, a in enumerate((0, 60, 90, 180)):
        x = 1.8 + 3.3 * k
        p, _ = projection(c, x, 4.15, 0.72, a)
        if a == 0:
            c.text((x, p[1]), STRUT + "H H", color=PROTON)
        c.text((x, 2.05), STRUT + f"{a}°")
        j = karplus(a)
        c.segment((x - 1.25, 1.35), (x + 1.25, 1.35), color="#D1D5DB", width=7)
        c.segment((x - 1.25, 1.35), (x - 1.25 + 2.5 * j / 12, 1.35), color=PROTON, width=7)
        c.text((x, 0.7), STRUT + f"{j:.1f} Hz")
    c.text((0.05, 0.12), STRUT + "in front: blue, behind: violet", color=GREY, pos="right", gap=0, size="small")
