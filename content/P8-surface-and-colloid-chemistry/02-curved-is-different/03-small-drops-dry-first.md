---
title: Small drops dry first
---

A pond lies in a closed box, and the air above it holds as much water as it can. We say the relative humidity is 100 percent. Now a drop with a radius of 10 nm joins the pond in the same box. It is the same water at the same temperature. Will it stay? You wrote down a guess at the start of the chapter. This section decides it.

## A hill has few neighbours {#sec:crv-few-neighbours}

::: figure fig:crv-fewer-neighbours-on-a-hill {fig=p8-02-fewer-neighbours-on-a-hill width=1}
One molecule at a flat edge, on a hill and in a hollow. The lines show the neighbours that it touches in this flat drawing. On the hill it has fewer, in the hollow it has more. Molecules drawn too large for the curve.
:::

At a flat edge a molecule has lost the neighbours above it. That was the beginning of Chapter 1. Look now at the hill in @fig:crv-fewer-neighbours-on-a-hill. The edge falls away to both sides, so some neighbours at the side are missing too. This molecule is held more weakly, and it leaves more easily. In the hollow it is the other way round. The liquid comes up at both sides, and the molecule is held better.

So a drop must lose more molecules each second than a pond, for each square metre. To keep it as it is, the air has to bring more molecules back. The drop needs a higher vapour pressure than the pond. The question is only: how much higher?

## From pressure to vapour {#sec:crv-from-pressure-to-vapour}

We do not have to count neighbours, because we know what the curve does. It puts the liquid under the extra pressure $\Delta p = 2\gamma/r$. And P3 Chapter 6 told us what pressure does to a Gibbs energy: $\mathrm{d}G = V\,\mathrm{d}p$ at fixed temperature.

*The liquid.* Water is hard to squeeze, so its molar volume $V_\mathrm{m}$ stays the same. One mole in the drop has more Gibbs energy than one mole in the pond by

