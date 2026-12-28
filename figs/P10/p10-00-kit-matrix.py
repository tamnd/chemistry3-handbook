"""P10, The kit, fig:p10-kit-matrix. Which lab on paper uses how many of which thing, read from the lab blocks."""

from _p10_00 import BACK, FULL, GREY, MOTHER, PALE, figure, materials, tint, words

LABS = materials()
NAMES = {"lab:clk-a-hundred-atoms": ("hundred", "atoms"), "lab:clk-two-steps": ("two", "steps"), "lab:dse-my-own-year": ("own", "year"), "lab:old-rings": ("tree", "rings"),
         "lab:inv-fish-and-beans": ("fish", "to count"), "lab:fol-bells-in-a-chain": ("three", "boxes"), "lab:mkn-find-the-missing-partner": ("lost", "partner"),
         "lab:edg-hop-along-the-wall": ("a cold", "wall"), "lab:pet-plan-a-morning": ("a busy", "day"), "lab:fal-date-the-mud": ("old", "mud")}
ROWS = (("sheets of paper", "paper"), ("dice, 12 mm or more", "dice"), ("scissors, blunt ends", "scissors"), ("roll of sticky tape", "sticky-tape"))
assert [label for _, label, _ in LABS] == list(NAMES), [label for _, label, _ in LABS]
assert {k for _, _, things in LABS for k in things} == {key for _, key in ROWS}
assert max(things.get("dice", 0) for _, _, things in LABS) == 5
SAY = "; ".join(f"{name}: " + ", ".join(f"{things[key]} in Chapter {ch}" for ch, _, things in LABS if key in things) for name, key in ROWS)
DX, DY = 1.02, 0.46


@figure("p10-00-kit-matrix", size=(FULL, 1.5), aspect="auto", kind="map",
        alt="A table with four rows of things against the ten labs on paper of the volume. " + SAY + ".")
def views(c):
    end = len(LABS) * DX
    for k, (ch, label, things) in enumerate(LABS):
        x = (k + 0.5) * DX
        words(c, x, 1.0, f"Ch. {ch}", size="small", color="accent")
        for j, t in enumerate(NAMES[label]):
            words(c, x, 0.56 - 0.37 * j, t, size="footnotesize", color=GREY)
        for i, (_, key) in enumerate(ROWS):
            y = -(i + 0.75) * DY
            if key in things:
                c.circle((x, y), 0.2, fill=MOTHER, color=None)
                c.text((x, y), rf"\textbf{{{things[key]}}}", size="footnotesize", color="white", gap=0)
            else:
                c.point((x, y), color=PALE, r=0.8)
    for i, (name, _) in enumerate(ROWS):
        y = -(i + 0.75) * DY
        if i % 2 == 0:
            c.polygon([(-3.45, y - DY / 2), (end, y - DY / 2), (end, y + DY / 2), (-3.45, y + DY / 2)], fill=tint("accent", 0.93), color=None, layer=BACK)
        words(c, -0.1, y, name, pos="left", size="small")
    c.view(-3.5, end + 0.05, -2.2, 1.25)
