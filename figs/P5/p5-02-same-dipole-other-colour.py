"""P5, Chapter 2, fig:jmp-four-regions. A transition dipole of 1 D in four regions of light, and the life that follows."""

from _p5_02 import FULL, JUMP, SHAKE, TURN, figure, page, say, says

H = 2.05
ROWS = ((4, "4", "microwaves", "a molecule turns", TURN, "13.8 hours"), (2000, "2000", "infrared", "a bond shakes", SHAKE, "0.40 ms"),
        (20000, "20,000", "visible", "an electron jumps", JUMP, "0.40 µs"), (50000, "50,000", "ultraviolet", "an electron jumps", JUMP, "26 ns"))


@figure("p5-02-same-dipole-other-colour", size=(FULL, H), kind="drawing",
        alt="A table with four rows for one dipole of 1 debye. 4 waves per centimetre, microwaves, a molecule turns, 13.8 hours. 2000, infrared, a bond shakes, 0.40 milliseconds. 20,000, visible, an electron jumps, 0.40 microseconds. 50,000, ultraviolet, an electron jumps, 26 nanoseconds.")
def draw(c):
    page(c, FULL, H)
    cols = (2.3, 2.9, 5.6, 9.4)
    for x, pos, t in zip(cols, ("left", "right", "right", "right"), ("wavenumber, 1/cm", "light", "what happens", "life with 1 D"), strict=True):
        say(c, x + (0.55 if pos == "left" else 0.3), 4.8, t, pos=pos, color="mutedtext")
    c.segment((0.1, 4.45), (13.3, 4.45), width=0.9)
    for k, (place, words, light, what, colour, life) in enumerate(ROWS):
        y = 3.95 - 0.78 * k
        t = 1 / (3.136e-7 * place ** 3)
        assert {4: 13.8, 2000: 0.40, 20000: 0.40, 50000: 26}[place] == round(t / {4: 3600, 2000: 1e-3, 20000: 1e-6, 50000: 1e-9}[place], {4: 1, 50000: 0}.get(place, 2)), t
        say(c, cols[0], y, words, pos="left", size="normalsize")
        c.segment((3.0, y - 0.24), (3.0, y + 0.24), color=colour, width=4)
        say(c, 3.2, y, light)
        say(c, 5.9, y, what, color=colour)
        say(c, 9.7, y, life, size="normalsize")
        c.segment((0.1, y - 0.39), (13.3, y - 0.39), color="light", width=0.7)
    says(c, 13.3, 0.3, "calculated")
