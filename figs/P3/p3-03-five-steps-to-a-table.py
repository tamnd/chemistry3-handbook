"""P3, Chapter 3, fig:tab-steps. The five steps for benzoic acid, and what each one changes in kJ for one mole."""

from _p3_03 import HEAT, RT, STOCK, grey, page, rect, tint, words

from chb.figlib import FULL, figure

HEAT_1 = 3228.0                                      # kJ/mol, from jessup1942
ROOM = 0.0249 / 5.1022 * HEAT_1                      # the two lines of the electric run: 0.0312 - 0.0063 K of 5.1022 K
FUSE = 10.8 / 9313.6 * HEAT_1
STEPS = (("1", "the room", "two lines", f"about {ROOM:.0f}"), ("2", "the vessel", "times $C$", "from K to J"),
         ("3", "the fuse", "wire, nitric acid", f"{FUSE:.1f}"), ("4", "standard state", "each gas at 1 bar", "2.4"),
         ("5", "the open vessel", r"$RT\,\Delta n_\mathrm{gas}$", f"{RT / 2:.1f}"))


@figure("p3-03-five-steps-to-a-table", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A stair that goes down with five steps, from the rise of a thermometer to the value in a table: the room, about 16 kJ/mol; the vessel, from kelvin "
            "to joule; the fuse, 3.7; the standard state, 2.4; the open vessel, 1.2.")
def steps(c):
    page(c, FULL, 3.3)
    assert round(ROOM) == 16 and round(FUSE, 1) == 3.7 and round(RT / 2, 1) == 1.2
    w, h, top = 2.45, 1.02, 7.0
    words(c, 0.8, 7.55, "a rise in K", STOCK, pos="right")
    for k, (n, name, how, size) in enumerate(STEPS):
        x, y = 0.2 + w * k, top - h * k
        rect(c, x, 0.9, x + w, y, tint(HEAT if n != "2" else STOCK, 0.92 - 0.05 * k), "ink", 0.9)
        c.circle((x + 0.4, y), 0.26, n=30, fill=HEAT if n != "2" else STOCK, color=None)
        c.text((x + 0.4, y), r"\strut " + n, color="white", gap=0)
        words(c, x + w / 2, y - 0.5, name)
        c.text((x + w / 2, y - 0.98), how if how.startswith("$") else r"\strut " + how, color="mutedtext", gap=0, size="footnotesize")
        c.text((x + w / 2, 1.3), r"\strut " + size, color=HEAT if n != "2" else "mutedtext", gap=0)
    words(c, 13.2, 3.45, "a line in the table", STOCK, pos="left")
    grey(c, 6.73, 0.4, "lower row: what the step changes for benzoic acid, in kJ for one mole of 3227")
