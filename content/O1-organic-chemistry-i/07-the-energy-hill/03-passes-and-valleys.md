---
title: Passes and valleys
---

A path goes over two passes, with a high valley between them. A walker arrives in the valley in the evening. The village there is small and the wind is cold, but she can put up a tent and stay a night. On the pass itself she cannot. The ground falls away in front of her and behind her, and one step in either direction takes her down.

Many reactions go over two passes. The place between them has a name, and so has the top. Students mix up the two more often than anything else on a profile [@popova2018]. The difference is easy to feel when you think of the walker.

## Nothing stays on a pass {#sec:hil-nothing-stays}

What does the walker feel on the pass, and what in the valley? @fig:hil-pass-and-valley gives her a small push in both places.

::: figure fig:hil-pass-and-valley {fig=o1-07-pass-and-valley width=1}
A walker on a pass and a tent in a high valley. A push to the side brings the walker down. In the valley it brings her back.
:::

::: definition def:hil-pass (Pass, or transition state)
The transition state of a step is the arrangement of atoms at the top of its hill. Along the way of the reaction each small move lowers its energy. It is not a substance. It has no lifetime that one could make longer, and no bottle can hold it.
:::

The full theory of the transition state has its home in Chapter 8 of volume P4. For us the picture of the pass is enough, and "pass" is the word that we use.

What is a pass like as a molecule? It is caught in the middle of the act. The bond that breaks is long, but not gone. The bond that forms is there, but not whole. @fig:hil-pass-drawn-with-dots shows the custom for drawing it: dots for the half bonds, square brackets around it all, and the sign ‡ outside. The brackets say: this is not a substance, do not look for it on a shelf.

::: figure fig:hil-pass-drawn-with-dots {fig=o1-07-pass-drawn-with-dots width=1}
How to draw a pass. Hydroxide takes the place of chloride in chloromethane. The half bonds are dotted, and the charge of −1 is shared by the two ends.
:::

Count the charge in the drawing. On the left there is −1, on the right there is −1, and so the pass must have −1 as well. It is only spread, about one half on the oxygen and one half on the chlorine. An arrow moves electrons, and it never makes or loses a charge. A drawing of a pass with another total than its valleys is wrong, whatever else is good in it.

## A valley between two passes {#sec:hil-between-two-passes}

The chapter of P2 on the clock had a reaction with two steps. @fig:hil-two-steps has one with a bromide.

::: figure fig:hil-two-steps {fig=o1-07-two-steps width=1}
Two steps: 2-bromo-2-methylpropane in water with ethanol. The first pass is 93 kJ/mol above the start (from the rate at 55 °C). A water molecule comes in at the second pass and loses a hydrogen ion afterwards. The depth of the valley is a guess of 5 to 9 kJ/mol from the lifetime of such ions, and it is drawn three times too large. The rest of the line is drawn, not measured.
:::

Here the bromide leaves first, and water comes later. Between the two passes there is an ion with a real floor under it: the cation $\ce{(CH3)3C+}$. All its bonds are whole. It is an [intermediate]{.idx}, which one step makes and a later step uses up (@def:fas-intermediate). You draw it like every other substance, without dots and without brackets.

Now look at how high this valley lies. It is almost at the level of the passes. Is that still a place where one can stay? The rule of the last section answers, because leaving a valley is also a reaction over a hill. The hill is the *depth* of the valley, measured up to its lower side.

::: example ex:hil-life-in-a-valley (How long does an intermediate live?)
We take @eq:hil-from-height-to-k at 25 °C. The mean life in a valley is $1/k$.

| Depth of the valley (kJ/mol) | Mean life at 25 °C |
|--:|:--|
| 0 | 0.16 ps: this is no valley |
| 5 | 1.2 ps |
| 10 | 9 ps |
| 22 (the twist of cyclohexane) | 1.2 ns |
| 50 | 93 µs |
| 100 | 15 hours |

