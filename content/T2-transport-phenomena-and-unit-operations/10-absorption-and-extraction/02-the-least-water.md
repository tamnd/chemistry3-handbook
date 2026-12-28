---
title: The least water
---

Water costs money. A pump has to lift it to the top, and later somebody has to clean it. So turn the tap down a little, and then a little more. How far can you go?

## The line that touches {#sec:abx-touch}

The two gas shares are fixed: 2 percent comes in, and 0.1 percent may go out. Turn the tap down. The line of @eq:abx-line keeps its upper end of the tower, and it gets flatter, since its slope is $\dot n_\mathrm{L}/\dot n_\mathrm{G}$. At the bottom the water leaves with more and more in it.

::: figure fig:abx-line-that-touches {fig=t2-10-line-that-touches width=1}
Four washes with the same gas and less and less water. The line turns round its left end. With 1.14 mol of water for each mole of gas it touches the curve. With less it would cross it. Computed.
:::

At last the line meets the curve (@fig:abx-line-that-touches). At this point gas and water agree, and nothing goes over any more. A tower that comes near it needs more and more height for less and less gain. If you go further, the line crosses the curve. Then the gas at the bottom would have to give to a water that is richer than the gas allows. No tower does this, however high it is.

::: theorem thm:abx-least-solvent (The least solvent) {lean="none: a balance over a model of a tower, not a statement of mathematics alone"}
A thin gas is washed in counter-flow from $y_\mathrm{in}$ to $y_\mathrm{out}$, and the agreement is the straight line $y^* = Kx$. Then every tower needs more liquid than
$$ \left(\frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\right)_\mathrm{min} = \frac{y_\mathrm{in} - y_\mathrm{out}}{y_\mathrm{in}/K - x_\mathrm{in}} . $$ {#eq:abx-least-solvent}
:::

::: derivation der:abx-least-solvent (Water that is as full as it can be) {for=thm:abx-least-solvent lean="none: the steps are balances of a model"}
1. The liquid leaves at the bottom, where the gas comes in. At best it agrees with this gas: $x_\mathrm{out} = y_\mathrm{in}/K$. It cannot hold more.
2. Balance of the whole tower: what the gas loses, the liquid gains. So $\dot n_\mathrm{G}\,(y_\mathrm{in} - y_\mathrm{out}) = \dot n_\mathrm{L}\,(x_\mathrm{out} - x_\mathrm{in})$.
3. Put the largest $x_\mathrm{out}$ into the balance and divide. Less liquid would have to hold more than it can.
:::

This is the same edge as the least reflux in Chapter 8. There a line that touched meant a tower without an end, and here it does too. Take care of one word in the theorem: the curve has to be straight. If it bends, the line can touch it in the middle of the tower, and you have to look at the picture.

## Count the stages {#sec:abx-stages}

Now take a tower with trays. On each tray gas and water come into agreement and part. How many trays does the wash need?

You have done this already, with shirts. A shirt carries dirty water from tub to tub, and clean water comes the other way. The gas is the shirt. It carries the substance up from tray to tray. One thing is new: the water does not take the substance one to one. So compare what the two streams *can hold*. For each mole of gas that comes with the share $y$, the liquid brings $\dot n_\mathrm{L}/\dot n_\mathrm{G}$ moles, and each of them can hold $y/K$. The ratio of the two is the *wash factor*
$$ \Phi = \frac{\dot n_\mathrm{L}}{K\,\dot n_\mathrm{G}} . $$ {#eq:abx-wash-factor}
It is a pure number. In the picture it is the slope of the line divided by the slope of the curve. If $\Phi$ is above 1, the water can hold all that comes. If it is below 1, it cannot. Many books call it the absorption factor.

::: theorem thm:abx-kremser (The stages of a wash) {lean="none: balances of a model, summed by hand"}
A thin gas is washed with clean liquid in $N$ equilibrium stages in counter-flow, with $y^* = Kx$. Then the share of the substance that stays in the gas is
$$ \frac{y_\mathrm{out}}{y_\mathrm{in}} = \frac{1}{1 + \Phi + \Phi^2 + \dots + \Phi^N} = \frac{\Phi - 1}{\Phi^{N+1} - 1} . $$ {#eq:abx-kremser}
The second form holds if $\Phi$ is not 1. Turned round, it gives the number of stages:
$$ N = \frac{\ln\!\left[\left(1 - \dfrac{1}{\Phi}\right)\dfrac{y_\mathrm{in}}{y_\mathrm{out}} + \dfrac{1}{\Phi}\right]}{\ln \Phi} . $$ {#eq:abx-stages}
:::

::: derivation der:abx-kremser (Drops that grow by the factor Φ) {for=thm:abx-kremser lean="none: the steps are balances of a model"}
1. Number the trays from the top. The gas that leaves tray $i$ has the share $y_i$, and the liquid that leaves it agrees with it: $x_i = y_i/K$.
2. Balance of tray $i$. From below comes gas with $y_{i+1}$, and from above comes liquid with $x_{i-1}$. So $\dot n_\mathrm{G}\,(y_{i+1} - y_i) = \dot n_\mathrm{L}\,(x_i - x_{i-1})$.
3. Put $x = y/K$ in, and divide by $\dot n_\mathrm{G}$: $y_{i+1} - y_i = \Phi\,(y_i - y_{i-1})$. *Each drop is $\Phi$ times as large as the drop above it.*
4. The liquid at the top is clean, so the first drop is $y_1$ itself. This is $y_\mathrm{out}$. The next drops are $\Phi\,y_\mathrm{out}$, $\Phi^2y_\mathrm{out}$, and so on up to $\Phi^Ny_\mathrm{out}$.
5. All drops together lead up to $y_\mathrm{in} = y_\mathrm{out}\,(1 + \Phi + \dots + \Phi^N)$. This is the first form. Sum the row, and you have the second. Solve it for $N$ with a logarithm, and you have the third.
:::

It is the same sum as in @thm:eqs-counter-wash, with $\Phi$ in the place of $r$. The formula is a *model*: thin gas, one temperature, a straight curve and perfect stages. Books call it the formula of Kremser.

::: figure fig:abx-kremser-chart {fig=t2-10-kremser-chart width=1}
What is left in the gas after 1 to 10 stages, for five wash factors. Each step of the scale upward is a factor of ten. For a factor below 1 the points come to rest. Computed.
:::

Look at @fig:abx-kremser-chart. With $\Phi$ = 2 each stage more halves the rest, nearly. With $\Phi$ = 1 it goes slowly: ten stages still leave 9 percent. And with $\Phi$ = 0.5 the points stop at 50 percent. Half of the substance has no room in the water, and no number of trays makes room. *If the water cannot hold it, more trays do not help.*

## One gas, six amounts of water {#sec:abx-six}

::: example ex:abx-wash (From 2 percent to 0.1 percent)
A gas has 2 percent of a substance, and 0.1 percent may stay. The water is clean, and $K$ = 1.2. How much water, and how many stages?

*The least water.*
$$ \left(\frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\right)_\mathrm{min} = \frac{\qty{0.020}{} - \qty{0.001}{}}{\qty{0.020}{}/\qty{1.2}{} - 0} = \qty{1.14}{} . $$

*One amount in full.* Take 1.5 times the least, 1.71 mol for each mole of gas. Then $\Phi = 1.71/1.2 = 1.425$. The gas has to fall by the factor 20:
$$ N = \frac{\ln(\qty{0.298}{}\times20 + \qty{0.702}{})}{\ln \qty{1.425}{}} = \frac{\qty{1.90}{}}{\qty{0.354}{}} = \qty{5.4}{} . $$

*The others* go in the same way.

| Water, in units of the least | 1.05 | 1.1 | 1.2 | 1.5 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\Phi$ | 1.00 | 1.05 | 1.14 | 1.43 | 1.90 | 2.85 |
| stages $N$ | 19.5 | 13.6 | 9.2 | 5.4 | 3.6 | 2.5 |
| $x_\mathrm{out}$ in percent | 1.59 | 1.52 | 1.39 | 1.11 | 0.83 | 0.56 |

*Look back.* From 1.1 to 1.5 times the least water the tower loses more than half of its stages. From 2 to 3 it loses one, and the water gets thinner and thinner. A count such as 5.4 means that five stages are too few. A plant takes six, or more, since no tray is perfect.
:::

::: figure fig:abx-stages-against-solvent {fig=t2-10-stages-against-solvent width=1}
The number of stages against the water, for the gas of @ex:abx-wash. On the left stands the edge, where the tower has no end. On the right the curve is flat, and more water brings little. Computed.
:::

The curve of @fig:abx-stages-against-solvent has a steep side and a flat side, with a bend between them. You met the same form with the reflux. The good place is near the bend, and where it is, the prices say. In this chapter we often take 1.5 times the least, as our round number. @exr:abx-best-water puts prices on both sides and computes one case.

::: figure fig:abx-steps-in-a-wash {fig=t2-10-steps-in-a-wash width=1}
The same wash with 1.5 times the least water, drawn as steps. Between two trays you are on the line, and on a tray you are on the curve. Five steps are not enough, and the sixth goes too far. Computed.
:::

You can also draw it, and for a bent curve you have to (@fig:abx-steps-in-a-wash). Begin at the top of the tower, at the lower left. The gas that leaves has 0.1 percent. Go across to the curve: this is the water that leaves the first tray, 0.083 percent. Go up to the line: this is the gas that comes from the second tray, 0.24 percent. Then 0.45, 0.74, 1.15 and 1.73 percent. The sixth step passes 2 percent, so the wash has more than five stages and fewer than six. Formula and picture agree, as they must.

Look also at the *heights* of the steps. They grow from the top to the bottom, each 1.425 times as high as the last. The bottom trays do most of the work, and the top trays do the last cleaning.

::: check chk:the-least-water
1. A gas goes from 5 to 0.5 percent, the liquid comes in clean, and $K$ = 0.5. What is the least flow of liquid for each mole of gas?
2. A wash has $\Phi$ = 0.8 and twenty trays. What does @fig:abx-kremser-chart say about the share that stays? Which change helps?
3. In a wash with $\Phi$ = 2 one more tray is built in. By which factor does the rest fall, about?
4. Somebody turns the water down until $x_\mathrm{out}$ is as large as possible. What does the tower look like?
:::
