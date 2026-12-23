"""A2, Chapter 9, fig:exh-break-it. The invented sheet of the file with the wrong verdict."""

from _a2_09 import AXIS, FULL, GREY, WIDE, Sheet, figure, page, printed, stairs


@figure("a2-09-problem-break-it", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="An invented proton spectrum in heavy water from 5.5 to 0 ppm. A tall grey line of HOD stands at 4.8. A single line at 3.36 has the area 20.3, and a single "
            "line at 0.87 has the area 30.1.")
def break_it(c):
    page(c, FULL, 2.6)
    s = Sheet(c, (0.3, WIDE - 0.3, 1.15, 6.2), 5.5, 0, "proton", range(6), AXIS, mark=False)
    printed(c, s, [(4.79, 4, (), 3, GREY), (3.36, 4, (), 3, None), (0.87, 6, (), 3, None)], mhz=400, top=0.5, width=3)
    stairs(c, s, ((3.5, 3.22, 20.3), (1.0, 0.74, 30.1)), 0.58, 0.88)
    s.name(4.79, 0.36, "HOD", colour=GREY)
    s.name(3.36, 0.36, "3.36", dx=0.5, dy=-0.4)
    s.name(0.87, 0.36, "0.87", dx=0.5, dy=-0.4)
