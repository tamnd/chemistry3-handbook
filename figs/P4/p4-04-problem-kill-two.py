"""P4, Chapter 4, fig:ste-problem-kill-two. Four lists for 2 A + B -> P."""

from _p4_04 import FULL, page, step

from chb.figlib import figure

LISTS = ((("A + B -> I", "slow"), ("I + A -> P", "fast")), (("2A <=> I", "fast"), ("I + B -> P", "slow")),
         (("A + B <=> I", "fast"), ("I + A -> P", "slow")), (("A -> I", "slow"), ("I + A -> J", "fast"), ("J + B -> P", "fast")))


@figure("p4-04-problem-kill-two", size=(FULL, 2.85), kind="mechanism",
        alt="Four lists. List 1: A and B give I, slow, then I and A give P, fast. List 2: 2 A give I and back, fast, then I and B give P, slow. List 3: A and B give I and back, fast, then I and A give P, slow. List 4: A gives I, slow, then I and A give J, fast, then J and B "
            "give P, fast.")
def four(c):
    page(c, FULL, 2.85)
    for i, steps in enumerate(LISTS):
        x, y = 0.1 + 6.75 * (i % 2), 6.85 - 3.2 * (i // 2)
        c.text((x, y), f"List {i + 1}", pos="right", gap=0)
        for k, (line, side) in enumerate(steps):
            step(c, x, y - 1.2 - 0.95 * k, 6.45, 0.8, k + 1, line, rf"\text{{{side}}}")
