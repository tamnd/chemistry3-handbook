---
title: The units check the equation
---

Anna and Ben still wait for an answer. Is $D$ of water $2.296 \times 10^{9}$ m²/s or $2.296 \times 10^{-9}$ m²/s? No other table is at hand. But the unit is there, and this section gets the answer out of it.

## Two sides of one sort {#sec:uni-two-sides}

A litre-bar is a joule times 100, and a torr is a pascal times 133. But no factor makes a joule from a metre. So the units fall into families. Metres, miles and nanometres belong to one family, and all energies belong to another. The family is called the **dimension** of a quantity: a length, a time, a mass, an amount, or something built from these. For $D$ it is a length squared divided by a time, in each unit that you may choose.

@fig:uni-unit-blocks shows some dimensions as stacks of blocks. Put the stack of a volume on the stack of a pressure. One metre above cancels the metre below, and you have the stack of an energy. This is the litre-bar again.

::: figure fig:uni-unit-blocks {fig=f1-01-unit-blocks width=1}
Six quantities as stacks. A block above the line is a factor on top, and a block below it is a factor below. To multiply two quantities, put their stacks together. The same block above and below cancels.
:::

::: law law:uni-same-dimension (Only like with like) {lean="none: a rule about quantities"}
The two sides of an equation have the same dimension. So have all the terms of a sum.
:::

Why must this hold? Assume that some equation said "three metres are three seconds". Now measure the length in centimetres. The left side becomes 300, and the right side stays 3. An equation that is true only for people with metre rulers is no law of nature. Nature does not know our rulers.

@mod:usi-dimensions uses this rule to test a formula that you half remember. Here we turn it round. Can the rule *find* a formula?

## A time from a unit {#sec:uni-time-from-a-unit}

How long does a molecule need for a way $x$? We have no theory of this. We have the way $x$, a length, and the diffusion coefficient $D$, a length squared per time. And we know what must come out: a time.

::: derivation der:uni-spread-time (The time for a way) {lean="none: a rule about units, used and not proved"}
1. Assume that the time depends on $x$ and on $D$, and on nothing else. Try a product of powers, with a pure number $C$ in front:
$$ t = C\,x^{a} D^{b}. $$
2. Put in the units. The number $C$ has none:
$$ \mathrm{s} = \mathrm{m}^{a} \times \left(\frac{\mathrm{m^2}}{\mathrm{s}}\right)^{b} = \mathrm{m}^{a + 2b}\ \mathrm{s}^{-b}. $$
3. Compare the powers of the second on both sides: $1 = -b$, so $b = -1$.
4. Compare the powers of the metre. There is none on the left: $0 = a + 2b$, so $a = 2$.
5. Only one product is left:
$$ t = C\,\frac{x^2}{D}. $$ {#eq:uni-spread-time}
:::

In @fig:uni-match-powers you can look for other powers that also give a second. There are none.

::: figure fig:uni-match-powers {fig=f1-01-match-powers width=1 interactive=match-the-powers}
Four products of the way $x$ and the coefficient $D$, with their units. Only one of them is a time.
:::

Now you also see the surface from the opening. Nobody paints anything. The square is the square of the *way*. Turn @eq:uni-spread-time round, and $x^2$ grows in step with $t$. In each second the square of the way gets larger by about the same amount, and $D$ says by how much.

## Anna, Ben and the light {#sec:uni-anna-ben-light}

Take $x = 1$ cm $= 0.01$ m, and take $C = 1$ for the moment. Ben's number gives
$$ t = \frac{(\qty{0.01}{}\,\mathrm{m})^2}{\qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}} = \qty{4.4}{} \times 10^{4}\,\mathrm{s}, $$
and this is 12 hours. Anna's number gives
$$ t = \frac{(\qty{0.01}{}\,\mathrm{m})^2}{\qty{2.296}{} \times 10^{9}\,\mathrm{m^2/s}} = \qty{4.4}{} \times 10^{-14}\,\mathrm{s}. $$

Can a molecule cross a centimetre in that time? Its speed would be 0.01 m divided by $4.4 \times 10^{-14}$ s, which is $2.3 \times 10^{11}$ m/s. Light has $3.0 \times 10^{8}$ m/s. The molecule would be about 770 times as fast as light. @fig:uni-two-answers has both results on one scale. Ben is right.

