"""E1, Chapter 11, fig:led-battery-in-three-views. A battery in use: what you see, what the particles do, what the chemist writes."""

from _e1 import METAL, MINUS
from _e1_11 import LIQUID, WIRE, battery, box, carbon, electron, lithium, oxide, phone

from chb.figlib import FULL, figure
from chb.figlib import particles as pt


@figure("e1-11-battery-in-three-views", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of a battery in use. What you see: a phone that shines, and a battery sign that is half full. What the particles do: a lithium ion "
            "goes from the carbon side through the liquid to the oxide side, and an electron goes round through the wire. What the symbols say: "
            "the two half equations and their sum.")
def three(see, do, symbols):
    pt.three_views(see, do, symbols, height=11.0)
    phone(see, 5, 6.4, 7.0)
    battery(see, 3.95, 7.2, 5.95, 8.1, share=0.5)
    see.text((5, 1.5), r"\strut the number falls")
    c = do
    c.path([(1.7, 5.6), (1.7, 8.6), (8.3, 8.6), (8.3, 5.6)], color=WIRE, width=1.5)
    phone(c, 5, 8.6, 2.6)
    box(c, 0.6, 1.4, 9.4, 5.6, fill=LIQUID, width=1.0)
    rooms = carbon(c, 0.7, 1.5, 2.9, 5.5, sheets=3)
    other = oxide(c, 7.1, 1.5, 9.3, 5.5, sheets=3)
    c.segment((5, 1.45), (5, 5.55), color="#0369A1", width=1.6, dash="dashed")
    lithium(c, (1.8, rooms[0]), 0.42)
    lithium(c, (1.8, rooms[2]), 0.42)
    lithium(c, (8.2, other[1]), 0.42)
    lithium(c, (3.9, rooms[1]), 0.42)
    c.arrow((4.45, rooms[1]), (6.6, rooms[1]), color=METAL, width=1.6)
    electron(c, (2.7, 8.6), 0.34)
    electron(c, (7.3, 8.6), 0.34)
    for x in (2.1, 6.7):
        c.arrow((x, 9.6), (x + 1.4, 9.6), color=MINUS, width=1.3)
    c = symbols
    for y, t in ((9.4, r"\mathrm{LiC_6 \to C_6 + Li^+ + e^-}"), (6.5, r"\mathrm{CoO_2 + Li^+ + e^-}"), (5.3, r"\mathrm{\to LiCoO_2}")):
        c.label((5, y), t, pos="center")
    c.segment((0.8, 4.2), (9.2, 4.2), color="muted", width=0.7)
    c.label((5, 3.1), r"\mathrm{LiC_6 + CoO_2}", pos="center")
    c.label((5, 1.9), r"\mathrm{\to C_6 + LiCoO_2}", pos="center")
