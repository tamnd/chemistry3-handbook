"""E3, Chapter 8. The tray with six cups, and the card."""

from _e3_08 import BLUE, FILL, FULL, GREY, INK, RED, VIOLET, cup, field, figure, page, panel, swatch, tint, tone, words


@figure("e3-08-lab-cups-and-card", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Six clear cups on a tray. Cups 1 and 2 with vinegar are red, cups 3 and 4 as they are violet, cups 5 and 6 with "
             "soda blue. A phone lies on a pile of books beside the tray. Below stands the card: a grey field, a strip of seven "
             "tones numbered 1 to 7 from red over pink, violet, blue, blue-green and green to yellow, and a row of five "
             "strengths from 0 to 4.")
def lab_cups_and_card(c):
    page(c, FULL, 3.4)
    field(c, 0.5, 4.95, 9.6, 5.15, fill="#D6D3CB", color=GREY)
    for k, color in enumerate((RED, RED, VIOLET, VIOLET, BLUE, BLUE)):
        x = 1.35 + 1.48 * k
        cup(c, x, 5.17, 1.15, 1.75, color, 0.62)
        words(c, x, 7.25, str(k + 1))
    for x, name in ((2.09, "vinegar"), (5.05, "as they are"), (8.01, "soda")):
        words(c, x, 4.55, name)
    for k, color in enumerate(("#B7A98F", "#8FA3B7", "#A9B78F")):
        field(c, 10.7, 4.95 + 0.33 * k, 12.7, 5.25 + 0.33 * k, fill=color, color=GREY)
    c.rounded_rect(10.95, 5.98, 11.2, 7.6, 0.08, fill="#374151", color=INK, layer=FILL)
    c.segment((10.93, 7.2), (10.05, 7.6), color=GREY, width=0.7, dash="dashed")
    c.segment((10.93, 7.2), (10.05, 6.6), color=GREY, width=0.7, dash="dashed")
    words(c, 11.4, 6.8, "phone", pos="right")
    words(c, 11.7, 4.55, "books")
    panel(c, 0.5, 0.25, 12.95, 4.0)
    field(c, 0.9, 0.7, 2.7, 3.2, fill="#8E8E8E", color=GREY)
    words(c, 1.8, 3.6, "grey")
    for k in range(1, 8):
        swatch(c, 5.1 + 1.05 * (k - 1), 2.85, tone(k), 0.95, 0.6)
        words(c, 5.1 + 1.05 * (k - 1), 3.55, str(k))
    words(c, 4.45, 2.85, "tone", pos="left")
    for k in range(5):
        swatch(c, 5.1 + 1.05 * k, 1.05, tint(BLUE, 1 - k / 4) if k else "white", 0.95, 0.6)
        words(c, 5.1 + 1.05 * k, 1.75, str(k))
    words(c, 4.45, 1.05, "strength", pos="left")
