"""I2, Chapter 1, fig:wer-check-puzzle. Three sentences about the yellow salt for the question."""

from _i2_01 import page

from chb.figlib import FULL, figure

LINES = (("A", "It always has six ammonia for one cobalt,", "never five and a half."),
         ("B", "Take it apart, and the weights of the parts", "add up to the weight of the salt."),
         ("C", "Six finished ammonia stay with a cobalt chloride", "that is finished too."))


@figure("i2-01-check-what-is-the-puzzle", size=(FULL, 1.65), aspect="auto", kind="story",
        alt="Three cards with sentences about the yellow salt. A: it always has six ammonia for one cobalt, never five and a half. B: take it "
            "apart, and the weights of the parts add up to the weight of the salt. C: six finished ammonia stay with a cobalt chloride that is "
            "finished too.")
def check_what_is_the_puzzle(c):
    page(c, FULL, 1.65)
    for k, (letter, *words) in enumerate(LINES):
        y = 2.88 - 1.38 * k
        c.rounded_rect(1.0, y, 12.4, y + 1.22, 0.12, color="muted", width=1.0)
        c.circle((1.75, y + 0.61), 0.34, fill="#E2E8F0", width=1.0)
        c.text((1.75, y + 0.61), rf"\textbf{{{letter}}}", gap=0)
        for i, line in enumerate(words):
            c.text((2.6, y + 0.87 - 0.5 * i), r"\strut " + line, pos="right", gap=0)
