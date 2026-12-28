---
title: The melting row
---

**A lab on paper.** You need a pencil, a sheet with squares and a pocket calculator with a key for the sine.

## The question {#sec:rtb-melting-question}

How much of the hill of melting points can a half-filled band explain, all of it, about half, or nothing? I expect ______.

::: lab lab:rtb-melting-row (The melting row) {kind=data data=M2/melting-row}

**Where the numbers come from.** Robie and Hemingway of the Geological Survey of the United States collected the properties of minerals and elements, and their tables give the melting point of each metal on its page [@robie1995]. There is no page for scandium. We left its place empty and did not take a number from somewhere else.

| Metal | Outer electrons | Melting point / K |
| --- | ---: | ---: |
| K | 1 | 336.4 |
| Ca | 2 | 1115 |
| Sc | 3 |  |
| Ti | 4 | 1939 |
| V | 5 | 2175 |
| Cr | 6 | 2130 |
| Mn | 7 | 1517 |
| Fe | 8 | 1809 |
| Co | 9 | 1768 |
| Ni | 10 | 1728 |
| Cu | 11 | 1357.8 |
| Zn | 12 | 692.7 |

**Your work.**

1. **Draw.** Put the melting points against the number of outer electrons. Do not look at @fig:rtb-melting first.
2. **The top.** Where is the hill highest? Six orbitals on each atom, one s and five d, have 12 seats. With how many electrons is such a band half filled?
3. **The two sides.** If only the filling counted, then a metal with $n$ electrons and a metal with $12 - n$ electrons should melt at the same temperature. Compare K with Cu, Ca with Ni, Ti with Fe, V with Mn.
4. **A curve for the model.** In @der:rtb-gain the gain goes as a sine. Take $T = 2130\ \text{K} \cdot \sin(15° \cdot n)$. This is the same sine, stretched to 12 electrons and set to the melting point of chromium. Compute it for all twelve places, and draw it into your picture.
5. **The rest.** Subtract the curve from the measured values. Where is the curve too high, and where is it too low?
6. **Decide.** Write one sentence for each: what the half-filled band explains, and what it does not explain.
:::

## Compare {#sec:rtb-melting-compare}

*Step 2.* It is highest at vanadium, with 5 electrons, and chromium with 6 is only 45 K lower. Half filling is at 6. This fits.

*Step 3.* It does not fit well.

| Pair | Left / K | Right / K |
| --- | ---: | ---: |
| K, Cu | 336.4 | 1357.8 |
| Ca, Ni | 1115 | 1728 |
| Ti, Fe | 1939 | 1809 |
| V, Mn | 2175 | 1517 |

Two pairs near the middle are close or not too far off. At the ends, the right side of the hill lies much higher.

*Steps 4 and 5.*

| Metal | Curve / K | Measured minus curve / K |
| --- | ---: | ---: |
| K | 551 | −215 |
| Ca | 1065 | +50 |
| Ti | 1845 | +94 |
| V | 2057 | +118 |
| Cr | 2130 | 0 |
| Mn | 2057 | −540 |
| Fe | 1845 | −36 |
| Co | 1506 | +262 |
| Ni | 1065 | +663 |
| Cu | 551 | +807 |
| Zn | 0 | +693 |

*Step 6.* Here is our answer, and yours can be another one. The picture explains that there *is* a hill, that its top is in the middle, and that potassium is so low. The left side follows the curve within about 200 K. It does not explain the dent at manganese, and it fails on the right. A full band should gain nothing, so zinc should not hold together at all. But zinc is a solid metal that you can hold in your hand.

Why does it fail there? The model says that all twelve seats belong to one band with one kind of link. In the real metals the d orbitals shrink from left to right and get lower than the others, so the last electrons of copper and zinc are in wider bands of s and p orbitals. These bands run into each other. Chapter 8 shows with magnesium what this does.

## What these numbers cannot do {#sec:rtb-melting-limits}

A melting point compares a solid with its *liquid*. The liquid metal is held together by the same electrons, so a high melting point is only a witness for a strong solid and no measurement of its strength. The heat that takes a solid apart into single atoms would be a better one.

And we chose the scale of the curve ourselves, at chromium. Only its shape comes from the band.
