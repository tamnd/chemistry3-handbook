---
title: A tower without trays
---

Take the trays out and pour in rings by the bucket. Water runs over them as a thin skin, and the gas winds its way up between. Now there is no place where the two rest and agree. At every height the gas is still giving, and it is never done. How do you count now?

## A tower full of rings {#sec:abx-packings}

The rings do one thing: they give the water a *surface*. The oldest kind is a piece of tube, as long as it is wide. Friedrich Raschig took out a patent for it in 1914, and it still has his name [@wikipediaraschigring2026]. Later rings got windows in their walls, so that water and gas reach the inside too. Saddles and folded sheets do the same (@fig:abx-packings).

::: figure fig:abx-packings {fig=t2-10-packings width=1}
Four things to fill a tower with: a plain ring, a ring with windows, a saddle, and folded sheets in a pile. Drawn by us, not to scale.
:::

How much surface is that? One type of the later rings is sold in sizes that give 60 to 440 m² in each cubic metre of tower [@wikipediaraschigring2026]. In our examples a cubic metre has 100 m² of wet surface. That is a floor of 10 m by 10 m, packed into a box that you can put your arms around. We write $a_\mathrm{p}$ for it, with the unit m²/m³. And most of the box is still empty, so that the gas can pass.

## Split the question {#sec:abx-split}

"How high must the tower be?" has two questions in it. Mix them, and you get lost. Split them, and each is easy (@fig:abx-two-questions-one-tower).

::: figure fig:abx-two-questions-one-tower {fig=t2-10-two-questions-one-tower width=1}
Two questions for one tower. The left one asks about the line and the curve, and its answer has no unit. The right one asks about films, surface and speed, and its answer is in metres.
:::

- *How many chances does the gas need?* This depends on how far it has to fall, and on what the water allows. Speeds do not come in.
- *How high is one chance?* This depends on the films, on the surface and on how fast the gas flies past. Purity does not come in.

The height is the product. You meet the same split with heat in Chapter 7, where a heat exchanger has transfer units too.

## The balance of a slice {#sec:abx-slice}

Cut a thin slice out of the tower, with the thickness $\mathrm{d}z$ (@fig:abx-slice-of-a-tower). Let $u$ be the speed that the gas would have in the empty tower, and $c_\mathrm{t}$ the concentration of the whole gas.

::: figure fig:abx-slice-of-a-tower {fig=t2-10-slice-of-a-tower width=1}
A slice of the tower. The gas brings a little more from below than it takes along above. The difference has gone through the two films into the water.
:::

