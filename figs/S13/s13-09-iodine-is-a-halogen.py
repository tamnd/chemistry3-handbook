"""S13, Chapter 9, fig:mos-iodine-is-a-halogen. The salts that sodium makes with two columns of the table."""

from _s13 import page, tile
from _s13_09 import AMBER, TEAL

from chb.figlib import FULL, figure, tint

LEFT, RIGHT = ("O", "S", "Se", "Te"), ("F", "Cl", "Br", "I")


@figure("s13-09-iodine-is-a-halogen", size=(FULL, 2.55), kind="drawing",
        alt="Two columns of the table side by side. Oxygen, sulfur, selenium and tellurium make salts with two sodium: Na2O, Na2S, Na2Se, Na2Te. Fluorine, chlorine, bromine and iodine make salts with one sodium: NaF, NaCl, NaBr, NaI.")
def columns(c):
    page(c, FULL, 2.55)
    m, w, h = 1.27 * FULL, 1.35, 1.12
    for col, side in ((LEFT, -1), (RIGHT, 1)):
        colour = TEAL if side < 0 else AMBER
        for k, s in enumerate(col):
            y = 4.75 - 1.22 * k
            x = m + 0.06 if side > 0 else m - 0.06 - w
            tile(c, x, y - 0.15, s, "between" if s == "Te" else "nonmetal", "", "", w, h)
            u = m + side * (w + 2.35)
            c.rounded_rect(u - 1.05, y, u + 1.05, y + 0.82, 0.1, color=colour, width=0.9, fill=tint(colour, 0.9))
            c.label((u, y + 0.41), rf"\mathrm{{Na{'_2' if side < 0 else ''}{s}}}", pos="center")
            c.segment((m + side * (w + 0.15), y + 0.41), (u - side * 1.12, y + 0.41), color="muted", width=0.7)
        c.text((m + side * (w + 2.35), 5.98), "two sodium" if side < 0 else "one sodium", pos="center", color=colour)