::: figure fig:uni-two-answers {fig=f1-01-two-answers width=1}
The time for one centimetre, on a scale where each mark is a factor of a thousand. Anna's number lies far to the left of the time that light needs.
:::

For this verdict nobody had to know the right value. The unit gave the formula, the formula gave a time, and the time could not be. This is what was meant in the opening: the unit is a part of the calculation.

## Twice the way {#sec:uni-twice-the-way}

Now look at your two predictions. One centimetre takes about half a day. And two centimetres? The way is squared in @eq:uni-spread-time, so twice the way needs four times the time, and that is two days. Many readers write "one day", because on a road twice the way takes twice the time.

| Way | Time $x^2/D$ |
| --- | ---: |
| 1 nm, three or four molecules | $4.4 \times 10^{-10}$ s |
| 1 µm, a small bacterium | 0.44 ms |
| 0.1 mm, a thick hair | 4.4 s |
| 1 mm | 7 min |
| 1 cm | 12 h |
| 10 cm, a glass | 50 days |
| 1 m | 14 years |

A cell can wait for its molecules to come by themselves. A tree cannot, and neither can a cook. @fig:uni-time-against-way shows how steep this is. That is why you stir.

::: figure fig:uni-time-against-way {fig=f1-01-time-against-way width=1}
The time $x^2/D$ for water at 25 °C against the way. Each mark is a factor of ten on both axes. When the way grows by one mark, the time grows by two.
:::

## What the units cannot see {#sec:uni-cannot-see}

We took $C = 1$. The units did not say so, for a pure number has no unit. In volume F2, @ex:bat-a-day-or-a-second uses $t = x^2/(2D)$. That fits a way along one line. For a molecule that may go in all three directions of space the 2 becomes a 6. All three pass the test of the units. So take our 12 hours as "hours, and not seconds or years", and not as a time to set a clock by.

There is a second limit, and it is in the first line of the derivation. We assumed that nothing else plays a part. If the glass is warm on one side, the water flows, and the molecule rides along. Then a speed comes in, and with a speed there is another way to make a time: $x$ divided by the speed. The units give you the formula only when you give them the right list.

::: remark rem:uni-one-unit-two-things (One unit, two things)
The same unit does not always mean the same quantity. The gas constant, the entropy of a mole and the heat capacity of a mole all have J/(mol K). To add a heat capacity to an entropy passes the test, and it is still nonsense. A wrong unit is always a mistake. A right unit is only a good sign.
:::

## What is the unit of this constant? {#sec:uni-unit-of-a-constant}

Chemistry is full of constants that stand in one equation each. You do not have to learn their units. The equation gives them to you: solve it for the constant, and put in the units of all the rest.

::: example ex:uni-absorption (What does the constant of a dye measure?)
*The absorbance of a solution is* $A = \varepsilon\,c\,l$ *(@sec:light-as-a-meter), where* $A$ *is a pure number,* $c$ *is in mol/L and the way* $l$ *of the light is in cm. What is the unit of* $\varepsilon$*? For a blue food dye it is* $1.30 \times 10^{5}$ *in red light [@vernier2025]. What does that mean for one molecule?*

Solve for $\varepsilon$, as in @fig:uni-cell-as-area (a):
$$ \varepsilon = \frac{A}{c\,l}, \qquad\text{with the unit}\qquad \frac{1}{\mathrm{(mol/L)\,cm}} = \frac{\mathrm{L}}{\mathrm{mol\,cm}}. $$

This looks like nothing at all. But a litre is 1000 cm³, and one of the three centimetres cancels:
$$ \qty{1.30}{} \times 10^{5}\,\frac{\mathrm{L}}{\mathrm{mol\,cm}} \times \frac{1000\,\mathrm{cm^3}}{1\,\mathrm{L}} = \qty{1.30}{} \times 10^{8}\,\frac{\mathrm{cm^2}}{\mathrm{mol}}. $$
It is an *area* for each mole. Divide by Avogadro's constant, and you have the area for one molecule: $2.2 \times 10^{-16}\,\mathrm{cm^2}$, or 0.022 nm². So $\varepsilon$ tells how large a molecule looks to the light, up to a pure number.