Through each square metre of the tower go $c_\mathrm{t}u$ moles of gas in each second. Between the two faces of the slice their share falls by $\mathrm{d}y$. What is missing went into the water, through the wet surface $a_\mathrm{p}\,\mathrm{d}z$ in the slice:
$$ c_\mathrm{t}\,u\,\mathrm{d}y = k_\mathrm{o}\,c_\mathrm{t}\,(y - y^*)\;a_\mathrm{p}\,\mathrm{d}z . $$ {#eq:abx-slice}
On the right stands a flux times a surface. The flux is a coefficient $k_\mathrm{o}$ in m/s, times the distance from the line to the curve. The index o stands for *overall*, since $k_\mathrm{o}$ has both films in it. Section 10.4 takes it apart.

Put all that belongs to $y$ on one side and all that belongs to the tower on the other:
$$ \mathrm{d}z = \frac{u}{k_\mathrm{o}a_\mathrm{p}}\;\cdot\;\frac{\mathrm{d}y}{y - y^*} . $$
The first factor is a length. The second is a pure number. There are your two questions, side by side.

::: definition def:abx-transfer-unit (Transfer units of a wash) {lean="none: a definition"}
The *number of transfer units* of a gas in a wash is
$$ N_\mathrm{tu} = \int_{y_\mathrm{out}}^{y_\mathrm{in}} \frac{\mathrm{d}y}{y - y^*} , $$ {#eq:abx-number}
and the *height of one transfer unit* is
$$ H_\mathrm{tu} = \frac{u}{k_\mathrm{o}\,a_\mathrm{p}} . $$ {#eq:abx-unit-height}
:::

In words: in one [[transfer-unit|transfer unit]] the share in the gas falls by as much as the mean distance to the curve. So one unit is one good chance.

Think of $H_\mathrm{tu}$ with the clock. A lump of gas flies past with the speed $u$. In a cubic metre the wet surface empties the gas at the rate $k_\mathrm{o}a_\mathrm{p}$, in 1/s. So $1/(k_\mathrm{o}a_\mathrm{p})$ is the time for one chance, and $H_\mathrm{tu}$ is how far the gas flies in this time. Fast gas needs a high tower, for the same reason that a fast car needs a long road to brake.

::: theorem thm:abx-height (The height of a packed tower) {lean="none: a balance over a model of a tower, not a statement of mathematics alone"}
A thin gas is washed in counter-flow in a tower of the height $Z$, with the same $u$, $k_\mathrm{o}$ and $a_\mathrm{p}$ at every height. Then
$$ Z = H_\mathrm{tu}\,N_\mathrm{tu} . $$ {#eq:abx-height}
If the liquid comes in clean and $y^* = Kx$, the number is
$$ N_\mathrm{tu} = \frac{\ln\!\left[\left(1 - \dfrac{1}{\Phi}\right)\dfrac{y_\mathrm{in}}{y_\mathrm{out}} + \dfrac{1}{\Phi}\right]}{1 - \dfrac{1}{\Phi}} , $$ {#eq:abx-units}
and for $\Phi$ = 1 it is $y_\mathrm{in}/y_\mathrm{out} - 1$.
:::

::: derivation der:abx-height (Add up the slices) {for=thm:abx-height lean="none: the steps are balances of a model"}
1. Add all slices from the top, where $y = y_\mathrm{out}$, to the bottom, where $y = y_\mathrm{in}$. The length $H_\mathrm{tu}$ is the same in each, so it comes out of the sum. What is left is @eq:abx-number.
2. The line gives $x = (y - y_\mathrm{out})\,\dot n_\mathrm{G}/\dot n_\mathrm{L}$ for clean liquid. So $y^* = Kx = (y - y_\mathrm{out})/\Phi$.
3. The distance to the curve is $y - y^* = (1 - 1/\Phi)\,y + y_\mathrm{out}/\Phi$. It is a straight function of $y$.
4. Its integral is a logarithm:
$$ N_\mathrm{tu} = \frac{1}{1 - 1/\Phi}\,\ln\frac{(1 - 1/\Phi)\,y_\mathrm{in} + y_\mathrm{out}/\Phi}{y_\mathrm{out}} . $$
Divide inside the logarithm, and this is @eq:abx-units.
5. If $\Phi = 1$, the distance is $y_\mathrm{out}$ everywhere, and the integral is $(y_\mathrm{in} - y_\mathrm{out})/y_\mathrm{out}$.
:::

Compare with @eq:abx-stages. The logarithm is the same, and only the number below it is another one. So for each wash the two counts have a fixed ratio, $N_\mathrm{tu}/N = \ln\Phi/(1 - 1/\Phi)$. For $\Phi$ = 1.425 this is 1.19. A stage gives a jump, and a transfer unit gives a slide, and one jump is worth about one slide.

::: figure fig:abx-chances-as-an-area {fig=t2-10-chances-as-an-area width=1}
The number of transfer units is the area under $1/(y - y^*)$, from what goes out to what comes in. Drawn for the wash with 1.5 times the least water. Half of the area lies to the left of 0.63 percent, where the gas is nearly clean. Computed.
:::

If the curve is not straight, there is no formula. Then plot $1/(y - y^*)$ against $y$ and count the squares below it (@fig:abx-chances-as-an-area). The picture says one thing more: the last bit is the dearest. There the gas has hardly anything left to give, so the distance is small and the bar is high.

::: example ex:abx-tower-height (From units to metres)
The gas of @ex:abx-wash goes through a tower with rings at $u$ = 1 m/s. The rings have $a_\mathrm{p}$ = 100 m²/m³, and the coefficient is $k_\mathrm{o}$ = 0.017 m/s. How high must the tower be with 1.5 times the least water?

*One unit.*
$$ H_\mathrm{tu} = \frac{\qty{1}{m/s}}{\qty{0.017}{m/s}\times\qty{100}{m^2/m^3}} = \qty{0.59}{m} , $$
so about 0.6 m.

*The number.* The logarithm is 1.90, as before, and $1 - 1/1.425 = 0.298$. So $N_\mathrm{tu} = 1.90/0.298 = 6.4$.

*The height.* $Z = 0.6\times6.4 = 3.8$ m.

| Water, in units of the least | 1.05 | 1.1 | 1.2 | 1.5 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| transfer units | 19.5 | 13.9 | 9.8 | 6.4 | 4.9 | 4.0 |
| height in m, at 0.6 m a unit | 11.7 | 8.3 | 5.9 | 3.8 | 2.9 | 2.4 |

*Look back.* The clock agrees. In 3.8 m the gas stays about 4 s in the tower. One chance takes $1/(0.017\times100) = 0.6$ s, and there are six of them.
:::

::: figure fig:abx-grow-the-tower {fig=t2-10-grow-the-tower width=1 interactive=abx-grow-the-tower}
The share in the gas against the height, for the wash with $K$ = 1.2. The dashed line is the share that would agree with the water at the same height. The distance between the two drives the wash. Computed.
:::

In the moving version of @fig:abx-grow-the-tower you can make the tower higher, open the tap, and change the height of a unit. Try one thing first. Turn the water below the least amount and make the tower as high as you like. The two curves meet at the bottom, and the gas at the top never gets clean.

## Each nine costs the same {#sec:abx-each-nine}

Go back to the prediction. Water holds this gas firmly, so $y^*$ is zero and the water never pushes back. Then
$$ N_\mathrm{tu} = \int_{y_\mathrm{out}}^{y_\mathrm{in}}\frac{\mathrm{d}y}{y} = \ln\frac{y_\mathrm{in}}{y_\mathrm{out}} . $$ {#eq:abx-firm}
For 95 percent the gas falls by the factor 20, and this takes $\ln 20 = 3.0$ units. For 99.75 percent it falls by the factor 400, and this takes $\ln 400 = 6.0$ units. So the tower must be *twice* as high: 8 m. Both steps are a fall by the factor 20, and each fall by the same factor costs the same height.

::: figure fig:abx-each-nine-costs-the-same {fig=t2-10-each-nine-costs-the-same width=1}
What is left against the height, both for 0.6 m a unit. The scale goes in steps of ten. For a gas that water holds firmly each step costs the same. In the wash of @ex:abx-wash the water pushes back, and each step costs more, in the end over three times as much. Computed.
:::

Many people guess a height near 4.2 m, because only five percent were missing. Others guess 80 m, because the rest is twenty times smaller. The logarithm lies between them.

And if the water does push back? Take the wash of @ex:abx-wash with $\Phi$ = 1.425. For 95 percent it needs 6.4 units, and for 99.75 percent 16.1. This is not twice as much but 2.5 times. The water of the lower tower has some of the gas in it, and the last molecules find a door that is half closed. *First ask how firmly the water holds the gas.*

::: figure fig:abx-check-height {fig=t2-10-check-height width=1}
For the third check question. Two washes, A and B, with the same gas, the same goal and the same rings. The curves show $1/(y - y^*)$ against the share in the gas. The numbers are invented.
:::

::: check chk:a-tower-without-trays
1. A tower has $H_\mathrm{tu}$ = 0.5 m and is 4 m high. How many transfer units does it have? What changes in this number if the gas flows twice as fast?
2. Water holds a gas firmly. One tower lets 1 percent through. What does a tower of twice the height let through?
3. In @fig:abx-check-height, which wash needs the higher tower, and which of the two has more water?
4. Which of the two questions of @sec:abx-split does each of these change: smaller rings, colder water, a stricter goal, faster gas?
:::
