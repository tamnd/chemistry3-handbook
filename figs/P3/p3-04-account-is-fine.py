"""P3, Chapter 4, fig:one-account-is-fine. The energy of cup and room, in the true film and in the false one."""

from _p3_04 import BIG, HEAT, STOCK, cup, flow, page, say, tint
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.5
Q = 250 * 4.18 * 60
assert round(Q) == 62700
balance([], Q - Q)


@figure("p3-04-account-is-fine", size=(FULL, H), kind="drawing",
        alt="Two dashed borders, each around a cup and a room. Left, as seen: heat goes from the cup to the room, the cup loses 62,700 joules and the room gains "
            "62,700 joules, the sum is zero. Right, the film backward: heat goes from the room to the cup, and the sum is zero again.")
def account(c):
    page(c, FULL, H)
    w = 6.45
    for x, title, s in ((0.05, "the film as seen", 1), (BIG - w - 0.05, "the film backward", -1)):
        c.rounded_rect(x, 1.05, x + w, 5.55, 0.18, color=STOCK, width=1.4, dash="dashed", fill=tint("#6B7280", 0.95))
        say(c, x + w / 2, 5.6, title, pos="above", gap=3)
        cup(c, x + 1.45, 3.0, 1.05, "coffee", warm=3 if s > 0 else 0)
        a, b = (x + 2.75, 3.85), (x + 4.35, 3.85)
        flow(c, *((a, b) if s > 0 else (b, a)), 1, 1, HEAT, 0.2)
        say(c, x + 3.55, 4.15, "heat", HEAT, "above")
        say(c, x + 5.4, 3.85, "the room")
        say(c, x + 1.45, 2.45, f"${'-' if s > 0 else '+'}62{{,}}700$ J", HEAT)
        say(c, x + 5.4, 2.45, f"${'+' if s > 0 else '-'}62{{,}}700$ J", HEAT)
        c.segment((x + 0.5, 2.05), (x + w - 0.5, 2.05), color=STOCK, width=0.7)
        say(c, x + w / 2, 1.6, "the sum: 0 J")
    say(c, BIG / 2, 0.45, "The first law is content with both.", "mutedtext")
