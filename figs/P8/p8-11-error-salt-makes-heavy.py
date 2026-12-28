"""P8, Chapter 11, fig:dlv-error-heavy. The salt thins the clouds, the grains meet, and the lump falls"""

from _p8_11 import arrow, clouded, grains, page, words

from chb.figlib import figure


@figure("p8-11-error-salt-makes-heavy", size=(5.3, 2.35), kind="drawing",
     alt="Three pictures. At the left three grains with wide clouds stand apart. In the middle the same grains have thin clouds and touch. At the right many grains in one lump sink, with a long arrow down. The grains have the same size in all three.")
def error_salt_makes_heavy(c):
    page(c, 5.3, 2.35)
    R0 = 0.42
    for u, v in ((1.0, 4.5), (2.9, 4.3), (1.9, 2.75)):
        clouded(c, u, v, R0, 0.45, n=6)
    for u, v in ((6.2, 3.95), (7.08, 3.95), (6.64, 3.18)):
        clouded(c, u, v, R0, 0.08, n=6)
    for j, (u, v) in enumerate(((10.6, 4.9), (11.45, 5.0), (11.0, 4.22), (11.88, 4.28), (12.35, 5.05), (10.15, 4.18), (11.43, 3.55))):
        clouded(c, u, v, R0, 0.08, n=6)
    arrow(c, (11.43, 2.95), (11.43, 1.75), "ink", 2.4)
    for x in (4.2, 8.6):
        arrow(c, (x, 3.8), (x + 0.8, 3.8), "mutedtext")
    words(c, 1.95, 1.1, ["little salt:", "wide clouds"], line=0.42)
    words(c, 6.64, 1.1, ["much salt:", "thin clouds, they meet"], line=0.42)
    words(c, 11.43, 1.1, ["the lump falls,", "the grains are the same"], line=0.42)
