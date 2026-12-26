"""P5, Chapter 13, fig:sky-summary-map. One question for the air and for the stars."""

from _p5_13 import BACK, BAND, BITE, COOL, FULL, GREY, WARM, Frame, box, figure, line_light, page, say, says, stop, warm

H = 3.4


@figure("p5-13-summary-map", size=(FULL, H), kind="map",
        alt="At the top a box with the question: from where does this light come, and how warm is it there? Three arrows go down from it to three small pictures. No gas takes it: the light at 900 touches the curve of 288 kelvin, the ground. All floors take it: the light at 667 touches the curve of 220 kelvin, the high air. Which levels are full: the second line of carbon monoxide is 10.6 times as strong as the first, a cloud of 10 kelvin.")
def draw(c):
    page(c, FULL, H)
    box(c, 6.73, 7.75, 9.6, 1.1, ["From where does this light come,", "and how warm is it there?"], GREY, strong=True)
    xs = (0.5, 4.75, 9.0)
    ends = ((2.4, WARM, ("nobody", "takes it")), (6.65, BITE, ("every floor", "takes it")), (10.9, COOL, ("the levels", "are filled")))
    for x, colour, words in ends:
        c.arrow((x, 7.15), (x, 5.75), color=colour, width=1.3)
        for i, w in enumerate(words):
            say(c, x + 0.15, 6.65 - 0.4 * i, w, size="footnotesize", color=colour)
    for x in xs:
        c.rounded_rect(x, 0.95, x + 3.9, 5.65, 0.12, color="muted", width=0.8, fill="white", layer=BACK)
    for k, (T, nu, colour) in enumerate(((288, 900, WARM), (220, BAND, BITE))):
        x = xs[k]
        f = Frame(c, (540, 960), (0, 450), (x + 0.25, 1.55, x + 3.65, 4.6))
        line = [f(540 + 3 * i, warm(540 + 3 * i, stop(420, 540 + 3 * i - BAND)[1])) for i in range(141)]
        c.path([f(540 + 10 * i, warm(540 + 10 * i, T)) for i in range(43)], color=colour, width=1.0, dash="dashed")
        c.path(line, color="ink", width=1.2)
        c.segment(f(540, 0), f(960, 0), width=0.8)
        c.circle(f(nu, warm(nu, T)), 0.1, color=colour, width=0.8, fill=colour)
        say(c, *(f(nu, 0) - (0, 0.27)), f"{nu} cm⁻¹", pos="center", size="footnotesize")
        say(c, x + 1.95, 5.25, ("288 K: the ground", "220 K: high air")[k], pos="center", color=colour)
    x = xs[2]
    ratio = line_light(2, 10) / line_light(1, 10)
    c.segment((x + 0.3, 1.55), (x + 3.6, 1.55), width=0.8)
    for j, at in ((1, 1.1), (2, 2.7)):
        h = 2.9 * line_light(j, 10) / line_light(2, 10)
        c.polygon([(x + at - 0.09, 1.55), (x + at + 0.09, 1.55), (x + at + 0.09, 1.55 + h), (x + at - 0.09, 1.55 + h)], color=COOL, width=0.6, fill=COOL)
    say(c, x + 1.1, 1.28, "115 GHz", pos="center", size="footnotesize")
    say(c, x + 2.75, 1.28, "231 GHz", pos="center", size="footnotesize")
    say(c, x + 2.45, 3.3, f"{ratio:.1f} times", pos="left", size="footnotesize")
    say(c, x + 1.95, 5.25, "10 K: a cloud", pos="center", color=COOL)
    say(c, 0.5, 0.4, "and a line that is moved tells the speed", size="footnotesize", color="mutedtext")
    says(c, 13.0, 0.4, "calculated")
