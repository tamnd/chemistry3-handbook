"""O1, Chapter 14, fig:map-by-mechanism. The 26 ways sorted into six kinds of steps."""

from _o1_14 import INKS, KINDS, page, the_map, words

from chb.figlib import FULL, figure

H = 3.55


KIND = {n: k for k, (_, ways) in enumerate(KINDS) for n in ways}
SPOTS = ((8.5, 1.2), (0.4, 8.6), (8.5, 0.72), (0.4, 8.1), (8.5, 0.24), (0.4, 7.6))      # the empty corners of the map


@figure("o1-14-map-by-mechanism", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The same map, coloured by six kinds of steps, with a key. A pair comes and a group goes: 12, 13, 14, 15, 20, 22, 25, "
            "26. A hydrogen and a group go: 11, 23, 24. A cloud takes a proton or bromine: 2, 4, 5, 19, 21. One electron at a time: "
            "1, 3, 17. One partner makes both bonds: 6, 7, 8, 10. On a metal: 9, 16, 18.")
def map_by_mechanism(c):
    page(c, FULL, H)
    the_map(c, lambda n: INKS[KIND[n]], y0=0.05)
    for k, (name, _) in enumerate(KINDS):
        x, y = SPOTS[k]
        c.circle((x, y), 0.13, fill=INKS[k], color=INKS[k], width=0.8)
        words(c, x + 0.2, y, name, "ink", "right")