*Test:* A molecule of a dye has a size of about one nanometre, so its area is near 1 nm². The light sees a few hundredths of it. That is less than the whole, and not less by a factor of a million. It is possible.
:::

::: figure fig:uni-cell-as-area {fig=f1-01-cell-as-area width=1}
The same constant, read twice. (a) As L/(mol cm) it belongs to a cell in an instrument. (b) As an area for one molecule it is a small target for the light.
:::

Some constants change their unit from case to case. The rate constant $k$ is one, as @fig:uni-orders shows.

::: derivation der:uni-order (The unit of a rate constant) {lean="none: arithmetic with units"}
A rate is a concentration per time, mol/(L s). A reaction of the order $m$ has the rate $r = k\,c^{m}$ (@sec:how-an-order-is-found). Solve for $k$:
$$ k = \frac{r}{c^{m}}, \qquad\text{with the unit}\qquad \frac{\mathrm{mol/L}}{\mathrm{s}} \times \left(\frac{\mathrm{L}}{\mathrm{mol}}\right)^{m} = \left(\frac{\mathrm{L}}{\mathrm{mol}}\right)^{m - 1} \frac{1}{\mathrm{s}}. $$ {#eq:uni-order}
:::

So the unit tells you the order. Read "$3.38 \times 10^{-5}\,\mathrm{s^{-1}}$" in a table, and you know $m = 1$, though nobody said it. In @ex:uni-rate it was L/(mol s), so there $m = 2$. And two constants with different units cannot be compared. The question which of the two is larger has no answer.

::: figure fig:uni-orders {fig=f1-01-orders width=1}
Four orders, four units. The rate has the same unit in each row. What $c^m$ has too much or too little, the constant must repair.
:::

The last case is a sum. Here each term must fit, and this gives you more than one unit. @fig:uni-vdw-terms has the example.

::: derivation der:uni-vdw (The two constants of van der Waals) {lean="none: arithmetic with units"}
In the equation for real gases (@sec:real-gases)
$$ \left(p + \frac{a n^2}{V^2}\right)(V - nb) = nRT $$
two constants are unknown to us, $a$ and $b$.

1. In the second bracket $nb$ is taken from a volume. So $nb$ is a volume, and $b$ has the unit L/mol.
2. In the first bracket $a n^2/V^2$ is added to a pressure. So it is a pressure, and
$$ a = \text{pressure} \times \frac{V^2}{n^2}, \qquad\text{with the unit}\qquad \frac{\mathrm{L^2\,bar}}{\mathrm{mol^2}}. $$
:::

::: figure fig:uni-vdw-terms {fig=f1-01-vdw-terms width=1}
The equation for real gases as a set of boxes. In each bracket the two terms must be of one sort, and this gives the units of $a$ and $b$.
:::

The units say even more. What is $a$ divided by $b$? It is L bar/mol, and a litre-bar is an energy. So $a/b$ is an energy for each mole. For carbon dioxide, with $a = 3.66$ L² bar/mol² and $b = 0.0428$ L/mol,
$$ \frac{a}{b} = \qty{85.5}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol}} \times \frac{100\,\mathrm{J}}{1\,\mathrm{L\,bar}} = \qty{8.55}{}\,\frac{\mathrm{kJ}}{\mathrm{mol}}. $$
The constant $a$ was put into the law because molecules pull at each other. An energy per mole is what you would expect from a pull. The unit has reminded us of what the constant is for.

::: check chk:the-units-check-the-equation
1. The same way of 1 cm, but in warm water of 60 °C, where $D = 4.772 \times 10^{-9}$ m²/s. How long does it take, more or less?
2. A friend remembers $t = D/x^2$. What do the units say?
3. The heat for warming a thing is $q = C\,\Delta T$, with $q$ in J and $\Delta T$, the rise of the temperature, in K. What is the unit of $C$?
4. A rate constant is given as $0.013\,\mathrm{L^2/(mol^2\,s)}$. What is the order?
5. In $c = c_0\,\mathrm{e}^{-kt}$ the exponent is a pure number. What is the unit of $k$ when $t$ is in hours?
:::
