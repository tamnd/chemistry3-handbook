---
title: How far can it go?
---

Forget the catalyst for a moment, and forget the time. Think of the gas in a strong box, so long at rest that nothing changes any more. How much of it is ammonia? The answer needs no plant and no box. It needs one law and a table.

## The most that is possible {#sec:hab-how-far}

::: law law:hab-equilibrium (Ammonia at rest) {lean="none: the law of mass action for ideal gases, written with shares"}
In a gas at rest the shares $y$ of nitrogen, hydrogen and ammonia fit to the temperature and to the total pressure $p$:
$$ K = \frac{y_{\mathrm{NH_3}}}{y_{\mathrm{N_2}}^{1/2}\; y_{\mathrm{H_2}}^{3/2}} \cdot \frac{p^\circ}{p} , \qquad p^\circ = \qty{1}{bar} . $$ {#eq:hab-law}
$K$ belongs to the equation for *one* mole of ammonia, @eq:hab-synthesis. The gases are taken as ideal.
:::

Look at the last factor. $K$ does not change when you press. So if $p$ gets larger, the first fraction must get larger too, and that means more ammonia. *Pressure helps ammonia.* In @sec:rfm-left it harmed the reforming, because there the molecules became more. Here they become fewer.

A warning about $K$. Many books write $\ce{N2 + 3 H2 <=> 2 NH3}$, with two moles. Their constant is the square of ours. Neither is wrong. But a constant without its equation is half a number (@sec:far-cold-far).

Three unknown shares are two too many. A plant takes three parts of hydrogen and one part of nitrogen, and this helps.

::: derivation der:hab-one-unknown (One unknown is enough)
Call the share of ammonia $y$. The rest, $1-y$, is still one part of nitrogen and three parts of hydrogen, for the reaction takes them in just this ratio. So
$$ y_{\mathrm{N_2}} = \tfrac14 (1-y) , \qquad y_{\mathrm{H_2}} = \tfrac34 (1-y) . $$
Put both into @eq:hab-law. The bottom becomes
$$ \left(\tfrac14\right)^{1/2} \left(\tfrac34\right)^{3/2} (1-y)^2 = \frac{\sqrt{27}}{16}\,(1-y)^2 , $$
because $\tfrac12 \times \tfrac34 \times \tfrac12\sqrt3 = \tfrac{3}{16}\sqrt 3$. Bring the factors to the other side:
$$ \frac{y}{(1-y)^2} = c , \qquad c = \qty{0.3248}{}\,K\,\frac{p}{p^\circ} . $$ {#eq:hab-share}
This is a quadratic equation, and only one of its two solutions lies between 0 and 1:
$$ y = \frac{2c + 1 - \sqrt{4c + 1}}{2c} . $$ {#eq:hab-share-solved}
:::

Temperature and pressure stand together in the one number $c$. When $K$ falls to a tenth, ten times the pressure brings the same ammonia back. That is the whole bargain of Haber's idea.

Now for $K$. You know a way from two numbers of a table. How good is it here?

::: example ex:hab-one-point (One point of the curve) {assume="constant-Cp"}
*The question.* How much ammonia is possible at 400 °C and 100 atm?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*The rough way.* Take $\Delta H^\circ = -46{,}110$ J/mol and $\Delta S^\circ = -99.4$ J/(K mol) as fixed. At $T = 673.15$ K
<!-- chb:allow N006 the rough way with fixed heat and entropy, the better way follows below -->
$$ \ln K = \frac{\qty{46110}{}}{\qty{8.314}{} \times \qty{673.15}{}} - \frac{\qty{99.4}{}}{\qty{8.314}{}} = \qty{8.24}{} - \qty{11.96}{} = -\qty{3.72}{} , \qquad K = \qty{0.024}{} . $$

*A better way.* Ammonia takes up less heat than the gases it is made from: $\Delta C_p^\circ = -22.7$ J/(K mol) [@wagman1968]. The bend of @eq:rfm-bend adds
$$ \frac{-\qty{22.7}{}}{\qty{8.314}{}}\left(\ln\frac{\qty{673.15}{}}{\qty{298.15}{}} - 1 + \frac{\qty{298.15}{}}{\qty{673.15}{}}\right) = -\qty{2.73}{} \times \qty{0.257}{} = -\qty{0.70}{} . $$
<!-- chb:allow N006 from the rounded entropy -99.4; the table gives -99.38 -->
So $\ln K = -4.42$ and $K = 0.0121$. That is *half* of the rough number.

*The share.* 100 atm are 101.3 bar, and $c = 0.3248 \times 0.0121 \times 101.3 = 0.398$. With @eq:hab-share-solved
$$ y = \frac{\qty{1.796}{} - \sqrt{\qty{2.592}{}}}{\qty{0.796}{}} = \qty{0.233}{} . $$
So 23.3 percent. With the rough $K$ it would be 34.5.

*Look back.* Put 0.233 back into the left side: $0.233/0.767^2 = 0.396$. It fits. In this chapter all curves for the equilibrium use the better way, with a fixed $\Delta C_p^\circ$.
:::

::: figure fig:hab-against-temperature {fig=t4-04-ammonia-against-temperature width=1 interactive=hab-move-the-pressure}
The curves are computed, and the dots were measured in 1923. In the moving version you set the temperature and the pressure and read the share.
:::

@fig:hab-against-temperature shows the result. Each curve falls to the right: *heat gives less ammonia, at every pressure.* And each higher pressure gives a higher curve. If you look only at this picture, you will build a cold plant with a high pressure.

## The table of 1923 {#sec:hab-table-1923}

Is this right? Somebody has looked. In 1923 Larson and Dodge led the gas over a catalyst, more and more slowly, until the share of ammonia did not change any more. Then they came from the other side, with too much ammonia at the beginning. Where both ways met, there was the equilibrium [@larson1923].

| At 400 °C | 10 atm | 30 atm | 50 atm | 100 atm |
| --- | ---: | ---: | ---: | ---: |
| measured, percent | 3.85 | 10.09 | 15.11 | 24.91 |
| computed, percent | 3.68 | 9.71 | 14.51 | 23.34 |
| measured divided by computed | 1.05 | 1.04 | 1.04 | 1.07 |

From three numbers for 25 °C you have come to 400 °C and 100 atm, and you miss by 4 to 7 percent of the value. That is a triumph. But all four numbers are *above* the computed ones, and in @fig:hab-against-temperature every dot from 375 °C on lies above its curve. (The two at 10 atm on the far left, at 325 and 350 °C, lie a hair below it.) A fault that always goes to the same side is no bad luck. It has a reason, and it is worth a search.

::: figure fig:hab-ideal-and-measured {fig=t4-04-ideal-and-measured width=1}
The measured share divided by the computed one. If the sum were perfect, all dots would lie on the lowest line.
:::

@fig:hab-ideal-and-measured shows two things at once. The hotter lines lie higher, and that is already so at 10 atm, where a gas is still nearly ideal. So this part of the fault is in $K$. We took $\Delta C_p^\circ$ as fixed, and it is not. When a program follows the heat capacities up to 500 °C [@nistheats2026], this part nearly goes away. It even goes a little too far at 10 atm, 4.06 percent in place of 3.85. A fault of 0.4 kJ in the heat of ammonia is enough for that, and tables of heat are not better than this (@sec:sqz-turned).

And all lines rise to the right, most of all towards 100 atm. The pressure has something to do with it that is not in our law.

## A crowd {#sec:hab-crowd}

What did we leave out? We said "ideal". In an ideal gas a molecule has no size, and it does not feel the others. At 1 bar that is nearly true. At 200 bar there are two hundred times as many molecules in the same room.

::: figure fig:hab-crowd {fig=t4-04-molecules-in-a-crowd width=1}
The same box at a low and at a high pressure. The dotted lines are the pull between neighbours, drawn as an idea.
:::

Then two things count (@fig:hab-crowd). Molecules need room, and they are in each other's way. And they pull at each other (@mod:gas-van-der-waals). Hydrogen and nitrogen pull only weakly, so for them the crowd is mostly a nuisance. Ammonia pulls strongly, and this makes up for the lack of room. So in a crowd ammonia stands better than our law thinks, and there is more of it.

Volume P3 turns this into a number for each gas and corrects the law with it (@sec:sqz-phi-three). At 450 °C and 100 atm the correction raises the share by about 4 percent of its value. In a plant with 300 bar it is more, and an engineer has to compute it. For us the simple law is good enough. We want to see *why* a plant looks as it does, and the sides of the picture do not change their places.

::: figure fig:hab-check-point {fig=t4-04-check-read-a-point width=1}
For @chk:hab-how-far. Three temperatures: 400, 450 and 500 °C. Which curve is which?
:::

::: check chk:hab-how-far
1. Give each curve in @fig:hab-check-point its temperature. How much ammonia does the middle one allow at 200 bar?
2. A gas at 300 °C and 20 bar and another one at 450 °C and 200 bar have nearly the same share of ammonia. Which number of @eq:hab-share is the same in both?
3. At 500 °C and 10 atm, 1.20 percent were measured, and our curve gives 1.07. Is this fault due to the crowd? How do you know?
4. A book gives $K = 1.5 \times 10^{-4}$ at 400 °C, and we give 0.0121. Which equation does the book use?
:::
