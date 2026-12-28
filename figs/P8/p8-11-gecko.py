"""P8, Chapter 11, fig:dlv-gecko. One hair of a gecko splits into many tips, and two flat patches that would hold as much"""

from _p8_11 import GRAIN, arrow, page, says, tint, words

from chb.figlib import figure


@figure("p8-11-gecko", size=(5.3, 2.35), kind="story",
     alt="Three pictures from left to right. A toe with fine hairs on its lower side. One hair that splits into many thin tips on a wall, with a force of 40 micronewtons. Two flat square patches with sides of 0.45 micrometres and a gap of 0.3 nanometres that would hold with the same force.")
def gecko(c):
    page(c, 5.3, 2.35)
    c.path([(0.4, 3.9), (0.6, 4.6), (1.6, 4.9), (3.0, 4.6), (3.6, 4.1), (3.3, 3.7), (0.4, 3.7), (0.4, 3.9)], color="#6B8E4E", width=1.4, fill=tint("#6B8E4E", 0.6))
    for k in range(15):
        x = 0.55 + 0.19 * k
        c.segment((x, 3.7), (x + 0.12, 3.25), color="#6B8E4E", width=0.9)
    c.segment((0.2, 3.2), (3.8, 3.2), width=1.6)
    words(c, 2.0, 2.6, "a toe with many hairs", size="small")
    arrow(c, (4.0, 4.0), (4.7, 4.0), "mutedtext")
    c.path([(6.0, 5.2), (6.1, 4.6), (6.4, 4.2)], color="#6B8E4E", width=3.0)
    for k in range(9):
        c.path([(6.4, 4.2), (6.15 + 0.13 * k, 3.75), (5.75 + 0.24 * k, 3.25)], color="#6B8E4E", width=0.9)
        c.segment((5.66 + 0.24 * k, 3.23), (5.84 + 0.24 * k, 3.23), color="#6B8E4E", width=1.8)
    c.segment((5.2, 3.18), (8.2, 3.18), width=1.6)
    words(c, 6.7, 2.4, ["one hair splits into", "many tips: 40 µN"], size="small")
    arrow(c, (8.5, 4.0), (9.2, 4.0), "mutedtext")
    for y, k in ((4.25, 0.45), (3.75, 0.7)):
        c.polygon([(9.8, y - 0.25), (12.0, y - 0.25), (12.9, y + 0.25), (10.7, y + 0.25)], fill=tint(GRAIN, k), color=GRAIN, width=1.0)
    words(c, 11.35, 5.0, "0.45 µm by 0.45 µm", size="small")
    words(c, 11.35, 2.4, ["two flat patches, 0.3 nm apart,", "would hold as much"], size="small")
    says(c, 13.3, 0.9, "measured on one hair, and our estimate for the patches")
