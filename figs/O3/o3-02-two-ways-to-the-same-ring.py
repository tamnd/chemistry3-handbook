"""O3, Chapter 2: two ways to the same ring."""

from _o3_02_draw import FULL, page, FREE, rise, SMALL_RING, words, figure


@figure("o3-02-two-ways-to-the-same-ring", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Two ladders for cyclopropane. On the left the elements stand at zero, three free CH2 groups at minus 62.1 and "
            "the ring at plus 53.3 kilojoules per mole. On the right the ring and the free groups stand above carbon dioxide "
            "and water, by 2091.4 and by 1975.9. The height between the free groups and the ring is the strain, the same on "
            "both sides.")
def two_ways_to_the_same_ring(c):
    page(c, FULL, 2.7)
    low, high = 4.15, 6.0
    c.segment((0.4, low), (13.0, low), color=FREE, width=1.8)
    c.segment((0.4, high), (13.0, high), color=SMALL_RING, width=1.8)
    words(c, 6.7, high + 0.3, "the ring of three", SMALL_RING)
    words(c, 6.7, low - 0.3, "three free $\\mathrm{CH_2}$ groups", FREE)
    zero = low + (high - low) * 62.1 / 115.4
    c.segment((0.4, zero), (3.6, zero), color="ink", width=1.2, dash="dashed")
    words(c, 0.4, zero + 0.26, "elements, 0", pos="right")
    rise(c, 2.75, zero, high, "+53.3", both=False)
    rise(c, 2.75, zero, low, "$-$62.1", both=False)
    rise(c, 6.7, low, high, "strain")
    bottom = 1.2
    c.segment((8.9, bottom), (13.0, bottom), color="ink", width=1.8)
    words(c, 10.95, bottom - 0.32, "$\\mathrm{3\\,CO_2 + 3\\,H_2O}$")
    rise(c, 12.5, high, bottom, "2091.4", SMALL_RING, side="left", both=False)
    rise(c, 9.5, low, bottom, "1975.9", FREE, both=False)
    for x in (9.5, 12.5):
        c.segment((x - 0.16, 2.2), (x + 0.16, 2.34), color="white", width=5)
        for d in (-0.07, 0.07):
            c.segment((x - 0.16, 2.2 + d), (x + 0.16, 2.34 + d), color="ink", width=0.8)
    words(c, 0.4, 2.35, "Left: up from the elements.", pos="right")
    words(c, 0.4, 1.8, "Right: down in the flame, not to scale.", pos="right")
    words(c, 0.4, 1.25, "All heights in kJ/mol.", "mutedtext", pos="right")
