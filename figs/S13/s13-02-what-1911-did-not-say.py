"""S13, Chapter 2, fig:foi-not-said. What the experiment shows, and what it leaves open, with the chapter that goes on."""

from _s13 import page
from _s13_tags import box

from chb.figlib import FULL, figure

YES, NO = "#0F6868", "#B45309"


@figure("s13-02-what-1911-did-not-say", size=(FULL, 1.42), kind="map",
        alt="Two columns of boxes. Shown: the charge that pushes sits in one small place; almost all the mass is there; the rest of "
            "the atom lets alpha particles pass. Not shown: what the nucleus is made of, Chapter 3; where the electrons are, "
            "Chapters 6 and 7; why the atom does not fall together.")
def not_said(c):
    page(c, FULL, 1.42)
    c.text((3.4, 3.3), "shown by the counts", pos="center", color=YES)
    c.text((10.05, 3.3), "still open in 1911", pos="center", color=NO)
    for k, t in enumerate(("one small place pushes", "almost all the mass is there", "the rest lets the particles pass")):
        box(c, 3.4, 2.6 - 0.98 * k, 6.1, 0.78, t, YES)
    for k, t in enumerate(("what the nucleus is made of", "where the electrons are", "why the atom does not fall together")):
        box(c, 10.05, 2.6 - 0.98 * k, 6.1, 0.78, t, NO)
