"""S13, Chapter 11, fig:fam-behind-the-screen. How a teacher shows a lively metal, seen from the side. It gives no amounts."""

from _s13 import page
from _s13_11 import tint

from chb.figlib import FULL, figure


def person(c, x, y, h=2.6, glasses=False, coat=False, colour="ink"):
    """A person as a simple figure, with the feet at (x, y)."""
    c.circle((x, y + h), 0.32, color=colour, width=1.0, fill="white")
    c.path([(x - 0.38, y + 0.45 * h), (x + 0.38, y + 0.45 * h), (x + 0.26, y + h - 0.36), (x - 0.26, y + h - 0.36)], closed=True, color=colour, width=1.0,
           fill="white" if coat else tint("#1D4ED8", 0.75))
    for d in (-0.2, 0.2):
        c.segment((x + d, y + 0.45 * h), (x + d, y), color=colour, width=1.6)
    if glasses:
        c.rounded_rect(x - 0.02, y + h - 0.06, x + 0.38, y + h + 0.16, 0.05, color=colour, width=1.2, fill="#BAE6FD")


@figure("s13-11-behind-the-screen", size=(FULL, 2.5), kind="apparatus",
        alt="A side view of a classroom. A teacher in a coat, with safety glasses, stands behind a table. On the table stands a wide dish with water, and a clear screen stands between the dish and "
            "the class. The students sit far back, and they wear safety glasses too.")
def screen(c):
    page(c, FULL, 2.5)
    c.segment((0.2, 0.7), (13.4, 0.7), color="ink", width=1.0)
    person(c, 1.3, 0.7, 3.2, glasses=True, coat=True)
    c.path([(1.45, 3.1), (2.3, 3.0)], color="ink", width=1.6)
    c.path([(2.2, 2.4), (5.6, 2.4), (5.6, 2.6), (2.2, 2.6)], closed=True, color="ink", width=1.0, fill="#E7D9C5")
    for x in (2.5, 5.3):
        c.segment((x, 0.7), (x, 2.4), color="ink", width=1.6)
    c.path([(2.75, 2.65), (4.35, 2.65), (4.35, 2.95), (2.75, 2.95)], closed=True, color=None, fill="#BAE6FD")
    c.path([(2.75, 3.25), (2.75, 2.65), (4.35, 2.65), (4.35, 3.25)], color="ink", width=1.1)
    c.path([(5.0, 2.6), (5.12, 2.6), (5.12, 5.2), (5.0, 5.2)], closed=True, color="#0369A1", width=1.0, fill="#E0F2FE")
    c.text((5.3, 5.3), "a clear screen", pos="right", gap=0, size="footnotesize", color="#0369A1")
    c.text((3.55, 3.55), "water", pos="center", size="footnotesize")
    c.text((1.3, 5.0), "the teacher", pos="center", size="footnotesize")
    for x in (10.6, 11.8, 13.0):
        person(c, x, 0.7, 2.2, glasses=False)
        c.rounded_rect(x - 0.36, 0.7 + 2.2 - 0.06, x + 0.04, 0.7 + 2.2 + 0.16, 0.05, color="ink", width=1.2, fill="#BAE6FD")
    c.path([(5.5, 1.5), (10.0, 1.5)], color="muted", width=1.0, arrow="<->")
    c.text((7.75, 1.5), "far back", pos="above", gap=2, size="footnotesize")
    c.text((11.8, 3.9), "all wear safety glasses", pos="center", size="footnotesize")
