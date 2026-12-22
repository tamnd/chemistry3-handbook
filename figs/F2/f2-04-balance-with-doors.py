"""F2, Chapter 4, fig:wei-balance-with-doors. A kitchen scale and an analytical balance, with the parts that keep the air out."""

from _f2_04 import STEEL, WATER, boat, display, heap, scale, tint

from chb.figlib import FULL, figure


def note(c, p, q, words, pos="right"):
    c.path([p, q], color="muted", width=0.5)
    c.text(q, words, pos=pos, gap=2)


@figure("f2-04-balance-with-doors", size=(FULL, 2.9), kind="apparatus",
        alt="Left: a kitchen scale, open to the air, with a heap of powder. It shows 5 grams. Right: a laboratory balance with a glass box "
            "round its pan. It shows 5.0318 grams. Lines name the glass doors, the pan, the bubble in its ring and a foot that turns.")
def balance_with_doors(c):
    top = scale(c, 0, 0, "5 g", w=3.0)
    boat(c, 0, top, 1.5)
    heap(c, 0, top + 0.03, 1.0)
    c.text((0, -0.55), "kitchen scale")
    c.text((0, -1.0), "step 1 g", color="muted")
    x = 7.0
    for s in (-1, 1):
        c.polygon([(x + s * 1.75 - 0.2, -0.16), (x + s * 1.75 + 0.2, -0.16), (x + s * 1.75 + 0.14, 0), (x + s * 1.75 - 0.14, 0)],
                  fill=tint(STEEL, 0.3), width=0.7)
    c.rounded_rect(x - 2.1, 0, x + 2.1, 1.0, 0.1, fill=tint(STEEL, 0.72), width=0.9)
    display(c, x, 0.5, 2.4, 0.62, "5.0318 g")
    c.circle((x + 1.68, 0.62), 0.2, fill="white", width=0.7)
    c.circle((x + 1.68, 0.62), 0.09, fill=tint(WATER, 0.5), color=WATER, width=0.5)
    c.polygon([(x - 1.7, 1.0), (x + 1.7, 1.0), (x + 1.7, 3.7), (x - 1.7, 3.7)], fill=tint(WATER, 0.93), width=1.0)
    c.segment((x - 0.0, 3.7), (x - 0.0, 3.86), width=2.0, color=STEEL)
    c.segment((x, 1.0), (x, 1.3), width=2.2, color=STEEL)
    c.rounded_rect(x - 0.9, 1.3, x + 0.9, 1.4, 0.05, fill=tint(STEEL, 0.4), width=0.7)
    boat(c, x, 1.4, 1.3, 0.28)
    heap(c, x, 1.43, 0.85)
    c.text((x, -0.55), "analytical balance")
    c.text((x, -1.0), "step 0.0001 g", color="muted")
    note(c, (x + 1.7, 3.2), (x + 2.5, 3.2), "glass doors")
    note(c, (x + 0.9, 1.35), (x + 2.5, 1.95), "pan")
    note(c, (x + 1.88, 0.64), (x + 2.5, 0.75), "bubble in its ring")
    note(c, (x + 1.93, -0.1), (x + 2.5, -0.1), "foot that turns")
