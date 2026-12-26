"""F6, Chapter 12, fig:brd-error-one-man. One chair against eight."""

from _f6_12 import (
    FULL,
    INK,
    SLIP,
    SOURCE,
    WOOD,
    bold,
    box,
    chair,
    figure,
    page,
    say,
    tint,
)

WHO = (("Bauer", "proposed"), ("Falkenhayn", "agreed"), ("Haber", "proposed"), ("Deimling", "agreed"), ("Ilse", "agreed"), ("Peterson", "commanded"), ("officers", "obeyed"), ("chemists", "joined"))


@figure("f6-12-error-one-man", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="Left, in an orange frame with the words the idea: one chair with the card Haber. Right, in a blue frame with the words the people: eight chairs. Bauer, proposed; Falkenhayn, agreed; Haber, proposed; Deimling, agreed; Ilse, agreed; Peterson, commanded; officers, obeyed; chemists, joined.")
def one(c):
    page(c, FULL, 2.55)
    box(c, 0.05, 0.1, 3.1, 5.85, SLIP, tint(SLIP, 0.95), 1.4)
    box(c, 3.4, 0.1, 13.4, 5.85, SOURCE, "white", 1.4)
    say(c, 1.57, 6.17, bold("the idea"), color=SLIP, size="small")
    say(c, 8.4, 6.17, bold("the people"), color=SOURCE, size="small")
    chair(c, 1.57, 2.1, 1.05, INK, "Haber")
    say(c, 1.57, 1.5, "one man", color=SLIP)
    for k, (name, words) in enumerate(WHO):
        x, y = 4.68 + 2.48 * (k % 4), 3.6 - 2.75 * (k // 4)
        chair(c, x, y, 0.94, WOOD, name)
        say(c, x, y - 0.3, words, color=SOURCE)
