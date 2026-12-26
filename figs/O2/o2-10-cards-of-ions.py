"""O2, Chapter 10, fig:dir-cards. Nine cards with the drawings of the ion and an empty box for the guest."""

from _o2 import page
from _o2_10 import GREY, Ring, ion, say, tint

from chb.figlib import FULL, figure

H = 3.6
B = 0.52


@figure("o2-10-cards-of-ions", size=(FULL, H), aspect="auto", kind="structure",
        alt="Nine cards in three rows: ortho, meta and para. Each card has a ring with an empty dashed box at the top for the guest, the newcomer E with H on one carbon atom, and a plus on another carbon atom. In one card of ortho and in one of para the plus is on the atom under the box.")
def cards(c):
    page(c, FULL, H)
    for i, (name, place) in enumerate((("ortho", 2), ("meta", 3), ("para", 4))):
        y = 7.6 - 3.03 * i
        for k in range(3):
            x = 2.35 + 4.4 * k
            c.rounded_rect(x - 2.1, y - 1.44, x + 2.1, y + 1.44, 0.15, color="ink", width=0.9, fill="white")
            say(c, x - 1.95, y + 1.1, r"\textit{" + name + f"}} {k + 1}", GREY, "right")
            spot, double = ion(place)[k]
            r = Ring(c, x + 0.1, y - 0.25, B, double)
            r.two(place, "E")
            q = r.out(1, 1.0)
            c.segment(r[1], q - (0, 0.2), color="ink", width=0.9)
            c.path([q + (-0.4, -0.2), q + (0.4, -0.2), q + (0.4, 0.3), q + (-0.4, 0.3)], color=GREY, width=0.9, dash="dashed", closed=True, fill=tint(GREY, 0.92))
            if spot == 1:
                r.plus_in(1)
            else:
                r.plus(spot)