A tertiary cation in a mixture of water and trifluoroethanol lives for about 1 to 7 ps; the methods do not agree better than that [@li2017]. Read backwards, its valley is between 5 and 9 kJ/mol deep.
:::

One to seven picoseconds are nothing for a hand, and something for a molecule. In 1 ps a C−H bond swings about ninety times. The bromide ion may drift away in this time, or it may still stand near the side that it left. That will matter in Chapter 8.

Depth is not a property of the cation by itself. It depends on who stands around it. In water there are lone pairs on all sides, and one of them takes the cation at once. Beside partners that hold their electrons back, the valley of the same cation becomes a deep one. @fig:hil-a-cation-in-a-crystal shows it there.

::: figure fig:hil-a-cation-in-a-crystal {fig=o1-07-a-cation-in-a-crystal width=1}
The ion that lives for picoseconds in water stands in a crystal. The three distances in 10⁻¹⁰ m and the three angles are measured [@kato2004]. The large ion beside it is drawn as a ball.
:::

In 2004 Tsuyoshi Kato and Christopher Reed in California did exactly this. The partner was a cage of boron atoms with one carbon atom, dressed with chlorine or bromine, that holds its electrons back like hardly any other ion. The salt is a colourless powder of small crystals, and it is "stable indefinitely if kept dry and free of nucleophiles" at room temperature [@kato2004]. Crystals grown at −30 °C showed the ion itself. The three C−C−C angles are 120.3°, 120.0° and 119.7°. Their sum is 360.0°, so the four carbon atoms lie in one plane. The title of the paper is "Putting *tert*-Butyl Cation in a Bottle".

Nobody will ever write such a paper about a transition state. @fig:hil-can-you-bottle-it puts the three cases side by side.

::: figure fig:hil-can-you-bottle-it {fig=o1-07-can-you-bottle-it width=1}
What can be known about a pass, a shallow valley and a deep valley.
:::

## Which step counts? {#sec:hil-which-step-counts}

A reaction with two steps has two hills. How long must one wait for the end? P2 has the answer for two doors, one narrow and one wide (@sec:fas-gate). The narrow one sets the pace (@fig:hil-slow-step-counts). But which hill is the narrow door here? The second hill of @fig:hil-two-steps starts high up. Do we count it from its own valley, or from the start?

::: figure fig:hil-slow-step-counts {fig=o1-07-slow-step-counts width=0.9}
A narrow and a wide door, one behind the other. Those who come through the first are gone through the second at once, and the room between them stays almost empty.
:::

