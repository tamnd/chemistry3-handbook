---
title: Glass from a table
---

**A lab on paper.** You need a pencil, a sheet with squares and a pocket calculator that can take a root.

## The question {#sec:lum-table-question}

Six numbers describe how fused silica slows down light, from the ultraviolet to the infrared. By how much does its index change from violet to red: by a tenth, by a hundredth, or by a thousandth? And will you be able to see the reason in the numbers? I expect ______.

::: lab lab:lum-glass-from-a-table (Glass from a table) {kind=data data=M3/glass-dispersion}

**Where the numbers come from.** In 1965 Ian Malitson measured prisms of fused silica from several makers at 20 °C and gave one formula for all of them [@malitson1965]. We did not open his paper. The six constants stand in an open collection of indices [@polyanskiy2024]. The wavelength $\lambda$ is in µm.

$$n^2 - 1 = \frac{B_1\lambda^2}{\lambda^2 - C_1^2} + \frac{B_2\lambda^2}{\lambda^2 - C_2^2} + \frac{B_3\lambda^2}{\lambda^2 - C_3^2}$$ {#eq:lum-six-numbers}

| | 1 | 2 | 3 |
| --- | ---: | ---: | ---: |
| $B$ | 0.6961663 | 0.4079426 | 0.8974794 |
| $C$ / µm | 0.0684043 | 0.1162414 | 9.896161 |

| Colour | $\lambda$ / µm | Term 1 | Term 2 | Term 3 | $n$ | $R$ / % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| violet | 0.4358 | 0.7138 | 0.4392 | −0.0017 | 1.4667 | 3.58 |
| blue | 0.4861 | ______ | ______ | ______ | ______ | ______ |
| green | 0.5461 | ______ | ______ | ______ | ______ | ______ |
| yellow | 0.5893 | ______ | ______ | ______ | ______ | ______ |
| red | 0.6563 | ______ | ______ | ______ | ______ | ______ |

**Your work.**

1. **Check the first line.** Compute the three terms for violet, add 1 to their sum, and take the root. Do you get 1.4667?
2. **Fill the table.** Keep four digits after the point. Two people can share the lines.
3. *Draw* $n$ against $\lambda$, with a scale from 1.455 to 1.468.
4. **How much?** By how many percent does the index of violet differ from that of red?
5. **One face.** Compute $R$ for each colour with @eq:lum-face. Does glass look coloured in the light that it throws back?
6. **A straight line.** Compute $1/\lambda^2$ for the five colours and draw $n$ against it. Take the line through violet and red, and read from it the index for yellow. How far is it from your number of step 2?
7. **What the constants say.** Each $C$ is a wavelength. In which part of the spectrum do the three lie? What happens to a term when $\lambda$ comes close to its $C$?
:::

## Compare {#sec:lum-table-compare}

*Step 2.*

| Colour | $\lambda$ / µm | Term 1 | Term 2 | Term 3 | $n$ | $R$ / % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| violet | 0.4358 | 0.7138 | 0.4392 | −0.0017 | 1.4667 | 3.58 |
| blue | 0.4861 | 0.7102 | 0.4327 | −0.0022 | 1.4631 | 3.54 |
| green | 0.5461 | 0.7073 | 0.4273 | −0.0027 | 1.4601 | 3.50 |
| yellow | 0.5893 | 0.7057 | 0.4245 | −0.0032 | 1.4584 | 3.48 |
| red | 0.6563 | 0.7038 | 0.4212 | −0.0040 | 1.4564 | 3.45 |

*Step 4.* The difference is 0.0103, which is 0.7 percent of the index. Of the three answers a hundredth is nearest. It is small, and a prism makes a band of colours from it.

*Step 5.* The face throws back 3.58 percent of violet and 3.45 percent of red. This is a difference of 4 percent *of* a small share, and no eye sees it. So the image in a pane has the colours of the room.

*Step 6.* The line gives 1.4583 for yellow, and the table has 1.4584. Far from its steps a clear solid follows $n = a + b/\lambda^2$, here with $a = 1.4482$ and $b = 0.00351$ µm². Two measured colours are then enough for the others.

*Step 7.* Two of the three wavelengths, 68 and 116 nm, lie in the far ultraviolet. This is where electrons are lifted over the gap. The third lies at 9.9 µm in the infrared, where silicon and oxygen swing against each other. When the light comes close to such a place, the term grows without limit, and the formula fails there. In real glass the light is taken. So the clear stretch of glass lies between two walls: electrons on one side, swinging atoms on the other. The fibre of @sec:lum-purity works in the valley between them.

## What these numbers cannot do {#sec:lum-table-limits}

The formula holds from 0.21 to 3.7 µm, because there it was measured. A later study found that it can be trusted up to 6.7 µm, as the note in the collection says [@polyanskiy2024]. At 9 µm it gives $n^2 = -2.2$, and no index has a negative square. So the formula itself shows that it has left its range.

The constants are also not the true places of the steps in the glass. The gap of silica is no single line, and three terms are a short way to write a broad edge. They describe, and they do not explain by themselves. And they belong to fused silica. Window glass holds sodium and calcium as well, and its index is 0.065 higher. Its difference between violet and red is 0.0125, a little larger too.
