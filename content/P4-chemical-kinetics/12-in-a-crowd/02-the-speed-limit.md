---
title: The speed limit
---

Now take the best partners that there are. A and B react at the first touch, always. Then nothing about their chemistry matters any more. The only question is how fast they find each other, and this is a question for the liquid.

::: definition def:cro-diffusion-limit (Diffusion limit) {lean="none: a definition"}
The *diffusion limit* $k_\mathrm{D}$ is the rate constant that two partners would have if each first touch were a reaction. A reaction whose constant is close to it is called a **diffusion-controlled reaction**.
:::

No clever molecule, no catalyst and no enzyme gets past this limit, as long as its partner has to come by diffusion. So it is worth a computation. How large is $k_\mathrm{D}$?

## A stream to a ball {#sec:cro-stream}

Marian Smoluchowski found the way in his last years, and he was not thinking of molecules. He wanted to know how fast grains of gold in water clump together. The summary of his paper gives the picture: each grain has a ball of attraction round it, and as soon as another grain enters this ball, the two stay together for ever [@smoluchowski1918].

Do the same with one molecule A. Hold it still, and draw a ball with the radius $d$ round its centre. The distance $d$ is the one at which A and B touch, centre to centre. Each B that reaches the ball is gone at once. So there is no B at the ball, and far away its concentration is $c$. In between there is a slope, and down a slope there runs a stream (@fig:cro-stream).

::: figure fig:cro-stream {fig=p4-12-stream-to-a-ball width=0.9}
The stream to a ball. Particles of B come from all sides, and at the inner ring they vanish. Nothing piles up between the rings, so the same number must pass each ring in each second. The inner rings are small, so there the stream is dense.
:::

Now comes the one idea that does the work. After a short while nothing changes any more. Then each ring round A is passed by *the same* number of particles in each second, because they cannot pile up between two rings. But the area of a ring at the distance $r$ is $4\pi r^2$, and it gets smaller on the way in. So the slope must get steeper.

