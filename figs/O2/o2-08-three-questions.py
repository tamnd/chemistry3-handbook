"""O2, Chapter 8, fig:mic-three-questions. The three questions that foretell the door."""

from _o2_08 import FAR, FULL, NEAR, figure, go, math, page, panel, say, tint

H = 2.75
ROWS = [("Can it fall off again?", "no: it stays near", "yes: far in the end"),
        ("Which end does its pair suit?", "small, on one atom", "large, gives way"),
        ("How crowded is each door?", "C=O open", "beta carbon open")]


@figure("o2-08-three-questions", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows with a question left, an orange box for the near door in the middle and a blue box for the far door right. The first row is larger and says counts most. 1: can it fall off again; no, it stays near, with a ball fixed to a wall; yes, far in the end, with a ball that goes away and comes to another place. "
            "2: which end does its pair suit; a small ball with a small cloud goes near, a large ball with a wide cloud goes far. 3: how crowded is each door; an open C=O or an open beta carbon.")
def three(c):
    page(c, FULL, H)
    say(c, 7.1, 6.68, r"\textbf{near door}", NEAR)
    say(c, 11.35, 6.68, r"\textbf{far door}", FAR)
    y1 = 6.4
    for k, (q, near, far) in enumerate(ROWS):
        high = 2.5 if not k else 1.8
        y0 = y1 - high
        m = (y0 + y1) / 2
        panel(c, 0.05, y0, 13.41, y1, fill="#F8FAFC" if not k else "white")
        c.circle((0.45, m + (0.35 if not k else 0)), 0.24, fill="ink", color=None)
        say(c, 0.45, m + (0.35 if not k else 0), r"\textbf{" + str(k + 1) + "}", "white")
        words = q.split(" ")
        half = (len(words) + 1) // 2
        lift = 0.35 if not k else 0
        say(c, 0.85, m + lift + 0.22, " ".join(words[:half]), "ink", "right")
        say(c, 0.85, m + lift - 0.22, " ".join(words[half:]), "ink", "right")
        if not k:
            say(c, 0.85, m - 0.55, "counts most", "#BE123C", "right")
        for x0, x1, text, colour in ((5.05, 9.1, near, NEAR), (9.3, 13.3, far, FAR)):
            c.rounded_rect(x0, y0 + 0.12, x1, y1 - 0.12, 0.12, color=colour, width=0.9, fill=tint(colour, 0.92))
            say(c, (x0 + x1) / 2, y0 + 0.38, text, colour)
        [first, second, third][k](c, 7.08, 11.3, m + 0.22)
        y1 = y0 - 0.12


def wall(c, x, y, h=0.5):
    c.segment((x, y - h), (x, y + h), color="ink", width=2.6)


def first(c, a, b, y):
    wall(c, a + 0.4, y, 0.6)
    c.circle((a + 0.13, y), 0.24, fill="#6B7280", color="ink", width=0.8)
    c.segment((a - 0.75, y), (a - 0.12, y), color="ink", width=1.0)
    say(c, a - 0.95, y, "R")
    x = b + 0.5
    wall(c, x, y, 0.75)
    c.circle((x - 0.27, y + 0.45), 0.22, fill="white", color="#6B7280", width=0.8, dash="dashed")
    c.circle((x - 0.27, y - 0.45), 0.24, fill="#E3C440", color="ink", width=0.8)
    c.path([(x - 0.6 - 0.75 * math.sin(t * math.pi / 12), y + 0.45 - 0.075 * t) for t in range(13)], color="ink", width=1.0, arrow="->")


def second(c, a, b, y):
    c.circle((a, y), 0.3, fill=tint("#0F6868", 0.6), color=None)
    c.circle((a, y), 0.14, fill="#6B7280", color="ink", width=0.8)
    c.rounded_rect(b - 1.15, y - 0.4, b + 1.15, y + 0.4, 0.38, fill=tint("#0F6868", 0.8), color=None)
    c.circle((b, y), 0.28, fill="#E3C440", color="ink", width=0.8)


def third(c, a, b, y):
    for x, colour in ((a, NEAR), (b, FAR)):
        for s in (-1, 1):
            c.segment((x + 0.4 * s, y), (x + 1.5 * s, y), color="ink", width=2.6)
        go(c, (x, y - 0.38), (x, y + 0.42), colour, 1.6)
