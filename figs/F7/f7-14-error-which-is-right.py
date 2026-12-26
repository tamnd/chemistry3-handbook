"""F7, Chapter 14, fig:flx-error-right. Two friends, two pictures of one fan, and each thinks that the other one is wrong."""

from _f7_14 import DARK, WRONG, page, polar, square, words

from chb.figlib import FULL, figure


def friend(c, x, y, s, shirt):
    c.path([(x - 0.62, y), (x - 0.5, y + 0.95), (x - 0.2, y + 1.15), (x + 0.2, y + 1.15), (x + 0.5, y + 0.95), (x + 0.62, y)], closed=True, color="ink", fill=shirt, width=1.0)
    c.circle((x, y + 1.62), 0.46, color="ink", fill="#FFFFFF", width=1.0)
    for d in (0.1, 0.32):
        c.circle((x + s * d, y + 1.7), 0.035, color="ink", fill="ink")
    c.segment((x + s * 0.06, y + 1.42), (x + s * 0.32, y + 1.42), width=1.2)
    c.path([(x + s * 0.45, y + 0.8), (x + s * 0.95, y + 0.55), (x + s * 1.35, y + 1.0)], color="ink", width=2.0)


@figure("f7-14-error-which-is-right", size=(FULL, 2.6), kind="story",
        alt="Two friends stand opposite each other. The one on the left holds a picture with three blades and says: it has three blades. The one on the right holds a picture with a grey disc and says: it is a disc. Each has put a cross on the picture of the other one. On both pictures the place for the time is empty.")
def quarrel(c):
    page(c, FULL, 2.6)
    for x, s, shirt, line in ((1.3, 1, "#A9C0F2", ("It has", "three blades!")), (12.16, -1, "#F6C98A", ("It is", "a disc!"))):
        friend(c, x, 0.4, s, shirt)
        m = (x + s * 2.95, 2.35)
        square(c, (m[0] - 1.5, m[1] - 1.75), (m[0] + 1.5, m[1] + 1.5), color="ink", fill="white", width=1.2)
        if s == 1:
            for k in range(3):
                pts = [polar(1.15, 70 + 120 * k + q, (m[0], m[1] + 0.15)) for q in range(0, 41, 4)]
                c.path([(m[0], m[1] + 0.15), *pts], closed=True, color=None, fill=DARK)
        else:
            c.circle((m[0], m[1] + 0.15), 1.15, color=None, fill="#AEB6C1")
        c.circle((m[0], m[1] + 0.15), 0.18, color=None, fill=DARK)
        c.circle((m[0], m[1] + 0.15), 1.25, color=DARK, width=1.2)
        c.text((m[0], m[1] - 1.42), "time:  ......", size="small", color=WRONG)
        words(c, (x + s * 0.55, 4.95), line)
        c.path([(x + s * 0.1, 4.35), (x + s * 0.05, 3.0)], color="muted", width=0.9)
    c.text((6.73, 5.75), "one fan", size="small", color="mutedtext")
    words(c, (6.73, 2.5), ("?",), size="large", color=WRONG)
