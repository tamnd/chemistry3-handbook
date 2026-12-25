"""O3, Chapter 13: crossed beams."""

from _o3_13 import GREY, IN, INK, IODINE, OUT, lines, page, words
from chb.figlib import FULL, figure, tint


@figure("o3-13-crossed-beams", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="A sketch of a machine. A blue beam of chloride ions comes from the left and an orange beam of iodomethane from the "
            "right side at an angle. They cross in the middle of an empty chamber. Arrows of an electric field point upwards to a "
            "plate, and a camera over the plate looks down on it.")
def crossed_beams(c):
    page(c, FULL, 3.0)
    c.rounded_rect(1.2, 0.5, 12.2, 5.3, 0.4, color=INK, width=2.0, fill=tint(GREY, 0.96), layer=0)
    c.rounded_rect(0.2, 1.45, 2.0, 2.25, 0.1, color=IN, width=1.2, fill=tint(IN, 0.85))
    words(c, 1.1, 1.85, "source")
    c.arrow((2.0, 1.85), (10.6, 1.85), color=IN, width=1.8)
    c.rounded_rect(11.0, 2.75, 12.9, 3.55, 0.1, color=OUT, width=1.2, fill=tint(OUT, 0.85))
    words(c, 11.95, 3.15, "source")
    c.arrow((11.0, 3.0), (3.4, 0.98), color=OUT, width=1.8)
    lines(c, 3.7, 2.38, ["chloride ions, one speed"], IN)
    words(c, 9.55, 1.3, "iodomethane", OUT)
    c.circle((6.67, 1.85), 0.17, fill=IODINE, color="white", width=0.8, layer=3)
    c.segment((4.6, 4.2), (8.8, 4.2), color=INK, width=3.0)
    for x in (5.1, 6.0, 7.3, 8.2):
        c.arrow((x, 2.9), (x, 3.7), color=GREY, width=1.0)
    c.path([(6.67, 1.9), (6.75, 2.6), (7.0, 3.4), (7.4, 4.15)], color=IODINE, width=1.4, dash="dashed", smooth=True)
    c.circle((7.4, 4.2), 0.12, fill="#FACC15", color=IODINE, width=0.9, layer=3)
    words(c, 4.45, 4.2, "plate", pos="left")
    words(c, 4.45, 3.3, "electric field", "mutedtext", pos="left")
    words(c, 7.2, 2.55, "iodide ion", IODINE, pos="right")
    c.rounded_rect(5.9, 6.1, 7.44, 7.0, 0.1, color=INK, width=1.3, fill="white")
    c.path([(6.35, 6.1), (6.5, 5.75), (6.84, 5.75), (6.99, 6.1)], color=INK, width=1.3, closed=True, fill="white")
    words(c, 7.65, 6.55, "camera", pos="right")
    for x in (4.7, 8.7):
        c.segment((6.67, 5.7), (x, 4.3), color=GREY, width=0.6, dash="dotted")