::: derivation der:hil-heights-add (Both hills are counted from the start)
The start S goes to the intermediate I and back, and I goes on to the product P:
$$ \mathrm{S} \xrightarrow{k_1} \mathrm{I}, \qquad \mathrm{I} \xrightarrow{k_{-1}} \mathrm{S}, \qquad \mathrm{I} \xrightarrow{k_2} \mathrm{P}. $$
Let I be rare and short-lived. Then it does not pile up: as much of it is made as is used in each second,
$$ k_1[\mathrm{S}] = (k_{-1} + k_2)[\mathrm{I}]. $$
The product forms with the rate $k_2[\mathrm{I}]$. Put in $[\mathrm{I}]$ from the line above:
$$ \text{rate} = \frac{k_1 k_2}{k_{-1} + k_2}\,[\mathrm{S}] = k\,[\mathrm{S}], \qquad \frac{1}{k} = \frac{1}{k_1} + \frac{k_{-1}}{k_1 k_2}. $$
There are two waiting times, and they add. The first is that of the first pass. What is the second? Let I lie at the height $G_\mathrm{I}$ above S, and let the passes lie at $G_1$ and $G_2$ above S. Each of the three constants is the number of tries times $e^{-\text{height}/RT}$, with the heights $G_1$, $G_1 - G_\mathrm{I}$ and $G_2 - G_\mathrm{I}$. In $k_1k_2/k_{-1}$ the height is $G_1 + (G_2 - G_\mathrm{I}) - (G_1 - G_\mathrm{I}) = G_2$. The depth of the valley has dropped out. So
$$ \frac{1}{k} = \frac{1}{k(G_1)} + \frac{1}{k(G_2)}, $$ {#eq:hil-waits-add}
where $k(G)$ is the constant for one hill of the height $G$, *counted from the start*.
:::

::: lean der:hil-heights-add
**A computer checked this.** Lean checked @eq:hil-waits-add for two passes and a valley of any height. The height of the valley drops out. Two things went in as they are: the intermediate does not pile up, and all passes have the same number of tries. When the valley lies lower than the start, the first one does not hold, and the equation says nothing.
:::

The rule is short: count each pass from the start, and the highest one decides. It is right as long as the valleys on the way lie higher than the start, so that nothing piles up in them. With two passes at 93 and 87 kJ/mol the second adds $e^{-6/2.479}$, 9 percent, to the waiting time. With 93 and 70 it adds one part in ten thousand, and nobody would notice that there is a second pass at all.

::: example ex:hil-the-higher-pass (The small second hill)
A profile has these heights above the start: first pass 60, valley 45, second pass 85, end −30 kJ/mol. Which step counts?

Counted from their own valleys, the hills are 60 and $85 - 45 = 40$. It seems that the first step is the hard one. Counted from the start they are 60 and 85. The second pass is higher, and @eq:hil-waits-add gives the waits at 25 °C: 5.2 ms for the first pass and 2 minutes for the second. The second step counts.

What does a molecule do here? It gets into the valley at 45 again and again, and nearly always it falls back, since the way back is only 15 kJ/mol high and the way on is 40. Once in 24,000 times it goes on.
:::

So do not ask "which step has the higher hill of its own?". Ask "which pass is the highest place on the whole way?". In Chapter 8 the name SN1 will rest on this question. When the first pass is the highest, the partner that comes in the second step cannot make the reaction faster, however much of it you add.

## The ground beside the path {#sec:hil-landscape}

A line on paper leaves out nearly everything. The atoms of a molecule can move in many directions, and only one of them is "the progress". @fig:hil-landscape-two-valleys gives back one more. Two valleys lie between mountains, with a pass between them. The profile is the height along the lowest path.

::: figure fig:hil-landscape-two-valleys {fig=o1-07-landscape-two-valleys width=1 interactive=landscape-two-valleys}
Two valleys and a pass, computed from a formula. The red line is the lowest way between the valleys, and the profile is the height along it. Beside the pass the ground goes *up*.
:::

Turn it, and look at the pass from the side of a valley. Along the red line it is the highest point. Across the line it is the lowest one. That is what a pass is in the mountains too: the lowest place of the ridge and the highest place of the road. It also shows what "narrow" means in @sec:hil-two-heights. A pass between steep walls lets fewer molecules through than a wide saddle of the same height.

Now name the five points of @fig:hil-check-pass-or-valley.

::: figure fig:hil-check-pass-or-valley {fig=o1-07-check-pass-or-valley width=0.8}
A profile with five letters.
:::

::: check chk:passes-and-valleys
1. Which letters in @fig:hil-check-pass-or-valley are passes and which are valleys? Which one is an intermediate? Which step counts?
2. "The transition state lives only for a short time, so it is a short-lived intermediate." Mend the sentence.
3. An intermediate lies 12 kJ/mol below the lower of its two passes. How long does it live at 25 °C?
4. A drawing of a pass has the charges −1/2 on oxygen and −1/2 on chlorine. The start has hydroxide, −1, and a neutral molecule. Is the drawing possible? What if somebody writes −1 on each of the two?
:::

The first pass of @fig:hil-two-steps leads to a cation that lies high up. With other groups at its carbon atom, would it lie even higher?
