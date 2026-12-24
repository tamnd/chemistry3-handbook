"""A2, Chapter 5, fig:ifr-lab-window. Lamp, paper, water, slit, film and phone, seen from the side. One centimetre of the table is 0.125 cm of the figure."""

from _a2_05 import FULL, GREY, WIDTH, page, text, tint

from chb.figlib import figure

H, U, RED = 2.75, 0.125, "#BE123C"
LAMP, PAPER, CUP, SLIT, FILM = 5.5, 30.5, 55.5, 65.0, 95.0                      # places along the table; 25 cm, 25 cm, and a box of 30 cm


@figure("a2-05-lab-window-setup", size=(FULL, H), kind="drawing",
        alt="A row on a table, from left to right: a lamp with a battery, 25 centimetres on a sheet of white paper that stands upright, held by heavy books, 25 centimetres on a cup with red water in a tray, then a long box on books with a slit at the left and a film at the right, and a phone behind the film. A line of light runs from the paper through the water and the slit to the film.")
def setup(c):
    page(c, FULL, H)
    at = lambda x, y: (0.25 + U * x, 1.35 + U * y)
    box = lambda x0, x1, y0, y1, k=0.7, **kw: c.polygon([at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)], color="ink", width=0.8, fill=tint(GREY, k), **kw)
    eye = 6.0                                                                 # the height of the slit
    c.segment(at(0, 0), at(103, 0), width=1.0)
    c.polygon([at(LAMP, eye + 1), at(PAPER, eye + 9), at(PAPER, eye - 5), at(LAMP, eye - 1)], color=None, fill=tint(GREY, 0.88))
    box(LAMP - 4.5, LAMP - 1.5, 0, 4.4, 0.5)
    box(LAMP - 5, LAMP, eye - 1.6, eye + 1.6, 0.25)
    box(PAPER - 6, PAPER + 6, 0, 3.5, 0.6)
    box(PAPER - 6, PAPER + 6, 3.5, 7, 0.75)
    c.segment(at(PAPER, 0), at(PAPER, 19), color="ink", width=2.4)
    c.segment(at(PAPER, 0.3), at(PAPER, 18.7), color="white", width=1.0)
    c.path([at(CUP - 7.5, 1.8), at(CUP - 7, 0.3), at(CUP + 7, 0.3), at(CUP + 7.5, 1.8)], color="ink", width=1.6)
    c.polygon([at(CUP - 3.5, 0.8), at(CUP + 3.5, 0.8), at(CUP + 3.5, 9.8), at(CUP - 3.5, 9.8)], color=None, fill=tint(RED, 0.45))
    c.path([at(CUP - 3.5, 12.8), at(CUP - 3.5, 0.8), at(CUP + 3.5, 0.8), at(CUP + 3.5, 12.8)], color="ink", width=1.2)
    box(SLIT + 2, FILM - 2, 0, 2, 0.6)
    c.polygon([at(SLIT, 2), at(FILM, 2), at(FILM, 14), at(SLIT, 14)], color=None, fill=tint(GREY, 0.85))
    c.path([at(SLIT, eye - 1), at(SLIT, 2), at(FILM, 2), at(FILM, eye - 0.6)], color="ink", width=1.6)
    c.path([at(SLIT, eye + 1), at(SLIT, 14), at(FILM, 14), at(FILM, eye + 0.6)], color="ink", width=1.6)
    c.segment(at(FILM, eye - 1.2), at(FILM, eye + 1.2), color=GREY, width=2.4)
    box(FILM + 1.4, FILM + 2.6, eye - 4, eye + 11, 0.1)
    c.segment(at(PAPER + 0.6, eye), at(CUP - 3.5, eye), color=GREY, width=1.2)
    c.arrow(at(CUP - 3.5, eye), at(FILM - 0.6, eye), color=RED, width=1.2)
    for a, b in ((LAMP, PAPER), (PAPER, CUP)):
        m = (a + b) / 2
        c.arrow(at(m - 4.2, 23), at(a, 23), width=0.7)
        c.arrow(at(m + 4.2, 23), at(b, 23), width=0.7)
        text(c, *at(m, 23), "25 cm")
        for e in (a, b):
            c.segment(at(e, 22), at(e, 24), width=0.7)
    for x, y, words in ((LAMP - 1.5, 11, "lamp"), (PAPER + 1.2, 16.5, "white paper"), (PAPER, -3, "heavy books"), (CUP, -3, "cup in a tray"), (CUP, 16.5, "red water"), ((SLIT + FILM) / 2, 11, "box"),
                        ((SLIT + FILM) / 2, -3, "dry books"), (SLIT + 1, 17.5, "slit"), (FILM - 3.5, 17.5, "film"), (FILM + 4, 20.5, "phone")):
        text(c, *at(x, y), words, pos="right" if words == "white paper" else "center", gap=0 if words == "white paper" else 3)
    text(c, *at(CUP, -7), "label: not for drinking")
    text(c, *at(LAMP - 5, -3), "battery", pos="right", gap=0)
    assert at(FILM + 4, 0)[0] < WIDTH - 0.4
