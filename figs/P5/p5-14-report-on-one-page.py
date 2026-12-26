"""P5, Chapter 14, fig:unk-report. The report of bottle A on one page, with its seven fields."""

from _p5_14 import BLUE, FULL, GREY, figure, page, say, says

H = 3.5


@figure("p5-14-report-on-one-page", size=(FULL, H), kind="drawing",
        alt="A page with seven rows. What was measured, is it good, what I saw, the suspects, two witnesses, what it is not, what I do not know. Beside each stands a short text for bottle A.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.3, 0.75, 13.2, 8.7, 0.1, color=GREY, width=1.0, fill="white")
    rows = (("1  Measured", "bottle A, infrared light, 2000 to 2260 cm⁻¹, a print of 1960"),
            ("2  Good?", "floor nearly flat, teeth end above the bottom; no scale of depth"),
            ("3  Seen", "teeth about 3.8 apart, a hole at 2143, no needle"),
            ("4  Suspects", "carbon monoxide, nitrous oxide, water, carbon dioxide"),
            ("5  Two witnesses", "the hole at 2143; the teeth, which give a bond of 113 pm"),
            ("6  It is not", "nitrous oxide: its teeth are 0.8 apart, and its place is 2224"),
            ("7  Not known", "how much of it; what else is in the bottle outside this piece"))
    for k, (a, b) in enumerate(rows):
        y = 8.15 - 1.08 * k
        say(c, 0.55, y, a, color=BLUE)
        say(c, 3.6, y, b)
        if k < 6:
            c.segment((0.5, y - 0.55), (13.0, y - 0.55), color="light", width=0.5)
    says(c, 13.2, 0.3, "drawn, for the bottle A of this chapter")
