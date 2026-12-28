"""M3, Chapter 1, Section 3, check. Four stories, one for each corner."""

# names
from _m3 import GREY, LINE, POLYMER, page, says, soft, words

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 2.75
STORIES = (("A", ["A knife lay in a camp fire.", "Now it is soft and gets", "blunt on the first apple."]), ("B", ["A china cup breaks on its", "first day. In its wall is a", "chain of small holes."]),
           ("C", ["The table tested a plastic", "hook in a cool room. In a", "hot car the hook sags."]), ("D", ["Copper carries the heat as", "the table says. So does the", "copper handle, and it burns."]))


@figure("m3-01-check-which-corner", size=(FULL, H), kind="story",
        alt="Four cards with small drawings. A, a knife that lay in a fire is soft. B, a new cup with a chain of holes in its wall breaks. C, a plastic hook tested in a cool room sags in a hot car. D, a copper pan with a copper handle burns the hand.")
def draw(c):
    page(c, FULL, H)
    for k, (name, lines) in enumerate(STORIES):
        x, y = 0.2 + 6.65 * (k % 2), 3.75 - 3.05 * (k // 2)
        c.rounded_rect(x, y, x + 6.45, y + 2.85, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.95), layer=BACK)
        words(c, x + 0.35, y + 2.45, rf"\textbf{{{name}}}")
        words(c, x + 2.3, y + 1.35, lines, pos="right", gap=0)
        u, v = x + 1.2, y + 1.25
        if k == 0:
            c.path([(u - 0.75, v - 0.1), (u + 0.1, v - 0.1), (u + 0.1, v + 0.22), (u - 0.4, v + 0.22)], closed=True, color=LINE, width=1.0, fill="#C9CED6")
            c.path([(u + 0.1, v - 0.1), (u + 0.85, v - 0.1), (u + 0.85, v + 0.16), (u + 0.1, v + 0.16)], closed=True, color=LINE, width=1.0, fill="#78350F")
            for s, colour in ((1.0, "#F97316"), (0.55, "#FDE047")):
                flame = [(-0.42, 0), (-0.5, 0.35), (-0.25, 0.3), (-0.12, 0.8), (0.12, 0.42), (0.3, 0.6), (0.42, 0.2), (0.35, 0)]
                c.path([(u - 0.35 + s * a, v - 1.0 + s * b) for a, b in flame], closed=True, color=None, width=0, fill=colour)
        elif k == 1:
            c.path([(u - 0.65, v + 0.6), (u + 0.65, v + 0.6), (u + 0.4, v - 0.7), (u - 0.4, v - 0.7)], closed=True, color=LINE, width=1.1, fill="#FAFAF9")
            c.arc((u + 0.62, v + 0.05), 0.33, -100, 75, color=LINE, width=2.0)
            for i in range(8):
                c.circle((u - 0.4 + 0.1 * i, v + 0.42 - 0.13 * i), 0.045, n=16, fill=LINE, color=LINE, width=0.3)
        elif k == 2:
            c.segment((u - 0.6, v + 0.85), (u + 0.6, v + 0.85), color=LINE, width=2.2)
            c.path(soft([(u, v + 0.85), (u, v + 0.1), (u + 0.02, v - 0.35), (u + 0.35, v - 0.45), (u + 0.6, v - 0.2)]), color="#D1D5DB", width=3.6, layer=FILL)
            c.path(soft([(u, v + 0.85), (u, v + 0.05), (u + 0.05, v - 0.55), (u + 0.35, v - 0.85), (u + 0.75, v - 0.95)]), color=POLYMER, width=4.0)
        else:
            c.path([(u - 0.95, v + 0.25), (u + 0.2, v + 0.25), (u + 0.12, v - 0.35), (u - 0.87, v - 0.35)], closed=True, color="#7C2D12", width=1.0, fill="#D08B5B")
            c.path([(u + 0.18, v + 0.16), (u + 0.95, v + 0.3), (u + 0.95, v + 0.16), (u + 0.17, v + 0.0)], closed=True, color="#7C2D12", width=1.0, fill="#D08B5B")
            for i in range(3):
                c.path(soft([(u + 0.4 + 0.2 * i, v + 0.42), (u + 0.33 + 0.2 * i, v + 0.57), (u + 0.47 + 0.2 * i, v + 0.72), (u + 0.4 + 0.2 * i, v + 0.87)]), color="#B91C1C", width=1.0)
    says(c, 13.35, 0.27, "invented, for the question")
