"""M3, Chapter 6, fig:jnc-lab-pairs. The two boards of the lab on paper at the start."""

from _m3_06 import ELECTRON, FULL, HOLE, MARK, figure, page, say


def board(c, y, h, columns, w, each, words):
    mid = 6.65
    for i in range(-columns, columns + 1):
        c.segment((mid + i * w, y), (mid + i * w, y + h), color="muted", width=0.6)
    for level in (y, y + h):
        c.segment((mid - columns * w, level), (mid + columns * w, level), color="muted", width=0.6)
    c.segment((mid, y - 0.2), (mid, y + h + 0.2), color="ink", width=2.2)
    for i in range(columns):
        for k in range(each):
            level = y + h * (k + 0.5) / each
            x = mid - (i + 0.5) * w
            c.segment((x - 0.12, level), (x + 0.12, level), color=ELECTRON, width=1.6, layer=MARK)
            c.circle((mid + (i + 0.5) * w, level), 0.11, color=HOLE, width=1.3, fill="white", layer=MARK)
    say(c, mid, y + h + 0.5, words)


@figure("m3-06-lab-pairs", size=(FULL, 2.4), kind="structure",
        alt="Two boards, each with a thick upright line in the middle. Game one has ten columns on each side, with one minus sign in each on the left and one ring in each on the right. Game two has "
            "five columns on each side with four minus signs or four rings in each.")
def boards(c):
    page(c, FULL, 2.4)
    board(c, 4.2, 0.65, 10, 0.55, 1, "game one, few foreign atoms")
    board(c, 0.5, 2.1, 5, 0.55, 4, "game two, many foreign atoms")
