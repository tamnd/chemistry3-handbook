"""O3, Chapter 1: lab two left."""

from _o3_01 import MODELS, blank, frame, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-lab-two-left", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Two boxes. A1: hydroxide comes in, stays, and later the group leaves. A2: hydroxide comes in while the group leaves. "
            "Under both boxes stands: what I would measure, and an empty line. In each box stands: forbids, and an empty line.")
def lab_two_left(c):
    page(c, FULL, 1.85)
    for k, (t, say) in enumerate((("A1", ["Hydroxide comes in and stays.", "Later the group leaves."]), ("A2", ["Hydroxide comes in", "while the group leaves."]))):
        x0 = 0.12 + 6.8 * k
        frame(c, x0, 1.2, x0 + 6.48, 4.55, MODELS["A"], 0.95)
        c.circle((x0 + 0.6, 3.75), 0.36, fill=tint(MODELS["A"], 0.86), color=MODELS["A"], width=1.2)
        words(c, x0 + 0.6, 3.75, t, MODELS["A"])
        lines(c, x0 + 1.25, 3.75, say, pos="right")
        words(c, x0 + 0.3, 2.15, "It forbids:", "mutedtext", pos="right")
        blank(c, x0 + 2.2, 2.0, 4.0)
    words(c, 0.42, 0.55, "I would measure:", "mutedtext", pos="right")
    blank(c, 3.3, 0.4, 9.9)
