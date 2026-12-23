---
title: Lines that bend
---

A measured line can bend up, bend down, turn round, or fall when you expect it to rise. A beginner says "bad data". Sometimes this is right. But a bend that comes back in a second run is the best thing that a line can give you, because it speaks about the *steps*.

One rule for all pictures here: on the axis of $1/T$, warm is at the *left*.

## Two ways at once {#sec:war-two-ways}

A substance can fall apart in two ways. The first has a low barrier and few chances, the second a high barrier and many. Both run at the same time, so their constants add: $k = k_1 + k_2$. What slope do you measure?

::: law law:war-two-ways (The slope of two ways at once) {lean="none: the derivative of the logarithm of a sum"}
For $k = k_1 + k_2$, with the slopes $E_1$ and $E_2$,
$$ E_\mathrm{a} = w_1E_1 + w_2E_2, \qquad w_1 = \frac{k_1}{k_1 + k_2}, \quad w_2 = \frac{k_2}{k_1 + k_2}. $$ {#eq:war-two-ways}

Each way counts with the share of the reaction that goes through it.
:::

::: derivation der:war-two-ways (Why the shares are the weights) {lean="none: the derivative of the logarithm of a sum"}
By @eq:war-measured-slope, $\mathrm{d}k_1/\mathrm{d}T = k_1E_1/(RT^2)$, and the same for the second way. Add them and divide by $k = k_1 + k_2$. The factor $1/(RT^2)$ is common to both, and what stays is $(k_1E_1 + k_2E_2)/(k_1 + k_2)$.
:::

This is the law of the two means again, now for ways and not for molecules. When it gets warmer the steep way wins more and more of the traffic. So the slope grows, and the line bends *up* at the warm end.

::: example ex:war-two-ways (Fifty and a hundred)
Two ways have 50 and 100 kJ/mol, and at 350 K they are equally fast. Which slope do you measure between 300 and 400 K?

At 350 K each share is one half, and the slope is 75. At another $T$ the ratio is $k_2/k_1 = \exp\left[\frac{50{,}000}{R}\left(\frac{1}{350\ \mathrm{K}} - \frac{1}{T}\right)\right]$.

| $T$, K | share of the first way | slope, kJ/mol |
| --- | --- | --- |
| 300 | 0.946 | 52.7 |
| 325 | 0.789 | 60.5 |
| 350 | 0.500 | 75.0 |
| 375 | 0.241 | 87.9 |
| 400 | 0.105 | 94.8 |

A careful chemist measures from 340 to 360 K, finds a fine straight piece with 75 kJ/mol, and prints it. No step in the flask has 75.
:::

::: figure fig:war-two-ways {fig=p4-05-two-ways-at-once width=0.85}
Two ways at once. The two thin lines are the ways, and the thick one is what you measure, their sum. It bends up toward the warm end.
:::

## Two steps in a row {#sec:war-two-steps}

Now put the two behind each other. A substance must first pass one step and then a second one, as a grain of sugar must first dissolve and then react. Each step takes its time, and the *times* add. The time of a step goes as $1/k$, so in the simplest case $1/k = 1/k_1 + 1/k_2$. (Chapter 6 shows when this is allowed.)

Here the *slow* step decides. In the cold it is the one with the high barrier. When it gets warm, this step becomes fast sooner than the other one, and then the other one is the slow one. So the slope *falls* on the way to the warm end. With 80 and 16 kJ/mol, equal at 330 K, it is 78 at 290 K, 48 at 330 K and 21 at 370 K.

::: figure fig:war-two-steps {fig=p4-05-two-steps-in-a-row width=0.85}
Two steps in a row. Now the measured line keeps below both thin lines, and it gets flatter toward the warm end.
:::

The low slope at the warm end has a cause that you often meet. Many times the second step is no reaction but *travel*: a substance must find its way through a liquid, a pore or a layer. Such travel has a small slope. Arrhenius gave about 2 percent per degree for the thickness of a liquid, and by @eq:war-measured-slope this is $8.314 \times 298^2 \times 0.02 = 15$ kJ/mol. So when a slope drops from 80 to about 16 in the warm, do not write "the mechanism changed". Ask first if your stirrer is too slow. In a home lab with a tablet you will meet this question at once.

::: figure fig:war-bend-reader {fig=p4-05-bend-reader width=1 interactive=bend-reader}
Choose two barriers, and choose if the two work side by side or one behind the other. The curve is what you would measure. Side by side it bends up toward the warm end, and in a row it bends down.
:::

A line that bends up says "side by side", and one that bends down says "in a row". Is this a law? For sums of constants it is: @exr:war-sum-bends-up shows that a sum of ways can never bend down. The other direction is only a hint, because there are more ways to bend a line down. Here is one.

## A catalyst that dies {#sec:war-dying}

Yeast gives more gas in a warm dough than in a cold one. In a hot one it gives none. In between there is a best temperature. No barrier does this. What happens?

An enzyme is a folded molecule, and it works only in its folded form. When it gets warm, a part of it unfolds. If the two forms are in balance, with the constant $K$ for unfolding, the working part is $1/(1+K)$, and
$$ k = \frac{k_\mathrm{cat}}{1 + K}. $$ {#eq:war-dying}
Unfolding takes up much heat, in our picture 300 kJ/mol, so $K$ grows steeply. In the cold it is nearly zero and you see the slope of the step. A few degrees above the middle point of the unfolding it is large, and you see the slope of the step *minus* the heat of unfolding.

::: figure fig:war-enzyme {fig=p4-05-enzyme-that-dies width=1}
An invented enzyme with a step of 50 kJ/mol, and an unfolding of 300 kJ/mol whose middle is at 45 °C. Left, as a cook sees it: a best temperature near 40 °C. Right, as a chemist draws it: a line that turns round.
:::

Be careful with this picture in one respect. It says that the enzyme comes back when it cools down. Some do. Many do not: a boiled egg stays boiled. Then the result also depends on *how long* it was warm, and there is no "best temperature" without a time beside it. So keep the time the same when you compare.

## Living things {#sec:war-living}

What about the milk? Milk turns sour because bacteria grow in it, and a cell has thousands of steps, each with its slope. In 1982 David Ratkowsky and others took data for many bacteria and found that the law of Arrhenius does not describe their growth well. The points of $\ln(\text{rate})$ against $1/T$ make a curve. Another rule fits over a wide range: the *square root* of the rate is a straight line against the temperature itself,
$$ \sqrt{r} = b\,(T - T_0), $$ {#eq:war-root-growth}
where $T_0$ is a number for each species of bacterium [@ratkowsky1982]. (We read the summary of the paper.)

Take $T_0 = -5$ °C, a number that we make up. Then from 5 to 25 °C the growth gets $(30/10)^2 = 9$ times as fast. By @eq:war-measured-slope this law has the slope $2RT^2/(T - T_0)$. That is 129 kJ/mol at 5 °C and 49 at 25 °C. So here is the surprise. The question "what is the barrier of milk?" has no answer. There is no single step behind it, and no single slope. A refrigerator does its best work because the line of life is steepest in the cold.

## Constants that multiply {#sec:war-multiply}

A slope can also be a *sum*. Suppose that a step with the constant $k_2$ needs a species that is in fast balance with the start, with the constant $K$. Then the measured constant is a product.

::: law law:war-composite (Constants multiply, slopes add) {lean="none: the logarithm of a product, differentiated"}
If $k = K\,k_2$, then
$$ E_\mathrm{a} = \Delta H^\circ + E_2, $$ {#eq:war-composite}
where $\Delta H^\circ$ is the heat of the balance and $E_2$ the slope of the step. For a power, $k = K^{n}k_2$, it is $n\,\Delta H^\circ + E_2$. A constant in the denominator counts with a minus sign.
:::

The reason is short. The logarithm of a product is a sum, and $RT^2\,\mathrm{d}\ln K/\mathrm{d}T = \Delta H^\circ$ by the equation of van 't Hoff.

::: figure fig:war-composite {fig=p4-05-composite-slope width=1}
How to read a composite constant. Constants multiply along the top row, and below each of them stands its share of the slope.
:::

::: example ex:war-hydrogen-bromide (A slope without a step)
In 1907 Max Bodenstein and Samuel Lind measured how hydrogen and bromine make $\ce{HBr}$ [@bodenstein1907, Table 14]. Their constant grows from $3.24 \times 10^{-4}$ at about 225 °C to 0.0856 at 301.3 °C. What is the slope, and which step has it?

The four constants (with 0.00260 at 251.4 and 0.0159 at 277.5 °C) give a line with $175 \pm 2$ kJ/mol. (For the lowest temperature the paper prints 224.7 °C in this table and 225.7 °C in others. We used 225.7. The other one gives 172.)

*Which step?* None. The rate law of this reaction has the *square root* of the bromine in it, and the authors themselves say that their constant holds several factors, among them the balance between bromine and its atoms. By @eq:war-composite the slope is then $\tfrac12\Delta H^\circ(\ce{Br2 -> 2Br})$ plus the slope of the step in which an atom meets hydrogen. Chapter 10 takes this reaction apart.
:::

## Below zero {#sec:war-below-zero}

Now let the balance give out heat. Then $\Delta H^\circ$ is negative. If it is larger than $E_2$, the sum is below zero, and the reaction gets *slower* when you warm it.

::: example ex:war-below-zero (Slower when warmer)
For $\ce{2NO + O2 -> 2NO2}$ a group of experts recommends $k = 3.3 \times 10^{-39}\,\mathrm{e}^{530\ \mathrm{K}/T}\ \mathrm{cm^6\,s^{-1}}$ between 270 and 600 K [@atkinson2004, page 1573]. What is the slope, and what do ten degrees do?

Compare with $\mathrm{e}^{-E_\mathrm{a}/(RT)}$. Here $-E_\mathrm{a}/R = 530$ K, so $E_\mathrm{a} = -4.4$ kJ/mol, with an uncertainty of 3.3. From 25 to 35 °C the constant falls to 0.94 of its value. From 270 to 600 K it falls to a third. One of the studies on that page saw it rise again above 600 K, so this line bends too.
:::

::: figure fig:war-below-zero {fig=p4-05-below-zero width=0.85}
The recommended constant for $\ce{2NO + O2}$. Toward the warm end it goes down.
:::

A path of three molecules that meet at one point is hard to believe. One reading that fits has two steps: two molecules form a loose pair in a fast balance that gives out heat, and then the pair meets the third molecule. In the warm there are fewer pairs. The page of the experts names such readings and does not decide between them. We may say that the slope is *consistent with* a pair. Chapter 7 looks closer at three that meet.

## Flat in the cold {#sec:war-flat}

One more bend, at the other end of the scale. In gases far below the ice point some lines stop falling and get flat, or they turn round. The gas of methanol, $\ce{CH3OH}$, reacts with $\ce{OH}$ over a barrier. And yet its constant at 63 K is almost a hundred times as large as at about 200 K [@shannon2013]. The authors explain it like this: the two form a loose pair that lives long in the cold, and there is time for a hydrogen atom to go *through* the barrier and not over it. That is a matter for quantum mechanics, and P14 has it. (We read the summary of the paper.)

::: figure fig:war-tunnel {fig=p4-05-tunnel-hint width=0.85}
A drawn curve for a reaction that has a second way through the barrier. In the cold it leaves the line of Arrhenius and gets flat. An invented case.
:::

## Read a bend {#sec:war-read-a-bend}

| What you see, going from cold to warm | One cause that fits | Ask for |
| ---------------------------- | ---------------------------- | ---------------------------- |
| steeper and steeper | two ways at once | the products of each way |
| flatter and flatter, still rising | two steps in a row, or slow travel | the same run with faster stirring |
| up, then down | a catalyst that dies | a run after cooling down again |
| down all the way | a balance that gives out heat, before the slow step | the order in each partner |
| flat in the cold, then steep | a way through the barrier | the same with heavy hydrogen, D for H |

The middle column says "one cause that fits". A bend tells you that more than one thing decides. It does not tell you which. The last column is where the next experiment comes from.

::: check chk:lines-that-bend
1. Two ways have 40 and 120 kJ/mol. The measured slope is 60. Which share goes through the first way?
2. A constant is $k = K k_2$ with $\Delta H^\circ = -30$ and $E_2 = 20$ kJ/mol. What does ten degrees more do?
3. A line gets flatter in the warm. A friend stirs twice as fast, and the warm points rise, but the cold ones stay. What did you measure in the warm?
4. Match the four lines in @fig:war-check-bends with four rows of the table.
:::

::: figure fig:war-check-bends {fig=p4-05-check-bends width=1}
For the check question 4. Warm is at the left in each graph.
:::

Enough paper. The next page needs a cup, a thermometer and a tablet.