$$ \Delta G = V_\mathrm{m}\,\Delta p = \frac{2\gamma V_\mathrm{m}}{r}. $$ {#eq:crv-extra-g}

*The vapour.* A gas gets a higher Gibbs energy when its pressure goes up from $p_0$ to $p$. One mole of an ideal gas gets $RT\ln(p/p_0)$ more.

*The balance.* The pond is in balance with vapour of the pressure $p_0$, the vapour pressure that stands in the tables. The drop is in balance with vapour of another pressure $p$. For this both must have gone up by the same amount.

::: theorem thm:crv-kelvin (Vapour pressure of a small drop) {lean="none: a balance of two Gibbs energies; the step to the exponential function is one line"}
A drop with the radius $r$ is in balance with a vapour whose relative pressure $x = p/p_0$ is given by
$$ \ln\frac{p}{p_0} = \frac{2\gamma V_\mathrm{m}}{rRT}. $$ {#eq:crv-kelvin}
This is the **Kelvin equation**. Here $p_0$ is the vapour pressure of the flat liquid at the same temperature. The vapour is an ideal gas, and $\gamma$ and $V_\mathrm{m}$ are those of the flat liquid.
:::

All the constants stand together in one length. We write

$$ l_\mathrm{K} = \frac{2\gamma V_\mathrm{m}}{RT}, \qquad\text{so}\qquad x = \frac{p}{p_0} = e^{\,l_\mathrm{K}/r}. $$ {#eq:crv-kelvin-length}

We call $l_\mathrm{K}$ the Kelvin length. For water at 25 °C it is 1.05 nm, the width of about three molecules. It has the same job as the capillary length in Chapter 1. It is the yardstick that says when a drop is small. Compare $r$ with 1 nm, and you know whether the curve matters.

::: example ex:crv-kelvin (The drop of 10 nm)
Water at 25 °C has $\gamma = \qty{0.0720}{N/m}$ and $V_\mathrm{m} = \qty{1.807e-5}{m^3/mol}$. What relative pressure does a drop with a radius of 10 nm need?

*Length.* $l_\mathrm{K} = 2\times0.0720\times1.807\times10^{-5}/(8.314\times298.15) = \qty{1.05e-9}{m}$.

*Relative pressure.* $x = e^{1.05/10} = e^{0.105} = 1.11$. The air must hold 11 % more water than a pond can give it.

*Second way, by counting.* A molecule of water takes up $\qty{0.0300}{nm^3}$. The drop has the volume $\tfrac43\pi(10)^3 = \qty{4189}{nm^3}$, so it holds $N = 1.40\times10^5$ molecules. Its surface costs $4\pi r^2\gamma = \qty{9.05e-17}{J}$. One more molecule makes the volume larger by $1/N$ of itself and the area by $\tfrac23$ of $1/N$. So it costs $\tfrac23\times9.05\times10^{-17}/(1.40\times10^5) = \qty{4.3e-22}{J}$ of new edge. Compare this with $kT = \qty{4.12e-21}{J}$. The ratio is 0.105, the same exponent as before.
:::

Now to the box. The pond keeps the air at $x = 1$. The drop would need $x = 1.11$. For the drop this air is too dry, so it loses water. With each molecule that goes, $r$ gets smaller and the drop needs still more vapour. Nothing stops this. The drop vanishes, and its water ends in the pond. If you wrote that both stay because both are water, you are in good company. The error is to think that "100 percent" is a property of the air and the water. It belongs to *flat* water.

::: figure fig:crv-kelvin-curve {fig=p8-02-kelvin-curve width=1 interactive=crv-kelvin-curve}
The relative pressure of water at 25 °C against the radius. The upper line is for drops, the lower one for hollows. Both come near to 1 when the face gets flat. Below 1 nm the lines are dashed, because there the equation is only a guess.
:::

| radius of the drop, nm | relative pressure $x$ | $\Delta p$ inside, bar |
| ------------------ | ------------------ | ------------------ |
| 1000 | 1.001 | 1.44 |
| 100 | 1.011 | 14.4 |
| 10 | 1.11 | 144 |
| 5 | 1.23 | 288 |
| 2 | 1.69 | 720 |
| 1 | 2.86 | 1440 |

Table: What a drop of water needs at 25 °C. Computed from @eq:crv-kelvin with the tension from [@iapws2014].

@fig:crv-kelvin-curve shows the steep end. A drop needs 1 % more at 105 nm and 10 % more at 11 nm. Above a micrometre you can forget the curve.

How far down may we believe it? A drop of 1 nm has 140 molecules, and more than half of them lie at the edge. It is hardly a ball of liquid with a skin of fixed price. So take 2.86 as a sign that the effect is large and not as a number for a table.

## The other sign {#sec:crv-other-sign}

A face can also be hollow. Think of water in a very narrow crack that it wets, or of a bubble of vapour in water. Now the liquid is on the outer side of the curve, and its pressure is *lower* than that of the gas by $2\gamma/r$. Every step stays the same, only the sign turns:

$$ \ln\frac{p}{p_0} = -\frac{l_\mathrm{K}}{r}. $$ {#eq:crv-kelvin-hollow}

::: figure fig:crv-hollow-holds-water {fig=p8-02-hollow-holds-water width=1}
The same air, three faces. The relative pressure is 0.95. The pond dries, the drop dries faster, and a hollow with a radius of 20 nm keeps its water.
:::

Water in a hollow is at home in air that is too dry for a pond. For a radius of 20 nm the line gives $e^{-1.05/20} = 0.95$. In air with a relative humidity of 95 % the pond in @fig:crv-hollow-holds-water dries up, and the hollow stays full. In a room with 50 % only hollows below 1.5 nm can stay full. This is why fine sand, cloth and cement hold some water in dry air. It is also why a filter full of narrow holes takes vapour out of air. Chapter 7 measures holes in this way.

The equation does better here than we may hope. In 2020 a group built slits between flat crystals that have room for a single layer of water. Water filled the slits of mica at nearly the humidity that the Kelvin equation gives. The authors call this agreement partly luck: walls that bend a little hide the steps that one would expect from single molecules [@yang2020].

## A tube in a box {#sec:crv-tube-in-a-box}

::: figure fig:crv-history-kelvin {fig=p8-02-history-kelvin width=1}
A thin tube stands in water, and all is in one closed box. The water in the tube has climbed to the height $h$. At this height the vapour is thinner than at the pond. The hollow face up there must be in balance with this thinner vapour.
:::

William Thomson, who later became Lord Kelvin, wrote about "the equilibrium of vapour at a curved surface of liquid" in 1871 [@thomson1871]. @fig:crv-history-kelvin shows how one can find the law with a tube, without a word about Gibbs energy.

Water climbs in the tube until its weight takes up the pressure that the hollow face lacks: $\rho g h = 2\gamma/r$. Now look at the vapour outside. It has weight too, so it gets thinner with height, as the air does on a mountain. For a gas with the molar mass $M$ at one temperature

$$ \ln\frac{p(h)}{p_0} = -\frac{Mgh}{RT}. $$ {#eq:crv-vapour-height}

Put in $gh = 2\gamma/(\rho r)$ and remember that $M/\rho$ is $V_\mathrm{m}$. What you get is @eq:crv-kelvin-hollow.

What if the hollow face had *another* vapour pressure than this? Then water would evaporate up there and condense down here, or the other way, and climb again in the tube, round and round. A mill in the box would turn for ever and take its work from nothing. That cannot be. So the Kelvin equation must hold, or else the box would be a machine that P3 has forbidden.

## Where does it matter? {#sec:crv-where-it-matters}

::: figure fig:crv-where-kelvin-matters {fig=p8-02-where-kelvin-matters width=1}
How much more vapour a drop needs than a pond, in percent, on a ladder of sizes. The axis goes in factors of ten. Computed for water at 25 °C.
:::

Read @fig:crv-where-kelvin-matters from the left. A raindrop needs a ten thousandth of a percent more than a pond. Nobody will ever measure that. A drop of fog needs about a hundredth of a percent. At the size of a virus it is two percent, and there it begins to count. A drop smaller than that cannot live in any air that you have ever breathed.

And here is a riddle. Every drop of rain was once small. It was a drop of 1 nm at some moment, and then it needed nearly three times the vapour that air can hold. Such air does not exist over a field. How did the first drop come through? We keep this question for @sec:crv-hundred-percent.

::: check chk:crv-kelvin
1. Two drops of 5 nm and of 50 nm are in a closed box, and there is no pond. The air is somewhere between what the two need. What happens to each?
2. Alcohol has a third of the tension of water and three times its molar volume. Is its Kelvin length much smaller than that of water?
3. A cloth is damp although the air in the room has only 80 % humidity. Which radius must its narrow places have?
4. The Kelvin equation has $T$ in the bottom, and $\gamma$ falls when it gets warmer. Does a warm drop need a relative pressure that is higher or lower than that of a cold drop with the same radius?
:::
