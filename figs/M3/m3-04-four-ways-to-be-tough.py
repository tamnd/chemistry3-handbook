"""M3, Chapter 4, section 6. Four ways to stop a crack: flow, bridge, turn aside, press together."""

# names
import math

from _crack import crack, plate
from _m3 import CERAMIC, COMPOSITE, CRACK, METAL, PULL, arrow, page, rect, says, words

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint
# end

H = 3.3
CARDS = (("flow", METAL, ["metals"]), ("bridge", COMPOSITE, ["wood, paper,", "fibres in plastic"]), ("turn aside", CERAMIC, ["mother of pearl"]), ("press together", PULL, ["tempered glass"]))


@figure("m3-04-four-ways-to-be-tough", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four small plates, each with a red crack that enters from the left. Flow: the end of the crack is round and a zone of metal around it is marked by short glide lines. Bridge: threads cross the crack and hold its two faces together. Turn aside: a wall of thin bricks, and the crack runs along the joints in steps. Press together: arrows push the surface together, and the crack stays short and closed.")
def ways(c):
    page(c, FULL, H)
    for i, (name, colour, who) in enumerate(CARDS):
        x0 = 0.35 + 3.3 * i
        x1, y0, y1, y = x0 + 2.9, 2.2, 6.7, 4.45
        words(c, (x0 + x1) / 2, 7.35, rf"\textbf{{{name}}}", colour=colour)
        words(c, (x0 + x1) / 2, 1.5, who, colour="mutedtext", line=0.42)
        if name != "turn aside":
            plate(c, x0, y0, x1, y1, colour=colour, share=0.88)
        if name == "flow":
            c.polygon([(x0 + 1.75 + 0.85 * math.cos(math.pi * t / 30), y + 1.25 * math.sin(math.pi * t / 30)) for t in range(60)], fill=tint(colour, 0.66), color=colour, width=0.6, layer=FILL)
            for k in range(-3, 4):
                for s in (-1, 1):
                    u, v = x0 + 1.75 + 0.2 * k, y + s * (0.95 - 0.06 * k * k)
                    c.segment((u - 0.14, v - s * 0.16), (u + 0.14, v + s * 0.16), color=colour, width=1.0)
            tip = [(x0 + 1.35 + 0.22 * math.sin(math.pi * t / 8), y + 0.22 * math.cos(math.pi * t / 8)) for t in range(9)]
            c.polygon([(x0, y + 0.3), *tip, (x0, y - 0.3)], fill="#ffffff", color=CRACK, width=1.4, layer=MAIN)
        elif name == "bridge":
            for k in range(9):
                u = x0 + 0.3 + 0.29 * k
                c.segment((u, y0 + 0.15), (u, y1 - 0.15), color=colour, width=1.3, layer=MARK)
            crack(c, x0, y, 2.2, opening=0.66)
        elif name == "turn aside":
            rows, hb, wb = 9, (y1 - y0) / 9, 1.16
            c.rounded_rect(x0, y0, x1, y1, 0.01, color=colour, width=1.0, fill=tint(colour, 0.35), layer=BACK)
            for k in range(rows):
                u = x0 - (wb / 2 if k % 2 else 0)
                while u < x1 - 0.02:
                    a, b = max(u + 0.03, x0), min(u + wb - 0.03, x1)
                    if b - a > 0.05:
                        rect(c, a, y0 + k * hb + 0.035, b, y0 + (k + 1) * hb - 0.035, colour=colour, width=0.5, fill=tint(colour, 0.85), layer=FILL)
                    u += wb
            # along the joints: rows 5, 4, 3 with steps of half a brick
            j = [y0 + k * hb for k in range(rows + 1)]
            c.path([(x0, j[6]), (x0 + wb / 2, j[6]), (x0 + wb / 2, j[5]), (x0 + wb, j[5]), (x0 + wb, j[4]), (x0 + 1.5 * wb, j[4]), (x0 + 1.5 * wb, j[3]), (x0 + 2 * wb, j[3])], color=CRACK, width=2.4, layer=MARK)
        else:
            c.path([(x0, y0), (x0 + 0.7, y0), (x0 + 0.7, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(PULL, 0.66), layer=FILL)
            for s in (-1, 1):
                arrow(c, x0 + 0.38, y + s * 1.8, x0 + 0.38, y + s * 0.55)
            c.segment((x0, y), (x0 + 0.42, y), color=CRACK, width=2.6)
            words(c, x0 + 1.85, y, ["the inside", "pays with", "a pull"], colour="mutedtext", line=0.42)
    says(c, 13.35, 0.22, "drawn, not to scale")
