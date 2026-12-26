"""P5, Chapter 1, fig:wlt-map-of-the-light. Which light does which job, over seven factors of ten."""

from _p5_01 import BACK, FULL, GREY, JUMP, LOST, SHAKE, TURN, figure, math, molecule, page, say, tint

H = 3.1
NAMES = {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000", 5: r"$10^5$", 6: r"$10^6$"}
REGIONS = ((0.1, 300, TURN, ("turns", "Chapter 3"), "turn", 0), (300, 4000, SHAKE, ("shakes", "Chapters", "4 to 7"), "shake", 0),
           (14000, 1.2e5, JUMP, ("lifted", "Chapters", "8 and 9"), "jump", 0), (7.0e4, 1.0e6, LOST, ("knocked out", "Chapter 11"), "lose", 1))


@figure("p5-01-map-of-the-light", size=(FULL, H), kind="graph",
        alt="An axis from 0.1 to a million waves for each centimetre. Green, up to about 300: light turns the molecule, Chapter 3. Orange, about 300 to 4000: it shakes it, Chapters 4 to 7. Violet, from 14,000 on: it lifts an electron, Chapters 8 and 9. Grey, from about 70,000 on: it knocks an electron out, Chapter 11. A narrow bright strip between 14,300 and 25,000 is the visible light.")
def draw(c):
    page(c, FULL, H)

    def x(v):
        return 0.6 + 1.76 * (math.log10(v) + 1)
    c.polygon([(x(14300), 1.6), (x(25000), 1.6), (x(25000), 6.4), (x(14300), 6.4)], color="muted", width=0.5, fill="#FBF3CF", layer=BACK)
    say(c, (x(14300) + x(25000)) / 2, 6.7, "visible", pos="center", size="footnotesize")
    for a, b, colour, words, job, row in REGIONS:
        y0, y1 = (1.75, 3.25) if row == 0 else (3.4, 4.6)
        for k in range(4):                                          # a soft border: four boxes, each a little smaller and darker
            c.polygon([(x(a) + 0.07 * k, y0), (x(b) - 0.07 * k, y0), (x(b) - 0.07 * k, y1), (x(a) + 0.07 * k, y1)], color=tint(colour, 0.9 - 0.1 * k), width=0.1, fill=tint(colour, 0.9 - 0.1 * k), layer=BACK)
        m = (x(a) + x(b)) / 2
        for k, line in enumerate(words):
            say(c, m, (y0 + y1) / 2 + 0.44 * ((len(words) - 1) / 2 - k), line, pos="center", color="ink" if k or job == "lose" else colour, size="footnotesize")
        molecule(c, m if job != "jump" else x(5e4) - 0.35, 5.45 if job in ("jump", "lose") else 4.25, job=job, bond=0.75)
    c.arrow((x(0.1), 1.6), (x(1e6) + 0.45, 1.6), width=1.0)
    for k, words in NAMES.items():
        c.tick((x(10 ** k), 1.6), (0, 1), length=5)
        say(c, x(10 ** k), 1.2, words, pos="center")
    for a, b, words in ((0.1, 300, "microwaves, far infrared"), (300, 4000, "infrared"), (4.0e4, 1.0e6, "ultraviolet")):
        c.segment((x(a) + 0.08, 0.95), (x(b) - 0.08, 0.95), color=GREY, width=1.0)
        say(c, (x(a) + x(b)) / 2, 0.65, words, pos="center", color="mutedtext", size="footnotesize")
    say(c, 13.4, 0.18, r"wavenumber, $\text{cm}^{-1}$", pos="left", color="mutedtext")
    say(c, 0.1, 7.4, "a larger packet, a larger job", color="mutedtext")
