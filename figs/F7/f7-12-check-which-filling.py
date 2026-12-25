"""F7, Chapter 12, fig:brk-check-filling. Six ways to fill two shelves with three and two places."""

from _f7_12 import DARK, MIRROR, TURN, page

from chb.figlib import WIDE, boxes, figure

CASES = (("uuu", ""), ("uuu", "u"), ("222", "uu"), ("222", "2u"), ("222", ""), ("222", "u"))


@figure("f7-12-check-which-filling", size=(WIDE, 2.9), kind="drawing",
        alt="Six drawings with a lower shelf of three places and an upper shelf of two. First: three single electrons below. Second: three single ones below and one above. Third: three pairs below and two single ones above. Fourth: three pairs below, a pair and a single one above. Fifth: three pairs below and nothing above. Sixth: three pairs below and one single electron above.")
def six_ways(c):
    page(c, WIDE, 2.9)
    for k, (low, high) in enumerate(CASES):
        x, y = 1.05 + 3.55 * (k % 3), 4.35 - 3.6 * (k // 3)
        c.text((x - 0.62, y + 2.35), str(k + 1), size="small")
        for places, at, n, color in ((low, y, 3, TURN), (high, y + 1.55, 2, MIRROR)):
            a = x + (0 if n == 3 else 0.35)
            for j in range(n):
                c.segment((a + 0.7 * j, at), (a + 0.7 * j + 0.6, at), color=color, width=2.2)
                if j < len(places):
                    boxes.spin(c, a + 0.7 * j + 0.3, at, "ud" if places[j] == "2" else "u", height=0.85, color=DARK)
