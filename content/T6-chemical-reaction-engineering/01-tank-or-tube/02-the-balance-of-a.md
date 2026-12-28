---
title: The balance of A
---

You stand at the outlet of a stirred tank with a glass. You fill it and measure how much A is in it. Without opening the tank, you now know how much A is at the bottom, how much is beside the stirrer and how fast A reacts in there. How can one glass tell so much?

## One line around the tank {#sec:tnk-one-line}

Draw a line around the liquid and count what crosses it. Only A counts. The stream brings the volume $\dot V$ in each minute, and each litre of it holds $c_0$. It takes the same volume out, and each litre holds what the tank holds, $c$. Inside, $r$ moles react in each litre in each minute, and there are $V$ litres.

::: figure fig:tnk-box-of-a {fig=t6-01-box-of-a width=1}
The balance of A around a stirred tank. The letters $c$ in the tank and the $c$ in the outlet are the same number. This is what the stirrer is for.
:::

::: derivation der:tnk-tank-equation (The equation of the stirred tank) {lean="none: a balance and one division"}
Start from @eq:mbl-general. The tank is steady, so nothing is stored, and no A is made:
$$ 0 = \dot V c_0 - \dot V c - rV . $$ {#eq:tnk-tank-balance}
Of the A that came in, the share $X$ has reacted. So $c_0 - c = c_0X$, if the volume of the stream does not change on its way. Put it in and divide by $\dot V$ and by $r$:
$$ \frac{V}{\dot V} = \frac{c_0X}{r} . $$
On the left stands a time. We call it $\tau$, and we get
$$ \tau = \frac{c_0X}{r} , \qquad r \text{ taken at the outlet} . $$ {#eq:tnk-tank}
:::

The last words of @eq:tnk-tank are the most important ones of this chapter. The rate depends on what is there. What is there is the mixture of the tank, and this is the mixture of the outlet.

::: definition def:tnk-space-time (Space time) {lean="none: a definition"}
The **space time** of a vessel is its volume divided by the volume flow at the inlet,
$$ \tau = \frac{V}{\dot V} . $$ {#eq:tnk-space-time}
In this time the inlet brings as much volume as the vessel holds.
:::

For a stirred tank whose stream keeps its volume you know $\tau$ already. It is the mean time in the tank (@def:tim-mean-time). For a gas that grows on its way the two are not the same, and @sec:tnk-gas-correct shows the difference. Space time is what you can read from the outside: a volume and a pump. In Chapter 7 we ask what the molecules say about it.

## The fall at the door {#sec:tnk-fall-at-the-door}

Which path does the concentration take from the feed pipe to the outlet? Before you look at @fig:tnk-feed-jumps-down, draw it for a tank. Many people draw a slope that begins high at the inlet and ends low at the outlet.

::: figure fig:tnk-feed-jumps-down {fig=t6-01-feed-jumps-down width=1}
The share of A along the way. In the tank there is one step, right at the door, and then nothing more happens. In the tube it is a slope.
:::

There is no slope. A drop of feed falls into the pot, and the stirrer spreads it over the whole pot before anything else can happen. From one moment to the next its molecules sit in a thin mixture. The fall is not a reaction. The A of the drop is still there, but it is surrounded by the old, tired liquid.

This is what the pot wastes. The feed comes in rich, and a rich mixture reacts fast. The tank throws this richness away at the door. *A stirred tank works everywhere at the rate of its outlet, and this is the lowest rate of the whole way, if the rate falls when A gets less.*

::: figure fig:tnk-check-corner-of-a-tank {fig=t6-01-check-corner-of-a-tank width=1}
For the first question below. Five places on the way through a stirred tank.
:::

## How many chances? {#sec:tnk-chances}

Take a reaction of first order, $r = kc$. With $c = c_0(1-X)$ the equation of the tank becomes $\tau = X/\bigl(k(1-X)\bigr)$. Solve it for the conversion:
$$ X = \frac{k\tau}{1 + k\tau} . $$ {#eq:tnk-tank-first}

The concentration of the feed has gone. Only one number is left, $k\tau$. It has no unit: $k$ is counted per minute, and $\tau$ in minutes. What does it count?

Think of one molecule of A. In a short time, a hundredth of a minute say, it reacts with a small probability, $k$ times this time. Now let it stay for $\tau$, and pretend that it could react again and again. Then it would react $k\tau$ times on average. So $k\tau$ is the number of chances that the vessel gives to a molecule. With $k\tau = 0.1$ most molecules leave as they came. With $k\tau = 10$ the vessel is generous.

::: definition def:tnk-damkohler (Damköhler number) {lean="none: a definition"}
The **Damköhler number** compares the time that a vessel gives with the time that a reaction needs. With $r_0$, the rate in the mixture of the feed, it is
$$ \mathrm{Da} = \frac{\tau\,r_0}{c_0} . $$ {#eq:tnk-damkohler}
For first order it is $k\tau$, for second order $kc_0\tau$.
:::

::: example ex:tnk-the-test (The pot and the pipe of the opening)
*What we know.* Half a litre in a minute goes into one litre, so $\tau = 1/0.5 = \qty{2}{min}$. The dye fades with $k = \qty{1}{min^{-1}}$. This is an invented number. So $k\tau = 2$.

*The pot.* From @eq:tnk-tank-first, $X = 2/3 = 0.667$.

*The test with the balance.* Say the feed has 0.30 mol/L. Then the tank has 0.10 mol/L, everywhere. In come $0.5\times0.30 = 0.150$ mol in a minute, out go $0.5\times0.10 = 0.050$ mol. In the litre $1\times0.10\times1 = 0.100$ mol react. The account closes.

*The pipe.* It has the same two chances, and it reaches 0.865. Where this number comes from is the subject of @sec:tnk-chances-of-a-tube.

*Look back.* If the whole pot worked at the rate of the feed, 0.30 mol would react in a minute, and this is twice as much as comes in. The pot has time enough. It is the mixture that is too thin.
:::

## Twice the pot, twice the product? {#sec:tnk-twice-the-pot}

::: figure fig:tnk-tank-against-chances {fig=t6-01-tank-against-chances width=1}
The conversion of a stirred tank against the number of chances. From 1 to 2 it gains 17 points, from 2 to 4 only 13, and from 4 to 9 only 10 more.
:::

If one litre brings 67 percent, will two litres bring everything? @fig:tnk-tank-against-chances says no. Two litres give $k\tau = 4$ and a conversion of 80 percent. A larger pot holds an even thinner mixture, so the litres that you had before work more slowly than they did. The last percent are the hard ones. There is no size at which a stirred tank finishes.

What does stirring harder do? In an ideal tank nothing at all. It is mixed already. The number $k\tau$ has no stirrer in it.

::: check chk:the-balance-of-a
1. At which of the five places in @fig:tnk-check-corner-of-a-tank is the concentration of A highest, and at which one is it lowest?
2. The feed of the pot gets twice as rich in A, and the flow stays the same. What happens to the conversion for a reaction of first order? And how many moles react in a minute?
3. A tank converts 90 percent. How many chances does it give, and what would 95 percent need?
:::
