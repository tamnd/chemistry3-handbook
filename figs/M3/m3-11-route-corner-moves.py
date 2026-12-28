"""M3, Chapter 11, Section 11.1. Four corners of a material, and the one that a hand can turn."""

# names
from _m3 import PULL, page, rect, says, words

from chb.figlib import BACK, FULL, figure
# end

H = 2.5


@figure("m3-11-route-corner-moves", size=(FULL, H), kind="drawing",
        alt="Four boxes with arrows. At the bottom, process: press a powder and heat it. On the left, structure: grains with few pores. On the right, property: white and firm. On top, performance: a cup that holds. A hand turns only the lowest box.")
def draw(c):
    page(c, FULL, H)
    boxes = {"process": (6.73, 1.1, "how it was made", "powder, pressed and joined"), "structure": (2.45, 3.2, "structure", "grains with a few pores"),
             "property": (11.0, 3.2, "property", "white, stiff, brittle"), "job": (6.73, 5.3, "performance", "a cup that lasts for years")}
    for a, b in (("structure", "property"), ("structure", "job"), ("property", "job")):
        c.segment(boxes[a][:2], boxes[b][:2], color="#94A3B8", width=1.4, layer=BACK)
    for b in ("structure", "property"):
        x, y = boxes[b][:2]
        sign = 1 if x > 6 else -1
        c.path([(6.73 + sign * 1.6, 1.68), (x - sign * 0.6, 2.62)], color=PULL, width=2.2, arrow="->")
    for key, (x, y, head, say) in boxes.items():
        rect(c, x - 2.2, y - 0.55, x + 2.2, y + 0.55, colour=PULL if key == "process" else "#475569", width=2.0 if key == "process" else 1.1, fill="#E4ECFB" if key == "process" else "#FFFFFF")
        words(c, x, y, [r"\textbf{" + head + "}", say], line=0.44)
    words(c, 9.15, 1.1, ["a hand can turn", "only this corner"], pos="right", colour=PULL)
    says(c, 13.35, 0.3, "drawn")
