"""P3, How to use this book, fig:p3-the-border. One minute with a phone and a power bank, and two borders."""

from _p3 import GREY, HEAT, STOCK, STRUT, WORK, page, tint
from _p3_border import balance
from _p3_00 import W

from chb.figlib import FULL, figure

H = 2.3
CABLE, WARMTH = 100, 20                    # joule in one minute, invented
balance([CABLE, -WARMTH], 80)              # the phone
balance([-WARMTH], -100 + 80)              # the phone and the bank


def things(c, x, y):
    """The bank at the left, the phone at the right, a cable between them, and the bag around both."""
    c.path([(x - 1.45, y), (x - 1.05, y - 0.55), (x - 0.1, y - 0.55), (x + 0.45, y)], color=WORK, width=2.2)
    c.rounded_rect(x - 2.55, y - 0.65, x - 1.45, y + 0.65, 0.12, fill="#D5D9DE", color=STOCK, width=1.2)
    c.text((x - 2.0, y), STRUT + "bank", size="small", gap=0)
    c.rounded_rect(x + 0.45, y - 0.85, x + 1.45, y + 0.85, 0.14, fill="#D5D9DE", color=STOCK, width=1.2)
    c.rounded_rect(x + 0.55, y - 0.66, x + 1.35, y + 0.66, 0.05, fill="white", color=None)
    c.text((x + 0.95, y), STRUT + "phone", size="small", gap=0)
    c.text((x - 0.5, y - 0.8), "100 J", size="small", color=WORK, gap=0)


@figure("p3-00-the-border", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The same power bank and the same phone twice, joined by a cable that carries 100 joules. (a) A dashed border goes around the phone. 100 joules of work come in, 20 joules of heat go out, and the energy inside goes up by 80 joules. "
            "(b) A dashed border goes around bank and phone. Only 20 joules of heat go out, and the energy inside goes down by 20 joules.")
def two_borders(c):
    page(c, FULL, H)
    for k, x in enumerate((3.3, W - 3.3)):
        y = 3.4
        if k == 0:
            c.rounded_rect(x + 0.15, y - 1.2, x + 1.75, y + 1.2, 0.14, fill=tint(GREY, 0.93), color=STOCK, width=1.6, dash="dashed")
        else:
            c.rounded_rect(x - 2.85, y - 1.2, x + 1.75, y + 1.2, 0.14, fill=tint(GREY, 0.93), color=STOCK, width=1.6, dash="dashed")
        things(c, x, y)
        c.arrow((x + 1.5, y + 0.45), (x + 2.55, y + 0.45), color=HEAT, width=2.0)
        c.text((x + 2.3, y + 0.85), "20 J", size="small", color=HEAT, gap=0)
        c.text((x - 2.9, 5.45), rf"\strut\textbf{{({'ab'[k]})}}\quad " + ("The border goes around the phone.", "The border goes around both.")[k], pos="right", size="small", gap=0)
        sums = (r"$\Delta U = 100\ \mathrm{J} - 20\ \mathrm{J} = +80\ \mathrm{J}$", r"$\Delta U = 0 - 20\ \mathrm{J} = -20\ \mathrm{J}$")[k]
        c.text((x - 0.4, 1.35), sums, gap=0)
        c.text((x - 0.4, 0.65), STRUT + ("Does the energy go up", "or does it go down?")[k], size="small", color="mutedtext", gap=0)
    c.segment((W / 2, 0.3), (W / 2, 5.5), color="light", width=0.8)
