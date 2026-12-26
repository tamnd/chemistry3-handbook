"""O3, Chapter 8, fig:kie-steps. A table with what three stories foretell for C1, C3 and C4, and with what was found."""

from _o3_08 import FILL, FULL, GREY, HEAVY, cross, figure, frame, hook, page, say, tint
ROWS = [("one step: both ends together", (1, 0, 1)), ("two steps: first the bond at C1", (1, 0, 0)), ("two steps: first the bond at C4", (0, 0, 1))]
X = (7.4, 9.5, 11.6)


@figure("o3-08-one-step-or-two-steps", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table with columns C1, C3 and C4. One step: above 1, 1.00, above 1. First the bond at C1: above 1, 1.00, 1.00. First the bond at C4: "
            "1.00, 1.00, above 1. Found: 1.022, 1.000, 1.019. Only the first row agrees.")
def steps(c):
    page(c, FULL, 2.05)
    frame(c, 0.1, 0.15, 13.35, 5.1)
    c.segment((0.1, 4.3), (13.35, 4.3), color=GREY, width=0.8)
    c.segment((0.1, 1.15), (13.35, 1.15), color="ink", width=1.1)
    say(c, 0.35, 4.7, "what each story foretells", "mutedtext", "right")
    for x, t in zip(X, ("C1", "C3", "C4"), strict=True):
        say(c, x, 4.7, t)
    for k, (t, busy) in enumerate(ROWS):
        y = 3.75 - 1.0 * k
        say(c, 0.35, y, t, pos="right")
        for x, b in zip(X, busy, strict=True):
            if b:
                c.rounded_rect(x - 0.75, y - 0.3, x + 0.75, y + 0.3, 0.1, fill=tint(HEAVY, 0.82), color=HEAVY, width=0.8, layer=FILL)
            say(c, x, y, "above 1" if b else "1.00")
        (hook if k == 0 else cross)(c, 12.95, y, 0.16)
    say(c, 0.35, 0.65, r"\textbf{found}", pos="right")
    for x, t in zip(X, ("1.022", "1.000", "1.019"), strict=True):
        say(c, x, 0.65, r"\textbf{" + t + "}")
