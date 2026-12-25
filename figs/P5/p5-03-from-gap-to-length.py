"""P5, Chapter 3, fig:rgd-from-gap-to-length. Four steps from a comb to a length."""

from _p5_03 import CO_B, FULL, TURN, figure, page, say
from _p5_ideas import box, link

H = 1.55


@figure("p5-03-from-gap-to-length", size=(FULL, H), kind="map",
        alt="Four boxes in a row with arrows between them. The distance of two teeth, 3.845 waves in a centimetre; halved, it is the rotational constant, 1.9225; 168,576 divided by it is the moment of inertia, 87,684; "
            "divided by the reduced mass, 6.8562, and with the root taken, it is the length, 113.09 picometres.")
def draw(c):
    page(c, FULL, H)
    b, m = CO_B, 6.856209
    inertia = 168576 / b
    rows = ((r"$2\tilde B$", f"{2 * b:.3f} cm⁻¹", "two teeth"), (r"$\tilde B$", f"{b:.4f} cm⁻¹", "the constant"),
            ("$I$", f"{inertia:,.0f} u pm²", "the moment"), ("$R$", f"{(inertia / m) ** 0.5:.2f} pm", "the length"))
    last = None
    for k, (name, number, words) in enumerate(rows):
        x = 1.45 + 3.52 * k
        here = box(c, x, 1.95, 2.5, 1.35, [name, number], TURN, strong=k in (0, 3), line=0.55)
        say(c, x, 2.95, words, pos="center", color="mutedtext")
        if last:
            link(c, last, here)
        last = here
    for k, words in enumerate((["take half"], ["divide", "168,576 by it"], ["divide by", "6.8562 u,", "take the root"])):
        for n, w in enumerate(words):
            say(c, 3.21 + 3.52 * k, 0.98 - 0.36 * n, w, pos="center", color="mutedtext", size="footnotesize")
