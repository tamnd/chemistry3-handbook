"""Shared by the figures of I1, Chapter 4: the numbers of hydrogen and its neighbours, the cards and the hazard signs.

Each number stands here once, with its source. The electron affinities and ionization energies are for 0 K, as in Section 4.1. The
ladders are for 25 °C.
"""

import math

import numpy as np
from _i1_02 import DOWN, GOLD, HEAT, ION, MARK, PULL, STRUT, UP, WRONG, level, page, step

from chb.figlib import FULL, tint
from chb.figlib import elements as el
from chb.figlib import particles as pt

__all__ = ["CATION", "COLOUR", "DOWN", "FULL", "GOLD", "HEAT", "HYDRO", "HYDRIDE", "ION", "MARK", "NARROW", "PULL", "RED", "STRUT", "UP", "WRONG",
           "bond", "card", "cloud", "cross", "el", "hooks", "ions", "level", "math", "np", "page", "pictogram", "pt", "row", "step", "tick", "tint",
           "words"]

NARROW = 0.9 * FULL
# First ionization energy and electron affinity at 0 K, kJ/mol (kramida2024, linstrom2026), and electronegativity (pubchem2026)
FIRST = {"H": 1312.0, "Li": 520.2, "Be": 899.5, "B": 800.6, "C": 1086.5, "N": 1402.3, "O": 1313.9, "F": 1681.0}
GAIN = {"H": 72.8, "Li": 59.6, "C": 121.8, "F": 328.2}
CHI = {"H": 2.20, "Li": 0.98, "Be": 1.57, "B": 2.04, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "Si": 1.90, "P": 2.19, "S": 2.58, "Cl": 3.16}
HYDRO, HYDRIDE = "#F2E3A6", "#F5C518"                       # the box of hydrogen, and the cloud of the hydride ion
COLOUR = {"Li": "#8A4FBF", "F": "#4C8A1F", "C": "#43474D"}  # the three clients of the trial
CATION = "#C9B6F5"


def words(c, x, y, lines, pos="right", size="footnotesize", lead=0.42, color="ink", gap=0):
    """Several lines of words, the first one at (x, y)."""
    for i, line in enumerate(lines):
        c.text((x, y - i * lead), STRUT + line, pos=pos, size=size, color=color, gap=gap)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.13):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width)


def cross(c, x, y, s=0.16, color=WRONG):
    for k in (-1, 1):
        c.segment((x - s, y - k * s), (x + s, y + k * s), color=color, width=2.2)


def tick(c, x, y, s=0.17, color=MARK):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + 1.1 * s, y + s)], color=color, width=2.2)


def hooks(c, w, h, mid):
    """The two halves of a figure with a wrong idea: a cross on the left and a hook on the right, over the two fields."""
    card(c, 0.1, 0.1, mid - 0.12, h - 0.1, fill=tint(WRONG, 0.94), color=WRONG, width=0.9)
    card(c, mid + 0.12, 0.1, w - 0.1, h - 0.1, fill=tint(MARK, 0.94), color=MARK, width=0.9)
    cross(c, 0.45, h - 0.45)
    c.text((0.75, h - 0.45), STRUT + "wrong", pos="right", gap=0, color=WRONG, size="footnotesize")
    tick(c, mid + 0.48, h - 0.45)
    c.text((mid + 0.82, h - 0.45), STRUT + "right", pos="right", gap=0, color=MARK, size="footnotesize")


def ions(c, x, y, s, r, q, size="footnotesize"):
    """An ion as a ball with its sign. The hydride ion has a soft yellow cloud, because nobody can see its edge."""
    if s == "H" and q < 0:
        c.circle((x, y), r, n=72, fill=tint(HYDRIDE, 0.62), color="ink", width=0.7)
        c.label((x, y), el.formula("H", q), pos="center", size=size, tick=True)
    else:
        el.atom(c, (x, y), s, r=r, charge=q, size=size)


