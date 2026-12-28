"""T3, Chapter 9, fig:dlt-value-of-a-yes. The still picture of the moving figure. Two bars of 100. Of every 100 the test calls
harmful, how many were truly harmful (the worth of a yes). Of every 100 it calls safe, how many were truly safe (the worth of a
no). At the book's setting, finds 80, clears 80, one harmful in ten: a yes is worth 31, a no is worth 97. Computed, round numbers."""

from _t3 import GREY, RIGHT, WRONG, page, says, tint, words
from _t3_09 import CLEARS, FINDS, right_alarms
from chb.figlib import figure

PREV = 0.10


def _npv(finds, clears, s):
    return clears * (1 - s) / (clears * (1 - s) + (1 - finds) * s)


@figure("t3-09-value-of-a-yes", size=(5.3, 2.8), kind="drawing",
        alt="Two bars, each a hundred units wide. Top bar, of every hundred the test calls harmful: about 31 are truly harmful "
            "(the worth of a yes) and 69 are false alarms. Bottom bar, of every hundred it calls safe: about 97 are truly safe (the "
            "worth of a no) and 3 are missed. The worth of a yes is far smaller than the worth of a no, because harm is rare.")
def value(c):
    page(c, 5.3, 2.8)
    ppv = right_alarms(FINDS, CLEARS, PREV)
    npv = _npv(FINDS, CLEARS, PREV)
    k = 10.0 / 100                                   # 100 units over 10 cm
    x0 = 2.6
    for y, share, right_lab, wrong_lab, head in (
            (5.2, ppv, "truly harmful", "false alarm", "of 100 it calls harmful"),
            (2.2, npv, "truly safe", "missed", "of 100 it calls safe")):
        r = round(100 * share)
        words(c, x0 - 0.3, y + 0.75, head, pos="left", colour="ink", size="small")
        c.polygon([(x0, y), (x0 + r * k, y), (x0 + r * k, y + 0.6), (x0, y + 0.6)],
                  fill=tint(RIGHT, 0.5), color=RIGHT, width=0.8)
        c.polygon([(x0 + r * k, y), (x0 + 100 * k, y), (x0 + 100 * k, y + 0.6), (x0 + r * k, y + 0.6)],
                  fill=tint(GREY, 0.6), color=GREY, width=0.8)
        words(c, x0 + r * k / 2, y + 0.3, str(r), colour=RIGHT)
        words(c, x0 + (r + 100) * k / 2, y + 0.3, str(100 - r), colour="ink")
        words(c, x0 + r * k / 2, y - 0.35, right_lab, colour=RIGHT, size="small")
        words(c, x0 + (r + 100) * k / 2, y - 0.35, wrong_lab, colour=WRONG, size="small")
    says(c, 13.2, 0.4, "computed for finds 80, clears 80, one harmful in ten")
