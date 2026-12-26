"""P5, Chapter 6, fig:nmd-forecast. Nine lines: three gave the springs and six were foretold."""

from _p5 import page, says, tint
from _p5_06 import FOUND, water

from chb.figlib import figure

NAMES = {"H2O": ("bend", "in step", "against each other"), "D2O": ("bend", "in step", "against each other"), "HDO": ("bend", "O-D bond", "O-H bond")}
FORMULA = {"H2O": "H$_2$O", "D2O": "D$_2$O", "HDO": "HDO"}
ROWS = [(kind, NAMES[kind][n], water(kind)[n][0], FOUND[kind][n]) for kind in ("H2O", "D2O", "HDO") for n in (0, 1, 2)]
assert [round(r[2]) for r in ROWS[3:]] == [1162, 2647, 2752, 1395, 2697, 3709]


@figure("p5-06-forecast-of-heavy-water", size=(5.3, 2.95), kind="drawing",
        alt="A table with nine lines. For light water the model gives 1595, 3657 and 3756, as measured, because these three made the springs. Heavy water: bend 1162 foretold and 1178 found, in step 2647 and 2671, against each other 2752 and 2788. "
            "Half heavy water: bend 1395 and 1402, the O-D bond 2697 and 2727, the O-H bond 3709 and 3707.")
def table(c):
    page(c, 5.3, 2.95)
    xs = (0.9, 2.9, 7.9, 10.1, 12.6)
    for x, words in zip(xs, ("gas", "dance", "model", "measured", "off by"), strict=True):
        c.text((x, 7.1), r"\strut " + words, pos="right" if x < 5 else "left", size="small", color="mutedtext", gap=0)
    c.segment((0.6, 6.78), (12.9, 6.78), width=0.8)
    high = 0.62
    for k, (kind, name, told, found) in enumerate(ROWS):
        y = 6.42 - high * k - 0.12 * (k // 3)
        if k < 3:
            c.polygon([(0.6, y - high / 2), (12.9, y - high / 2), (12.9, y + high / 2), (0.6, y + high / 2)], fill=tint("accent", 0.9), color=None)
        off = 100 * (told / found - 1)
        words = "made from it" if k < 3 else (f"$-${-off:.1f} \\%" if off < -0.05 else f"+{off:.1f} \\%" if off > 0.05 else "0.0 \\%")
        row = (FORMULA[kind] if k % 3 == 0 else "", name, f"{told:.0f}", f"{found:.0f}", words)
        for x, w in zip(xs, row, strict=True):
            if w:
                c.text((x, y), r"\strut " + w, pos="right" if x < 5 else "left", gap=0, color="mutedtext" if x > 12 and k < 3 else "ink")
        if k in (2, 5):
            c.segment((0.6, y - high / 2 - 0.06), (12.9, y - high / 2 - 0.06), color="light", width=0.8)
    says(c, 12.9, 0.35, "calculated and measured, all in cm$^{-1}$")
