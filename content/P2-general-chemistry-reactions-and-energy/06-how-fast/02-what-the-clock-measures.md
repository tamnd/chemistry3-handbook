---
title: What the clock measures
---

Why does nothing happen for two minutes, and then everything at once? You voted. Here is a hint, and you will see it in the first cup of @lab:fas-clock, with gloves and safety glasses on. Iodine in water is brown. When it meets water with vitamin C, the brown is gone in a moment. The first cup of the clock was made in this way, so it was clear before you began.

So vitamin C takes iodine away, and it does so fast. That speaks for the third answer. A reaction runs from the first second and makes iodine, and the vitamin C undoes its work. The glass stays clear while there is vitamin C to do it. Then the iodine stays, and iodine with starch is blue.

## Two reactions in one glass {#sec:fas-two-reactions}

The first reaction is slow. Hydrogen peroxide turns iodide into iodine.

::: reaction rxn:fas-slow-step (The slow step of the clock)
$$
\ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O}
$$
:::

The second one is fast. Vitamin C turns each iodine molecule back into two iodide ions.

::: reaction rxn:fas-fast-step (The fast step of the clock)
$$
\ce{I2 + C6H8O6 -> 2I- + 2H+ + C6H6O6}
$$
:::

Vitamin C, also called ascorbic acid, is $\ce{C6H8O6}$. In the fast step it loses two hydrogen atoms, one from each of the two marked OH groups in @fig:fas-two-reactions. What is left is dehydroascorbic acid, $\ce{C6H6O6}$. It does nothing more in this glass.

::: figure fig:fas-two-reactions {fig=p2-06-two-reactions width=1}
The two reactions of the clock. The fast step takes two hydrogen atoms from the vitamin C, at the marked places. The iodide that the slow step uses comes back.
:::

Now add the two equations. Iodide, iodine and $\ce{H+}$ stand on both sides and drop out:
$$ \ce{H2O2 + C6H8O6 -> 2H2O + C6H6O6} $$

During the wait, the glass turns peroxide and vitamin C into water and dehydroascorbic acid. No colour shows it. The iodide comes and goes and is not used up. @fig:fas-three-views-clock puts the three views side by side: what you see, what the particles do, and what the symbols say.

::: figure fig:fas-three-views-clock {fig=p2-06-three-views-clock width=1}
The clock before and after the switch. A drawing: the particles are not to scale, and the water, the peroxide and the acid are left out.
:::

There is an everyday picture for this, in @fig:fas-tap-and-sponge. A tap drips on a dry sponge. The table stays dry as long as the sponge takes up the water. Then a puddle appears, all at once. The tap dripped at the same speed the whole time.

::: figure fig:fas-tap-and-sponge {fig=p2-06-tap-and-sponge width=1}
A tap, a sponge, a puddle, and the three places where this picture is wrong. A drawing.
:::

## The wait has a formula {#sec:fas-switching-time}

The picture says more than "wait". If you know how much the sponge holds, and how long it lasts, you know how fast the tap drips. Let us do this for the glass. First we list what we assume.

::: model mod:fas-clock (The iodine clock)
- Two reactions run, @rxn:fas-slow-step and @rxn:fas-fast-step, and no other one counts.
- The peroxide and the acid are in large excess, so their concentrations hardly change.
- The fast step is much faster than the slow one. It takes an iodine molecule as soon as there is one.
- The temperature is constant, and the liquid is well mixed.
:::

Each line can fail. A small amount of peroxide, a glass that cools, or a glass that nobody stirred breaks the model. The last line is why you swirl, and why a wait of a few seconds is a bad measurement.

One more word about names. The iodine solution holds iodide and also iodine molecules. Vitamin C turns those into iodide at once. So we count all the iodine atoms, and call their concentration $m_0$. During the wait nearly all of them are iodide, and we say "the iodide $m_0$".

::: derivation der:fas-switching-time (The time of the switch)
Let $c$ be the concentration of vitamin C and $b$ that of iodine molecules. At the start they are $c_0$ and $b_0$, with $b_0$ smaller than $c_0$. The slow step has the rate $r$, the fast step the rate $r_\mathrm{f}$.

The slow step makes iodine, the fast step uses it, and with each iodine molecule one vitamin C goes:
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = r - r_\mathrm{f}, \qquad \frac{\mathrm{d}c}{\mathrm{d}t} = -r_\mathrm{f}. $$
We do not know $r_\mathrm{f}$. Subtract, and it is gone:
$$ \frac{\mathrm{d}(c - b)}{\mathrm{d}t} = -r. $$

