"""T2, Chapter 3, fig:cdc-ring-area-grows. A pipe from the end, with rings of the radius 1, 2 and 3 and the same heat through each of them."""

from _t2_03 import BACK, FILL, FULL, GREY, HEAT, STILL, figure, flux, math, page, pipe, tint, words


@figure("t2-03-ring-area-grows", size=(FULL, 2.9), kind="drawing",
        alt="On the left a pipe seen from its end, with eight wavy arrows that go outwards through rings of the radius 1, 2 and 3. On the right a table: "
            "the way round grows as 1, 2, 3, the heat through each ring is the same, and the flux is 1, one half, one third.")
def views(c):
    page(c, FULL, 2.9)
    m, r = (3.6, 3.7), 1.05
    for k in (3, 2):
        c.circle(m, k * r, fill=tint(STILL, 0.94 if k == 3 else 0.88), color=STILL, width=1.0, layer=BACK)
    c.circle(m, r, fill=tint(HEAT, 0.7), color=HEAT, width=1.8, layer=FILL)
    for i in range(8):
        a = math.radians(45 * i + 22.5)
        flux(c, (m[0] + 1.05 * r * math.cos(a), m[1] + 1.05 * r * math.sin(a)), (m[0] + 3.35 * r * math.cos(a), m[1] + 3.35 * r * math.sin(a)), "heat", width=1.2)
    words(c, m[0], m[1], ["hot", "pipe"])
    for x, head in ((8.6, ["radius"]), (10.3, ["area"]), (12.1, ["flux"])):
        words(c, x, 6.3, head)
    c.segment((7.8, 5.9), (13.0, 5.9), color=GREY, width=0.8)
    for k, share in ((1, "1"), (2, "1/2"), (3, "1/3")):
        y = 6.2 - 0.85 * k
        words(c, 8.6, y, f"${k}r$")
        words(c, 10.3, y, f"${k}A$" if k > 1 else "$A$")
        words(c, 12.1, y, share, colour=HEAT)
    words(c, 10.4, 2.5, ["eight arrows go through each ring,", "but they stand further apart outside"], colour="mutedtext")