::: derivation der:cro-smoluchowski (The number of first touches) {}
*Line 1. The same stream through each ball.* Let $J$ be the number of moles of B that arrive in each second. Through the ball with the radius $r$, by the last line of @rem:cro-diffusion,
$$ J = 4\pi r^2 D\,\frac{\mathrm{d}c}{\mathrm{d}r}. $$ {#eq:cro-stream}
*Line 2. Which curve has this slope?* The slope is $J/(4\pi D)$ times $1/r^2$. The curve that has the slope $1/r^2$ is $-1/r$. So $c(r) = \text{constant} - \dfrac{J}{4\pi D}\cdot\dfrac1r$.

*Line 3. Far away.* There $1/r$ is zero and the concentration is $c$. So the constant is $c$.

*Line 4. At the ball.* There nothing is left, $c(d) = 0$. So $c = \dfrac{J}{4\pi D d}$, and
$$ J = 4\pi D d\,c. $$
*Line 5. A moves too.* From the seat of A it looks as if B did the steps of both. Two random walks together have the mean square of the first plus the mean square of the second. So $D$ is the sum, $D = D_\mathrm{A} + D_\mathrm{B}$.

*Line 6. From one A to a mole.* One molecule A swallows $J$ in each second. In a litre there are $N_\mathrm{A}[\mathrm{A}]$ of them. The rate is $4\pi Dd\,N_\mathrm{A}[\mathrm{A}][\mathrm{B}]$, and what stands before the brackets is the constant.
:::

::: law law:cro-smoluchowski (Limit by diffusion) {lean="none: a law of nature; the steady stream is an ideal"}
Two partners without charges that react at each first touch, at the distance $d$, have the rate constant
$$ k_\mathrm{D} = 4\pi D d\,N_\mathrm{A}, \qquad D = D_\mathrm{A} + D_\mathrm{B}. $$ {#eq:cro-smoluchowski}
:::

Look at the $d$. In a gas the constant grows with the *area* of the target, $\pi d^2$. In a liquid it grows with $d$ itself. Why? A gas molecule that flies past is gone. A walker in a crowd that misses a target passes near it again and again, and in the end it hits a small target nearly as surely as a large one.

Lines 2 to 4 tell you something else:
$$ c(r) = c\left(1 - \frac{d}{r}\right). $$ {#eq:cro-thin}
Near a good partner the liquid is *empty* (@fig:cro-thin). At twice the touching distance half of the B is missing, and at ten times the distance one tenth. A clears its own neighbourhood, and the liquid fills it up too slowly. That is what a speed limit looks like from the inside.

::: figure fig:cro-thin {fig=p4-12-thin-near-the-ball width=0.85}
The concentration of B round one molecule A that takes each B at the first touch. Far away it is $c$. Computed from @eq:cro-thin.
:::

## Seven billion {#sec:cro-seven}

For $k_\mathrm{D}$ you need $D$, and there is no table for each pair of molecules. But there is a good guess. A ball with the radius $a$ that is dragged through a liquid feels a force of $6\pi\eta a$ times its speed. This is a law of Stokes, and $\eta$ is the *viscosity*, the thickness of a liquid in the sense of thick honey and thin water. With it Einstein found
$$ D = \frac{k_\mathrm{B}T}{6\pi\eta a}. $$ {#eq:cro-stokes-einstein}
The warmth pushes, and the liquid holds back. Put this into @eq:cro-smoluchowski for two balls of the same size, so that $d = 2a$. Then $D = 2k_\mathrm{B}T/(6\pi\eta a)$, and
$$ k_\mathrm{D} = 4\pi \cdot \frac{2k_\mathrm{B}T}{6\pi\eta a}\cdot 2a \cdot N_\mathrm{A} = \frac{8RT}{3\eta}. $$ {#eq:cro-limit}
Did you see what happened to $a$? *It is gone.* Large balls are slow, but they are easy to hit. The two effects are equal, and they cancel (@fig:cro-size). So the limit does not know who reacts. It knows only the temperature and the viscosity.

::: figure fig:cro-size {fig=p4-12-size-cancels width=1}
Two small partners and two large ones. The large ones walk at half the speed, and the target is twice as wide. The product is the same.
:::

::: example ex:cro-limit-in-water (The limit in water)
Water at 25 °C has a viscosity of $\qty{8.90e-4}{Pa.s}$ [@iapws2011]. What is the limit?

*Solution.* By @eq:cro-limit, $k_\mathrm{D} = 8 \times 8.314 \times 298.15/(3 \times 8.90 \times 10^{-4}) = 7.4 \times 10^{6}\ \mathrm{m^3/(mol\,s)}$. A cubic metre has 1000 litres, so
$$ k_\mathrm{D} = 7.4 \times 10^{9}\ \mathrm{L/(mol\,s)}. $$

*Take the other way.* Two small molecules with $D$ = $\qty{1e-9}{m^2/s}$ each and a touching distance of 0.4 nm have $k_\mathrm{D} = 4\pi \times 2 \times 10^{-9} \times 0.4 \times 10^{-9} \times 6.022 \times 10^{23} = 6.1 \times 10^{6}\ \mathrm{m^3/(mol\,s)}$, or $6.1 \times 10^{9}$ L/(mol s). The two ways differ by a fifth. More you cannot ask for: a law for balls in a smooth liquid is used here for molecules that are no larger than the "grains" of the liquid.
:::

@fig:cro-seven has the way on one card. Remember the number as "seven billion". It is 23 times smaller than the limit in a gas.

::: figure fig:cro-seven {fig=p4-12-seven-billion width=1}
From the viscosity to the limit in three lines, with the units.
:::

## Honey and hexane {#sec:cro-liquids}

By @eq:cro-limit a liquid that is ten times as thick has a tenth of the limit. The table has some liquids at 25 °C, and @fig:cro-liquids has them on one line.

| Liquid | $\eta$, mPa s | $k_\mathrm{D}$, L/(mol s) |
| ------------ | ------- | ----------- |
| hexane | 0.295 | $2.2 \times 10^{10}$ |
| methanol | 0.55 | $1.2 \times 10^{10}$ |
| water | 0.890 | $7.4 \times 10^{9}$ |
| ethanol | 1.07 | $6.2 \times 10^{9}$ |
| olive oil | 56 | $1.2 \times 10^{8}$ |
| glycerol | 1400 | $4.7 \times 10^{6}$ |

The viscosities are from a collection [@wikipediaviscosities2026] and for water from [@iapws2011]. The one of olive oil was measured at 29 °C, so at 25 °C the oil is a little thicker still. All these limits are computed, and nobody has to believe them to 10 percent.

::: figure fig:cro-liquids {fig=p4-12-limit-against-viscosity width=0.95}
The limit against the viscosity at 25 °C. On both axes one step is a factor of ten, so the line falls by one step for each step to the right. Computed from @eq:cro-limit.
:::

Temperature acts twice. $T$ stands above the line, and the viscosity below it gets smaller in warm water. Water of 10 °C has a limit of $4.8 \times 10^{9}$, and water of 40 °C has $1.06 \times 10^{10}$ L/(mol s). So a diffusion-controlled reaction gets about twice as fast over these *thirty* degrees. If you draw its constants against $1/T$, you get an activation energy of 19 to 20 kJ/mol. There may be no hill at all between the partners. What you measure is the hill that the *water* has to climb so that a molecule can slip past its neighbours. Keep this in mind when a table shows you an $E_\mathrm{a}$ below 20.

How long does a molecule live at the limit? If B is in excess, it lives for $1/(k_\mathrm{D}[\mathrm{B}])$. With 1 mol/L of B in water this is 0.13 nanoseconds. With 1 mmol/L it is 0.13 *micro*seconds. In @fig:cro-calculator you choose the liquid, the temperature and the partner.

::: figure fig:cro-calculator {fig=p4-12-limit-calculator width=1 interactive=limit-calculator}
Three settings: water at 25 °C, water at 60 °C and olive oil at 25 °C, each with 1 mmol/L of the partner. The bars are the limit, and the numbers below are the mean life of A. Computed. In the reader you choose the setting.
:::

## Do real reactions come near it? {#sec:cro-real}

There is a great table of measured constants for three partners that are never bored: the electron in water, the hydrogen atom and the hydroxyl radical [@buxton1988]. Fast rays make them in water, and one watches them vanish. @fig:cro-real has twelve of their reactions.

::: figure fig:cro-real {fig=p4-12-reactions-at-the-limit width=1}
Measured constants of the hydroxyl radical, the hydrogen atom and the electron in water, near room temperature, and the limit from @eq:cro-limit at 25 °C as a dashed line. One step on the axis is a factor of ten. Data: [@buxton1988].
:::

Three things can be seen. *Many* reactions of these partners stand within a factor of three of the limit, although the partners have nothing in common. The liquid sets the pace, and not they. Next, some do *not* come near it. The hydroxyl radical takes a hydrogen atom from ethanol at a quarter of the limit, and it reacts with the hydrogencarbonate ion a thousand times slower. So even a wild radical is choosy. And last, some points stand *above* the line. The electron and oxygen have $1.9 \times 10^{10}$ L/(mol s), nearly three times the limit. Is the law broken?

No, but its short form @eq:cro-limit is. It is for two balls of one size that walk as Stokes says. The electron in water has a $D$ of $4.9 \times 10^{-9}$, more than twice that of oxygen, with $2.1 \times 10^{-9}\ \mathrm{m^2/s}$ [@buxton1988; @wikipediadiffusivity2026]. Put both into the long form @eq:cro-smoluchowski, and the measured constant asks for a touching distance of 0.36 nm. That is the size of a small molecule. *The long form holds.* Whenever a constant stands above seven billion, ask three questions: Does one of the partners walk faster than a ball of its size? Do the two pull at each other? Or has somebody made a mistake with a unit?

::: check chk:the-speed-limit
1. In @fig:cro-check-limit somebody has written down four constants for neutral molecules in water at 25 °C. Which one can you not believe?
2. Why does the size of the partners drop out of @eq:cro-limit?
3. How many of the molecules B are missing at three times the touching distance from a perfect partner A?
4. A diffusion-controlled reaction in water is heated from 10 to 40 °C. A friend expects the rate times eight, "twice for each ten degrees". What do you expect, and why?
:::

::: figure fig:cro-check-limit {fig=p4-12-check-limit-in-water width=1}
For check question 1. Four cards, each with a rate constant in L/(mol s). The reactions are invented.
:::