Is $r$ constant? The slow step uses iodide, and each iodine molecule holds two iodine atoms, so the iodide is $m_0 - 2b$. While vitamin C is left, the fast step keeps $b$ close to zero. The iodide then stays at $m_0$. The peroxide and the acid hardly change. So $r$ keeps its value, and
$$ c - b = c_0 - b_0 - r\,t. $$
The glass switches when the vitamin C is used up, so that $c - b$ gets to zero. This happens at the time
$$ t_\mathrm{s} = \frac{c_0 - b_0}{r}. $$ {#eq:fas-switching-time}
The unit is (mol/L) divided by mol/(L s), which is s.
:::

::: lean der:fas-switching-time
**A computer checked this.** The derivation says that the iodine stays "close to zero". Lean took a number in its place: until the switch, $b$ is never above some value $\beta$. For the slow step it took the rate $k_0\,(m_0 - 2b)^2$, so $r = k_0 m_0^2$ when there is no iodine. The square is the order two of [@kerr2019], and @sec:how-an-order-is-found puts it to the test. Then the glass does not switch before the time of @eq:fas-switching-time, and not later than this time multiplied by $m_0^2/(m_0 - 2\beta)^2$. If $\beta$ is one percent of $m_0$, that is 4 percent. Lean did not check that the iodine stays so scarce. That is what the fast step has to do.
:::

Look at what the formula says. The wait is an amount divided by a rate. How fast the fast step is does not matter, as long as it is fast. And the vitamin C falls on a straight line, not on a curve like that of $\ce{N2O5}$. Its loss is set by the slow step, and the slow step does not notice how much vitamin C there is.

@fig:fas-curves-of-the-clock shows the whole course from a computer. The program solves the equations for both steps, without the shortcut "$b$ is close to zero". It needs to know how $r$ depends on the iodide, which is the question of the next section. Before the switch the line is straight, and the iodide keeps its value. After it, the iodine stays and the iodide falls.

::: figure fig:fas-curves-of-the-clock {fig=p2-06-curves-of-the-clock width=1}
The clock by calculation, with the model of [@kerr2019] for their third mixture. Until the switch the vitamin C falls on a straight line and the iodide keeps its value. We set the fast step 10,000 times faster than the slow one. That number is a choice, and it moves the switch by less than one percent.
:::

## The clock is a rate meter {#sec:fas-rate-meter}

Turn @eq:fas-switching-time around: $r = (c_0 - b_0)/t_\mathrm{s}$. You pour in a known amount of vitamin C and you read a time. You get the rate of a reaction that you never see. @fig:fas-the-clock-is-a-rate-meter shows it as a picture: the slope is the rate.

::: figure fig:fas-the-clock-is-a-rate-meter {fig=p2-06-the-clock-is-a-rate-meter width=0.8}
A known amount and a time give a rate. The third mixture of [@kerr2019] has 3.263 mmol/L of vitamin C and turns blue after 119.6 s, the mean of two times. The straight line is the model. The vitamin C on the way was not measured.
:::

::: example ex:fas-rate-of-the-clock (The rate behind the wait)
The third mixture of 2019 has $c_0 = \qty{3.263e-3}{mol/L}$ of vitamin C and needs $t_\mathrm{s} = \qty{119.6}{s}$ [@kerr2019, Table 1]. How fast does the slow step make iodine?

Leave the iodine molecules at the start out, as the authors do when they draw their line. Then
$$ r = \frac{c_0}{t_\mathrm{s}} = \qty{2.73e-5}{mol/(L s)}. $$

How much of the peroxide does this use? The authors take 15 mL of 3 percent peroxide in 145 mL. With 30 g in a litre and 34.01 g/mol this is \qty{0.091}{mol/L}. The slow step takes one peroxide for each vitamin C, so it uses $\qty{3.263e-3}{mol/L} / \qty{0.091}{mol/L} = \qty{0.036}{}$ of it, less than 4 percent. "Large excess" is a fair name here.
:::

This is about twice the rate of the gas in @ex:fas-two-averages, although one reaction runs in a glass on a table and the other in a sealed vessel at 55 °C.

## Why so sudden? {#sec:fas-why-so-sudden}

The slow step makes iodine at the same speed before and after the switch. Then why does the glass not turn blue slowly?

Starch needs only a trace of iodine to turn blue. We take \qty{2e-5}{mol/L} as a round number for what the eye sees. The slow step makes $\qty{2.73e-5}{mol/L}$ in each second. So it passes this line within one second after the vitamin C ends, as in @fig:fas-why-so-sudden. Even if your eye needs ten times as much, the change takes only seconds, after a wait of two minutes.

::: figure fig:fas-why-so-sudden {fig=p2-06-why-so-sudden width=0.8}
The last seconds, calculated with the model of [@kerr2019]. The vertical axis is logarithmic. The iodine passes the line 0.7 s after the vitamin C ends. The line, 20 µmol/L, is a round number for what the eye sees with starch.
:::

What about the second answer of the vote, that the blue forms slowly from the first second and we see it late? Mix the glass without vitamin C, and it is blue at once. So the blue itself does not need two minutes, and a slowly growing blue would show long before the end.

And the first answer, that the liquids need time before they start? A liquid that is only slow to start has no reason to wait longer when you add vitamin C. The model has one: @eq:fas-switching-time says that twice the vitamin C needs twice the time. That is a prediction, and somebody has done the experiment.

::: check chk:what-the-clock-measures
1. You forget the vitamin C, and the iodine solution holds only iodide. What do you see when you pour the peroxide and the starch in?
2. Which substance is used and made at the same rate during the wait?
3. Does the wait end because the peroxide is gone?
4. A glass with 0.0020 mol/L of vitamin C, and no iodine molecules at the start, switches after 80 s. What is the rate of the slow step? When does the same glass switch with half the vitamin C?
:::

So the clock turns a time into a rate. Now you can ask it a question: twice as much iodide, how much faster?
