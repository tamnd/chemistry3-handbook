"""S1, Chapter 5, fig:clr-picture-steps. The six steps of the lab."""

import numpy as np
from _s1 import INK, Art, box, ground, oval, page, person, strip, tube
from _s1_05 import cat, ghost, sheet

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.78


TOP = "#E9BE8A"                                               # the top of the table, seen from above


def behind(k, b, c):
    """Picture 1: the book on the table, with Mai and the grandfather behind it."""
    if k == 0:
        x, y = b[:2]
        ground(c, *b, wall="#FFF6E3")
        person(c, "grandfather", (x + 2.95, y + 0.75), 0.42, left=(-1.3, 2.2), right=(1.1, 2.2), look=(-0.6, -1), legs=False)
        person(c, "mai", (x + 1.45, y + 0.75), 0.42, left=(-1.0, 2.2), right=(1.0, 2.2), look=(0.4, -1), legs=False)
        ground(c, *b, floor=y + 1.75, wall=None, under=TOP)
        book(Art(c, (x + 2.1, y + 0.3), 0.55))


def book(a, animal=True):
    """A picture book that lies open: a page with lines of words and a page with the cat."""
    a.shape(box(-2.05, -0.08, 2.05, 2.95, 0.06), "#B5483C", INK, 1.2)
    for s in (-1, 1):
        a.shape(box(min(0, 1.95 * s), 0.02, max(0, 1.95 * s), 2.85, 0.03), "#FFFDF6", "#8A7350", 1.0)
    for y in (0.6, 0.95, 1.3, 1.65, 2.0, 2.35):
        a.stroke([(-1.65, y), (-0.35, y)], "#A9A08C", 1.6, soft=False)
    if animal:
        cat(a.sub((0.85, 0.45), 0.62))


@figure("s1-05-lab-picture-steps", size=(FULL, 2 * H), kind="story",
        alt="Six pictures. One: a book lies open on the table with a picture of a cat; Mai and the grandfather are behind the table. Two: baking paper lies on the picture, and the cat is pale. Three: Mai makes a mark in the table with a pencil. Four: kitchen paper, writing paper, cotton and card lie side by side. Five: the hand of the grandfather lays the clear sheet on the picture. Six: Mai lifts the baking paper off the picture, and the cat is a soft grey shape.")
def lab_picture_steps(c):
    page(c, FULL, 2 * H)
    boxes = strip(c, 3, FULL, H, y0=2.54 * H, wall=TOP, behind=lambda k, b: behind(k, b, c)) + strip(c, 3, FULL, H, first=4, wall=TOP)
    a = Art(c)
    x, y = boxes[1][:2]                                      # 2: baking paper on it
    book(a.sub((x + 2.1, y + 0.7), 0.92))
    sheet(a.sub((x + 3.05, y + 0.6), 0.8), "baking", 2.3, 2.9)
    x, y = boxes[2][:2]                                      # 3: a mark in the table
    a.shape(box(x + 0.9, y + 0.5, x + 3.9, y + 3.1, 0.03), "#FFFFFF", "#8A7350", 1.2)
    for k in range(1, 4):
        a.stroke([(x + 0.9 + 0.75 * k, y + 0.5), (x + 0.9 + 0.75 * k, y + 3.1)], "#8A7350", 0.9, soft=False)
        a.stroke([(x + 0.9, y + 0.5 + 0.65 * k), (x + 3.9, y + 0.5 + 0.65 * k)], "#8A7350", 0.9, soft=False)
    a.stroke([(x + 2.72, y + 1.95), (x + 2.8, y + 2.3)], INK, 2.6, soft=False)
    q = Art(c, (x + 2.72, y + 1.95), 0.62, turn=-52)
    q.shape(np.array([(-0.13, 0.3), (0.13, 0.3), (0, 0)]), "#DDAE74", INK, 0.9)
    q.shape(box(-0.13, 0.3, 0.13, 2.2, 0.02), "#F2C230", INK, 1.0)
    a.shape(tube([(x + 3.6, y + 2.5), (x + 3.95, y + 2.45)], 0.5, 0.6, soft=False), "#E4483C", INK, 1.1)
    a.shape(oval((x + 3.55, y + 2.45), 0.32, 0.27), "#F4CFA6", INK, 1.1)
    x, y = boxes[3][:2]                                      # 4: four more pieces
    for k, kind in enumerate(("kitchen", "writing", "cotton", "card")):
        b = a.sub((x + 1.5 + 1.7 * (k % 2), y + 1.92 - 1.72 * (k // 2)), 1.0)
        b.shape(box(-0.72, 0, 0.72, 1.55, 0.02), "#FFFFFF", None)
        sheet(b, kind, 1.44, 1.55)
    x, y = boxes[4][:2]                                      # 5: the grown-up lays the plastic
    book(a.sub((x + 2.1, y + 0.7), 0.92))
    sheet(a.sub((x + 3.05, y + 0.6), 0.8), "plastic", 2.3, 2.9)
    a.shape(tube([(x + 3.55, y + 2.95), (x + 3.8, y + 3.6)], 0.62, 0.72, soft=False), "#3F78B5", INK, 1.1)
    a.shape(oval((x + 3.5, y + 2.85), 0.36, 0.42, turn=-20), "#EFC49A", INK, 1.1)
    x, y = boxes[5][:2]                                      # 6: Mai lifts the baking paper
    book(a.sub((x + 2.1, y + 0.45), 0.92), animal=False)
    a.shape(np.array([(x + 1.2, y + 0.95), (x + 3.7, y + 0.95), (x + 3.5, y + 3.3), (x + 1.4, y + 3.3)]), "#F1E7D0", "#A08A5C", 1.3)
    ghost(c, lambda pen: cat(Art(pen, (x + 2.33, y + 1.2), 0.6)), under="#F1E7D0", dark="#B9AE98", soft=15)
    for u, s in ((1.2, -1), (3.67, 1)):
        a.shape(tube([(x + u, y + 1.2), (x + u + 0.1 * s, y + 0.35)], 0.45, 0.55, soft=False), "#E4483C", INK, 1.1)
        a.shape(oval((x + u, y + 1.3), 0.27, 0.32), "#F4CFA6", INK, 1.1)
    a.stroke([(x + 0.62, y + 1.4), (x + 0.62, y + 2.45)], INK, 2.2, soft=False)
    a.shape(np.array([(x + 0.42, y + 2.35), (x + 0.82, y + 2.35), (x + 0.62, y + 2.75)]), INK, None)
