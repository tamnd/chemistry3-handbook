"""P1, Chapter 13, fig:gas-pushes-on-the-plunger. The room and the hand press together, in blocks of 16.5 N."""

from _p1_13 import AIR, AREA, MERCURY, PUSH, PUSH_N, syringe, tint

from chb.figlib import FULL, figure

START, BLOCK = 10.0, 3.3                                # mL, the width of a block of 16.5 N


@figure("p1-13-pushes-on-the-plunger", size=(FULL, 2.75), kind="apparatus",
        alt="Four rows. Beside each closed syringe stand blocks of 16.5 newtons. First only the block of the room: 10 mL and "
            "100 kPa. With one block of the hand: 5 mL and 200 kPa. With two blocks: 3.3 mL and 300 kPa. With three blocks: "
            "2.5 mL and 400 kPa.")
def pushes(c):
    for x, words in ((4.9, "the syringe"), (14.4 + 2 * BLOCK, "what presses the plunger in"), (31.2, "the air inside")):
        c.text((x, 14.7), words)
    for hand in range(4):
        y = 12.7 - 3.3 * hand
        ml, kpa = START / (1 + hand), 100 * (1 + hand)
        assert round((1 + hand) * PUSH_N / AREA / 1000) == kpa
        end = syringe(c, 1.0, y, ml, words=False)
        c.rounded_rect(-0.15, y - 0.55, 0.5, y + 0.55, 0.15, fill="light", width=0.8)
        if hand:
            c.arrow((end + 2.0, y), (end + 0.1, y), color=PUSH, width=1.8)
        for k in range(1 + hand):
            x, colour = 14.4 + BLOCK * k, PUSH if k else MERCURY
            c.polygon([(x, y - 0.8), (x + BLOCK, y - 0.8), (x + BLOCK, y + 0.8), (x, y + 0.8)], fill=tint(colour, 0.72), color="ink",
                      width=0.7)
            c.text((x + BLOCK / 2, y), "16.5 N")
        c.text((31.2, y + 0.55), f"{ml:.1f} mL" if hand in (2, 3) else f"{ml:.0f} mL", color=AIR)
        c.text((31.2, y - 0.6), f"{kpa} kPa", color=AIR)
    c.text((14.4 + BLOCK / 2, 1.0), "the room", color=MERCURY)
    c.text((14.4 + 2.5 * BLOCK, 1.0), "the hand", color=PUSH)
