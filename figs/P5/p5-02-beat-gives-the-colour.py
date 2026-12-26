"""P5, Chapter 2, fig:jmp-beat. The hands of states 1 and 2 of the box between two meetings, 3.67 fs apart."""

from _p5_02 import FULL, GREY, JUMP, UNIT, figure, math, page, say, says

H = 1.85
SWING = 1 / (3 * UNIT)


@figure("p5-02-beat-gives-the-colour", size=(FULL, H), kind="drawing",
        alt="Five clocks with two hands, from 0 to 3.67 femtoseconds. Both hands start at twelve. The slow one goes one third of a turn. The fast one goes one full turn and one third, and at the end the two point the same way again.")
def draw(c):
    page(c, FULL, H)
    for k in range(5):
        t, x = SWING * k / 4, 1.35 + 2.69 * k
        slow, fast = math.tau * UNIT * t, math.tau * 4 * UNIT * t
        c.circle((x, 3.0), 0.78, color=GREY, width=0.8)
        for m in range(12):
            a = math.tau * m / 12
            c.segment((x + 0.71 * math.sin(a), 3.0 + 0.71 * math.cos(a)), (x + 0.78 * math.sin(a), 3.0 + 0.78 * math.cos(a)), color=GREY, width=0.6)
        both = abs(math.cos(fast - slow) - 1) < 1e-6
        for a, r, colour, w in ((slow, 0.42, GREY, 2.6), (fast, 0.68, JUMP, 1.3)):
            c.arrow((x, 3.0), (x + r * math.sin(a), 3.0 + r * math.cos(a)), color=colour, width=w)
        say(c, x, 1.85, f"{1e15 * t:.2f} fs" if k else "0 fs", pos="center")
        if both:
            say(c, x, 4.2, "they meet", pos="center")
    say(c, 0.4, 1.05, "short thick hand: state 1, one turn in 11.0 fs", color=GREY)
    say(c, 0.4, 0.5, "long thin hand: state 2, one turn in 2.75 fs", color=JUMP)
    says(c, 13.3, 0.5, "calculated for a box of 1 nm")
