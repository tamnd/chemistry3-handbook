"""A2, Chapter 5, fig:ifr-uv-what-it-sees. The energy of a mole of packets, from the infrared to the ultraviolet, on one scale."""

from _a2_05 import FULL, GREY, INFRARED, WIDTH, page, text, tint

from chb.figlib import figure

H = 2.6
E = lambda nm: 119627 / nm                                                  # kJ/mol, as in the text
ZONES = ((E(1e7 / 600), E(1e7 / 4000), "infrared", "a bond", "swings", "", INFRARED), (E(700), E(400), "visible", "an electron", "goes up in", "a long row", "ink"), (E(400), E(200), "ultraviolet", "an electron", "goes up in", "a short row", "ink"))
assert [round(x) for x in (E(700), E(400), E(254), E(200))] == [171, 299, 471, 598] and round(E(1e7 / 1715), 1) == 20.5


@figure("a2-05-uv-what-it-sees", size=(FULL, H), kind="graph",
        alt="An axis of energy from 0 to 600 kilojoules per mole. The infrared is a narrow strip near zero with the packet of 1715 at 20.5. The visible light goes from 171 to 299, the ultraviolet from there to 598. Two marks stand at 331 for a C-C bond and at 416 for a C-H bond.")
def energy(c):
    page(c, FULL, H)
    x = lambda e: 0.4 + e / 610 * (WIDTH - 0.8)
    low, high = 1.3, 3.6
    for a, b, name, one, two, three, ink in ZONES:
        c.polygon([(x(a), low), (x(b), low), (x(b), high), (x(a), high)], color=ink, width=0.8, fill=tint(INFRARED if ink == INFRARED else GREY, 0.75 if name == "infrared" else 0.92 if name == "visible" else 0.82))
        m = (x(a) + x(b)) / 2 if name != "ultraviolet" else (x(416) + x(b)) / 2
        if name != "infrared":
            text(c, m, 3.2, name, size="small")
            for k, words in enumerate((one, two, three)):
                text(c, m, 2.5 - 0.42 * k, words)
    text(c, x(48) + 0.12, 3.2, "infrared", pos="right", gap=0, size="small", color=INFRARED)
    text(c, x(48) + 0.12, 2.5, "a bond", pos="right", gap=0, color=INFRARED)
    text(c, x(48) + 0.12, 2.08, "swings", pos="right", gap=0, color=INFRARED)
    c.arrow((x(0), low), (x(610) + 0.3, low), width=0.8)
    for e in range(0, 601, 100):
        c.tick((x(e), low), (0, 1), length=5)
        text(c, x(e), low, str(e), pos="below", gap=4)
    text(c, WIDTH / 2, 0.32, "energy in kJ for each mole of packets", size="small")
    for e, words, ink in ((20.5, "C=O swings: 20.5", INFRARED), (331, "C-C: 331", "ink"), (416, "C-H: 416", "ink")):
        c.segment((x(e), low), (x(e), 4.3), color=ink, width=1.6)
        text(c, x(e) - (0.3 if e < 100 else 0), 4.6, words, size="small", color=ink, pos="right" if e < 100 else "center", gap=0)
    text(c, x(373), 5.35, "to break a bond, on the average", size="small")
    c.path([(x(331) - 0.7, 5.02), (x(331) - 0.7, 5.1), (x(416) + 0.7, 5.1), (x(416) + 0.7, 5.02)], width=0.7)
