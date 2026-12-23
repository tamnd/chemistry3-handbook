"""P4, Chapter 14, fig:osc-rings. A photograph of rings in a dish."""

from _p4_14 import FULL, page

from chb.figlib import figure, photo


@figure("p4-14-rings-in-a-dish", size=(FULL, 3.6), kind="photograph",
        alt="A photograph of a round glass dish from above. The liquid is orange. About twenty small centres have pale rings round them, up to five "
            "inside each other. Where the rings of two centres meet they stop, and a sharp corner stands there.")
def rings(c):
    page(c, FULL, 3.6)
    p = photo.show(c, photo.read("photos/bz-rings"), width=8.4, at=(0.1, 9.05))
    p.label((721, 492), "1")
    p.label((891, 492), "2")
    p.label((513, 600), "3")
    for i, words in enumerate(("1 a centre", "2 the front of its wave", "3 rings that met")):
        c.text((9.1, 6.6 - 0.8 * i), words, pos="right", gap=0)
