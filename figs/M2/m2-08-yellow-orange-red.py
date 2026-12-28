"""M2, Chapter 8, fig:mse-mixed. Mixed crystals of a sulfide and a selenide: more selenium, a smaller gap, a redder colour. Straight line as a model."""

from _m2_08 import (
    ATOM,
    FULL,
    GAP,
    card,
    edge,
    figure,
    look,
    note,
    np,
    page,
    passes,
    say,
)

SHARES = (0, 25, 50, 75, 100)
GAPS = [GAP["CdS"] + (GAP["CdSe"] - GAP["CdS"]) * s / 100 for s in SHARES]
assert [round(edge(g)) for g in GAPS] == [512, 552, 599, 654, 721]


@figure("m2-08-yellow-orange-red", size=(FULL, 2.55), kind="drawing",
        alt="Five squares in a row, yellow, orange, red, dark red and black. Above each one a net of sixteen places with light and dark balls: none dark, a quarter, half, three "
            "quarters and all dark. Under them the gaps from 2.42 to 1.72 electronvolts and the edges from 512 to 721 nanometres.")
def mixed(c):
    page(c, FULL, 2.55)
    order = np.random.default_rng(4).permutation(16)
    for i, (s, g) in enumerate(zip(SHARES, GAPS, strict=True)):
        x = 3.0 + 2.2 * i
        dark = set(order[: 16 * s // 100].tolist())
        for k in range(16):
            c.circle((x - 0.6 + 0.4 * (k % 4), 4.85 + 0.4 * (k // 4)), 0.16, color=ATOM, width=0.7, fill="#7C2D12" if k in dark else "#FDE68A")
        card(c, x - 0.75, 2.35, x + 0.75, 3.85, color="ink", fill=look(passes(edge(g))), r=0.06)
        say(c, x, 1.75, rf"{s} \%")
        say(c, x, 1.2, f"{g:.2f}")
        say(c, x, 0.65, f"{edge(g):.0f}")
    say(c, 1.9, 1.75, "Se", pos="left")
    say(c, 1.9, 1.2, "gap, eV", pos="left")
    say(c, 1.9, 0.65, "edge, nm", pos="left")
    note(c, 13.2, 0.2)
