"""A2, Chapter 2, fig:mas-lie. Four cards with a formula and the last peaks of a spectrum. One of them is wrong. Invented."""

from _a2_02 import FULL, GREY, STRUT, figure, mass, page, tex

CARDS = (("C6H6", 78, ((74, 6), (75, 4), (76, 7), (77, 24), (78, 100), (79, 7))), ("C2H5NO", 59, ((55, 3), (57, 2), (58, 6), (59, 100), (60, 3))),
         ("C7H9N", 108, ((104, 4), (106, 30), (107, 64), (108, 100), (109, 8))), ("C4H8N2O", 100, ((96, 2), (99, 11), (100, 100), (101, 5))))


@figure("a2-02-problem-lie-sticks", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="Four cards. C6H6 with the last tall bar at 78. C2H5NO with the last tall bar at 59. C7H9N with the last tall bar at 108. "
            "C4H8N2O with the last tall bar at 100. On each card a small bar stands one unit higher.")
def lie(c):
    page(c, FULL, 2.75)
    for k, (f, m, peaks) in enumerate(CARDS):
        x0 = 0.06 + 3.37 * k
        c.rounded_rect(x0, 0.1, x0 + 3.23, 6.88, 0.15, color=GREY, width=0.9, fill="#FDFCF8")
        c.text((x0 + 1.61, 6.4), STRUT + tex(f), size="large")
        c.segment((x0 + 0.2, 5.95), (x0 + 3.03, 5.95), color=GREY, width=0.5)
        s = mass(c, (x0 + 0.25, x0 + 2.98, 1.35, 5.3), peaks, m - 5, m + 2, (m - 4, m - 2, m), width=3.2, mark=False)
        s.name(m, 1, str(m))