def bond(c, p, q, width=1.6, color="ink"):
    c.segment(p, q, width=width, color=color)


def cloud(c, x, y, rx, ry, color, pale=0.72):
    t = np.linspace(0, 2 * math.pi, 73)
    c.polygon([(x + rx * math.cos(a), y + ry * math.sin(a)) for a in t], fill=tint(color, pale), color=None)


def row(c, n, x0, dx, y, draw):
    for i in range(n):
        draw(x0 + i * dx, y)


# ------------------------------------------------------------------------------------------------- the hazard signs
# The points come from figs/F2/_f2_ghs.py, which names their source and how they were compared with the regulation.
RED = "#FF0000"
FRAME = 0.841
SYMBOL = {
    "GHS02": (
        "k1 593 -15 555 -24 514 -27 478 -28 393 -34 337 -48 286 -68 235 -80 246 -89 265 -110 341 -122 371 -140 392 -154 400 -166 403 "
        "-174 403 -170 377 -169 356 -185 280 -188 241 -182 194 -165 151 -183 161 -202 177 -249 240 -265 257 -277 265 -272 152 -265 93 "
        "-249 34 -225 -19 -258 -13 -290 2 -319 24 -368 71 -344 -46 -321 -126 -293 -189 -279 -213 -262 -234 -226 -264 -201 -277 -173 "
        "-287 -107 -301 -6 -311 -40 -302 -70 -289 -99 -272 -124 -253 -149 -226 -168 -199 -185 -162 -192 -143 -192 -137 -191 -133 -171 "
        "-152 -142 -167 -107 -175 -73 -177 -114 -109 -128 -79 -129 -57 -122 -10 -112 -23 -95 -55 -86 -65 -63 -81 -28 -96 -33 -57 -30 "
        "-26 1 90 4 123 2 159 11 146 47 108 63 83 76 50 83 16 88 -29 91 -96 121 -67 160 -44 169 -32 182 -6 185 -59 178 -93 157 -135 "
        "122 -178 146 -183 173 -179 198 -170 230 -152 212 -177 191 -221 176 -240 149 -266 91 -312 154 -308 210 -293 257 -267 279 -250 "
        "299 -229 331 -182 354 -124 367 -58 372 19 371 28 359 -3 337 -24 309 -37 271 -44 290 -20 307 9 321 41 330 78 334 120 333 150 "
        "327 183 316 211 312 220 276 170 257 148 234 129 210 119 223 149 230 180 231 269 227 301 218 335 206 363 189 389 176 298 164 "
        "257 155 241 141 227 124 218 108 214 115 273 114 295 109 320 93 363 46 458 22 514 9 556",
        "k-283 -372 -283 -436 318 -436 319 -372",
    ),
    "GHS05": (
        "k-653 -18 -653 -120 -101 -120 -100 -92 -101 -18 -301 -18 -316 -31 -331 -39 -350 -44 -372 -46 -394 -44 -410 -39 -422 -30 -432 "
        "-18",
        "k57 399 40 395 24 386 12 373 5 358 4 341 9 327 19 313 34 302 56 295 341 248 356 240 357 236 348 216 348 194 353 178 365 170 "
        "347 109 347 100 349 87 354 76 360 71 369 69 378 71 386 78 394 100 393 117 378 171 390 183 394 200 393 217 383 239 381 252 398 "
        "370 377 351 362 348 97 396",
        "k-82 390 -348 344 -357 344 -366 347 -391 369 -371 244 -374 229 -387 193 -385 174 -374 160 -379 131 -393 86 -393 67 -390 53 "
        "-383 44 -372 40 -360 43 -351 53 -346 71 -363 156 -349 161 -341 177 -341 197 -351 228 -349 235 -332 243 -66 289 -43 297 -27 "
        "311 -18 325 -15 341 -17 356 -27 371 -41 383 -58 389",
        "k291 62 273 56 240 53 229 50 224 45 222 38 227 19 186 19 171 14 162 8 157 0 156 -18 137 -19 127 -22 119 -29 112 -39 110 -54 "
        "117 -69 131 -79 151 -82 154 -97 164 -110 177 -115 193 -118 193 -131 204 -145 218 -152 234 -155 349 -159 383 -157 433 -151 489 "
        "-130 528 -126 528 -105 520 -105 486 -109 436 -128 402 -134 349 -137 229 -133 218 -129 214 -125 226 -118 321 -117 301 -96 193 "
        "-96 182 -94 172 -86 179 -82 241 -81 282 -81 282 -60 144 -60 134 -54 132 -46 137 -41 144 -40 282 -40 282 -18 183 -18 176 -11 "
        "177 -7 183 -4 322 -2 327 -28 342 -47 366 -60 402 -69 405 -48 383 -43 362 -35 351 -25 345 -13 345 -2 410 12 375 19 375 23 398 "
        "33 456 1 495 -4 529 -5 528 16 462 21 418 47 394 57 373 44 344 41 315 46",
        "k-253 143 -269 126 -276 114 -280 103 -279 73 -302 57 -306 46 -308 27 -313 19 -315 49 -297 67 -292 78 -297 115 -318 119 -318 "
        "107 -313 81 -328 68 -336 51 -334 26 -339 16 -349 5 -337 -12 -322 2 -321 -8 -310 -6 -300 2 -289 18 -284 45 -267 55 -259 67 "
        "-259 102 -252 114 -239 127",
        "k-495 137 -511 124 -490 97 -489 63 -481 51 -462 39 -461 22 -458 11 -437 -8 -429 -14 -426 -11 -413 -27 -398 -13 -405 -4 -414 "
        "11 -413 33 -415 45 -421 53 -436 65 -432 88 -431 103 -452 101 -458 63 -463 65 -469 71 -467 91 -470 106",
        "k513 244 494 223 488 213 486 200 488 181 486 175 473 167 466 160 461 149 456 126 449 116 441 111 446 91 454 93 465 102 476 "
        "116 480 127 483 147 499 157 507 169 510 181 507 205 529 231",
        "k225 224 209 211 222 196 228 183 229 151 237 138 253 128 255 109 258 101 266 87 279 76 288 73 291 93 284 100 276 113 276 126 "
        "271 140 265 147 250 155 248 162 250 181 248 192 240 208",
        "k437 228 436 217 442 197 442 190 425 174 421 163 421 138 418 129 404 113 417 97 421 99 432 110 437 119 442 135 443 163 458 "
        "175 464 191 463 203 457 224",
        "k289 212 270 210 264 175 269 162 287 148 288 140 286 125 289 114 295 103 307 89 310 87 324 102 312 114 308 123 310 143 306 "
        "158 285 177 291 201",
        "w60 377 84 377 370 327 365 292 340 294 48 320 37 325 30 332 27 341 27 352 31 361 38 368",
        "w-79 368 -53 365 -44 359 -38 349 -37 337 -40 327 -49 318 -60 313 -321 288 -355 285 -360 320",
        "w286 37 309 26 331 20 291 19 263 21 251 26 245 32",
        "w-440 40 -434 36 -435 20 -440 23",
    ),
}


def _lines(code):
    for line in SYMBOL[code]:
        n = [int(v) / 1000 for v in line[1:].split()]
        yield line[0] == "k", list(zip(n[::2], n[1::2], strict=True))


LINES = {code: list(_lines(code)) for code in SYMBOL}


def pictogram(c, x, y, r, code):
    """The pictogram `code`, for example "GHS02", with its middle at (x, y) and its half diagonal r."""
    for k, colour in ((1.0, RED), (FRAME, "white")):
        c.path([(x + k * r, y), (x, y + k * r), (x - k * r, y), (x, y - k * r)], closed=True, fill=colour, color=None)
    for black, pts in LINES[code]:
        c.path([(x + r * u, y + r * v) for u, v in pts], closed=True, fill="black" if black else "white", color=None)
