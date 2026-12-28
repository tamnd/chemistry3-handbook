from _p8_04 import FULL, acid, figure, page, pool, words

COLOURS = "real"
S = 1.45


@figure("p8-04-kink-in-the-chain", size=(0.95 * FULL, 2.25), kind="particles",
        alt="Left, eight straight chains stand close together on water, side by side. Right, on the same width, four chains with a bend in "
            "the middle. The bends point in different ways, and gaps are left between the chains.")
def kink(c):
    page(c, 0.95 * FULL, 2.25)
    y = 1.35
    for x, name in ((0.5, "straight chains: 8 molecules"), (7.0, "with a bend: 4 on the same width")):
        pool(c, x, 0.8, x + 5.3, y)
        words(c, x + 2.65, 0.4, name)
    for k in range(8):
        acid(c, (0.85 + 0.66 * k, y - 0.05), 90, 18, S, width=1.8, r=0.2)
    for k, (d, a) in enumerate(((1, 100), (-1, 82), (1, 98), (-1, 80))):
        acid(c, (7.65 + 1.32 * k, y - 0.05), a, 18, S, kink=-38 * d, width=1.8, r=0.2)
