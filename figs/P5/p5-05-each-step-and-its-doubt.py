"""P5, Chapter 5, fig:hcl-doubt. The chain once more, with the doubt of each step."""

from _p5_05 import FULL, LIGHT, MR, TURN, figure, length, page, say, says, tint

H = 3.0
LINE = 0.02


@figure("p5-05-each-step-and-its-doubt", size=(FULL, H), kind="drawing",
        alt="A table with six rows. A line, 2906.25, doubt 0.02, from the report. The lower constant from the first pair, 10.44, doubt 0.005, divided by 6. From the last pair, 10.440, doubt 0.0007, divided by 38. From all pairs, 10.441, doubt 0.001, many pairs. At the floor, 10.592, doubt 0.001, half a step back. The length, 127.46 picometres, doubt 0.01, a root halves the percent.")
def draw(c):
    page(c, FULL, H)
    two = LINE * 2 ** 0.5
    e = 1.5 * LIGHT[1] - 0.5 * LIGHT[2]
    assert f"{two / 6:.3f}" == "0.005" and f"{two / 38:.4f}" == "0.0007" and f"{e:.3f}" == "10.592"
    r = length(MR[0], e)
    assert f"{r:.2f}" == "127.46" and 0.004 < r * 0.001 / e / 2 < 0.015
    rows = [("a line, for example R(0)", "2906.25", "0.02", "the report says so"), (r"$\tilde B_0$ from the first pair", "10.44", "0.005", "divided by 6"),
            (r"$\tilde B_0$ from the last pair", "10.440", "0.0007", "divided by 38"), (r"$\tilde B_0$ from all pairs", "10.441", "0.001", "they agree that well"),
            (r"$\tilde B_\mathrm{e}$, at the floor", "10.592", "0.001", "half a step back"), (r"$R_\mathrm{e}$ in pm", "127.46", "0.01", "the root halves the percent")]
    top, step = 6.45, 0.85
    for x, words, pos in ((0.4, "step", "right"), (6.5, "number", "left"), (8.6, "doubt", "left"), (9.1, "reason", "right")):
        say(c, x, top + 0.65, words, pos=pos, color="mutedtext")
    c.segment((0.3, top + 0.35), (13.1, top + 0.35), width=0.8)
    c.rounded_rect(0.3, top - 5 * step - 0.38, 13.1, top - 5 * step + 0.38, 0.1, color=TURN, width=0.8, fill=tint(TURN, 0.88))
    for k, (a, b, d, why) in enumerate(rows):
        y = top - k * step
        say(c, 0.4, y, a)
        say(c, 6.5, y, b, pos="left")
        say(c, 8.6, y, "± " + d, pos="left")
        say(c, 9.1, y, why, color="mutedtext")
    says(c, 13.1, 0.4, "calculated for lines that are good to 0.02 cm⁻¹")
