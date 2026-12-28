"""The colour of a soap film in white light, for the figures of P8, Chapter 12.

The light goes straight at a film of water with the thickness h. The part that comes back is 4 R sin²(2 pi n h / wavelength), with
R = 0.0204 and n = 1.333. Daylight is a glowing body of 6500 K. The model of the eye is the fit of Wyman, Sloan and Shirley (2013) to
the colour curves of 1931. White is the colour of the lamp itself, and full light on the page is the greatest share that a film
can send back in any colour of the eye, so a black film is black and the first bright film is white.
"""

import math

INDEX, SHARE = 1.333, 0.0204
WAVES = [380 + 2 * k for k in range(176)]


def _bell(x, m, a, b):
    return math.exp(-0.5 * ((x - m) * (a if x < m else b)) ** 2)


def _eye(w):
    return (0.362 * _bell(w, 442.0, 0.0624, 0.0374) + 1.056 * _bell(w, 599.8, 0.0264, 0.0323) - 0.065 * _bell(w, 501.1, 0.0490, 0.0382),
            0.821 * _bell(w, 568.8, 0.0213, 0.0247) + 0.286 * _bell(w, 530.9, 0.0613, 0.0322),
            1.217 * _bell(w, 437.0, 0.0845, 0.0278) + 0.681 * _bell(w, 459.0, 0.0385, 0.0725))


LAMP = [(w * 1e-9) ** -5 / (math.exp(1.4388e-2 / (w * 1e-9 * 6500)) - 1) for w in WAVES]
EYE = [_eye(w) for w in WAVES]
_M = ((3.2406, -1.5372, -0.4986), (-0.9689, 1.8758, 0.0415), (0.0557, -0.2040, 1.0570))


def _rgb(light):
    xyz = [sum(s * e[k] for s, e in zip(light, EYE, strict=True)) for k in range(3)]
    return [sum(a * b for a, b in zip(row, xyz, strict=True)) for row in _M]


WHITE = _rgb(LAMP)


def back(h, wave):
    """The share of one pure colour that comes back from a film of h nm."""
    return 4 * SHARE * math.sin(2 * math.pi * INDEX * h / wave) ** 2


def colour(h):
    """The colour of a film of h nm as #rrggbb."""
    v = _rgb([s * back(h, w) for s, w in zip(LAMP, WAVES, strict=True)])
    c = [max(0.0, min(1.0, a / b / 0.0797)) ** (1 / 2.2) for a, b in zip(v, WHITE, strict=True)]
    return "#" + "".join(f"{round(255 * q):02x}" for q in c)


assert round(100 * back(550 / 4 / INDEX, 550)) == 8 and round(100 * back(4, 550), 2) == 0.03
assert [round(w / 4 / INDEX) for w in (450, 550, 650)] == [84, 103, 122]


def dark(h):
    """Whether white words can be read on the colour of this film."""
    s = colour(h)
    return sum(int(s[i:i + 2], 16) * k for i, k in ((1, 0.3), (3, 0.6), (5, 0.1))) < 120
