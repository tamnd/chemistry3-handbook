"""O1, Chapter 2, fig:drw-trans. The middle of three chains of 18 carbon atoms: no double bond, trans and cis."""

from _o1_02 import STRUT, moved, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.75
THREE = (("stearic-acid", 0, 6.05, "no double bond", "69 °C"), ("elaidic-acid", 0, 4.35, r"\textit{trans}", "44 °C"), ("oleic-acid", 30, 1.75, r"\textit{cis}", "16 °C"))


@figure("o1-02-trans-is-straight", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three chains of 18 carbon atoms. The one without a double bond and the one with a trans double bond are both straight and melt at 69 "
            "and 44 degrees Celsius. The one with a cis double bond is bent and melts at 16.")
def trans_is_straight(c):
    page(c, FULL, H)
    boxes = []
    for file, turn, y, name, melts in THREE:
        boxes.append(skeleton(c, moved(record(file), turn), (4.9, y), bond=0.6).box)
        c.text((10.2, y + 0.25), STRUT + name, pos="right", gap=0)
        c.text((10.2, y - 0.25), STRUT + "melts at " + melts, pos="right", gap=0, color="mutedtext")
    high = [b[3] - b[1] for b in boxes]
    assert abs(high[0] - high[1]) < 0.05 and high[2] > 2 * high[0], high
