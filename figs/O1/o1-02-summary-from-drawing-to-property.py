"""O1, Chapter 2, fig:drw-summary. The way from a drawing to a property."""

from _o1_02 import box, link, page
from chb.figlib import FULL, figure

H = 2.75


@figure("o1-02-summary-from-drawing-to-property", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A map with arrows. A drawing leads to its groups and to its frame. The groups lead to hydrogen bonds and protons, and to the place of a "
            "reaction. The frame leads to its length and its bends. From these come mixing with water, boiling point and melting point.")
def summary(c):
    page(c, FULL, H)
    red, grey, blue, brown = "#BE123C", "#475569", "#1D4ED8", "#B45309"
    top = box(c, 1.5, 3.5, 2.5, 1.1, ["a drawing,", "five looks"], "#0F6868", strong=True)
    group = box(c, 5.1, 5.3, 2.4, 1.1, ["the groups"], red, strong=True)
    frame = box(c, 5.1, 1.7, 2.4, 1.1, ["the frame"], grey, strong=True)
    react = box(c, 11.4, 6.2, 3.6, 0.8, "where it reacts", red)
    water = box(c, 11.4, 4.7, 3.6, 0.8, "does it mix with water?", blue)
    boil = box(c, 11.4, 2.5, 3.6, 0.8, "boiling point", grey)
    melt = box(c, 11.4, 0.8, 3.6, 0.8, "melting point", brown)
    link(c, top, group)
    link(c, top, frame)
    link(c, group, react, "electrons")
    link(c, group, water, "H bonds", side=-1)
    link(c, group, boil, "", 1)
    link(c, frame, water)
    link(c, frame, boil, "length", side=-1, at=0.6)
    link(c, frame, melt, "bends", side=-1)
