"""O3, Chapter 8, fig:kie-not-slow. Three questions, what each of the two explanations foretells, and what was measured."""

from _o3_08 import FULL, GREY, cross, figure, frame, hook, page, say
ROWS = [("How large?", ("at most 1.41", False), ("up to 6.9", True), "about 7"),
        ("When it gets warm?", ("stays the same", False), ("falls", True), "falls"),
        ("Can the heavy one win?", ("never", False), ("yes, if the gap grows", True), "yes")]
X = (0.3, 4.6, 7.75, 11.75)


@figure("o3-08-not-slow-because-heavy", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with three tests. Slower atoms foretell at most 1.41, no change with temperature, and that the heavy one never wins: a cross "
            "each time. The energy that is left foretells up to 6.9, a fall, and a win when the gap grows: a hook each time.")
def not_slow(c):
    page(c, FULL, 1.75)
    frame(c, 0.1, 0.15, 13.35, 4.3)
    c.segment((0.1, 3.3), (13.35, 3.3), color=GREY, width=0.8)
    for x in (4.4, 7.55, 11.55):
        c.segment((x, 0.15), (x, 4.3), color=GREY, width=0.6)
    for x, t in zip(X[1:], ("slower atoms", "the energy that is left", "measured"), strict=True):
        say(c, x, 3.78, r"\textbf{" + t + "}" if t == "measured" else t, pos="right")
    for k, (q, (a, _), (b, _), m) in enumerate(ROWS):
        y = 2.8 - 0.95 * k
        say(c, X[0], y, q, pos="right")
        say(c, X[1], y, a, pos="right")
        cross(c, 7.25, y, 0.12)
        say(c, X[2], y, b, pos="right")
        hook(c, 11.2, y, 0.16)
        say(c, X[3], y, m, pos="right")
