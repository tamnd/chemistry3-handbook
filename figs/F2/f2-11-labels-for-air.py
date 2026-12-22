"""F2, Chapter 11, fig:air-labels. The part about air and water of four labels, after Annex VI of Regulation (EC) No 1272/2008. All four have the flame."""

from _f2_label import card, left, pictures

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = [("a", "White phosphorus", ["Catches fire spontaneously", "if exposed to air."]), ("b", "Sodium", ["In contact with water releases", "flammable gases which may", "ignite spontaneously."]),
         ("c", "Sodium dithionite", ["Self-heating; may catch fire."]), ("d", "Diethyl ether", ["May form peroxides", "(shortened)."])]


@figure("f2-11-labels-for-air", size=(FULL, 2.55), kind="drawing",
        alt="Parts of four labels, each with the flame and the word Danger. (a) White phosphorus: Catches fire spontaneously if exposed to air. (b) Sodium: In contact with water releases "
            "flammable gases which may ignite spontaneously. (c) Sodium dithionite: Self-heating; may catch fire. (d) Diethyl ether: May form peroxides, shortened.")
def labels(c):
    c.view(0, 13.4, 0, 6.45)
    for i, (letter, name, say) in enumerate(CARDS):
        x, y = 0.05 + 6.8 * (i % 2), 3.35 - 3.3 * (i // 2)
        card(c, x, y, x + 6.5, y + 3.05)
        left(c, x + 0.25, y + 2.6, f"({letter})", color="mutedtext")
        left(c, x + 1.0, y + 2.6, name, size="large")
        pictures(c, x + 0.15, y + 1.15, 0.8, ["GHS02"])
        left(c, x + 2.0, y + 1.85, "Danger", size="large")
        left(c, x + 2.0, y + 1.25, say)
