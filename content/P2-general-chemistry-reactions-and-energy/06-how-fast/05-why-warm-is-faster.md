---
title: Why warm is faster
---

From 25 to 35 °C the rate constant of $\ce{N2O5}$ grows from $3.383 \times 10^{-5}$ to $13.47 \times 10^{-5}$ per second. That is four times as much, for ten degrees. Why?

Most people answer: warm molecules move faster, so they meet more often. That is true. Is it enough? Take a guess: how much faster do the molecules of a gas move at 35 °C than at 25 °C? Is it 4 times, 40 percent, or 2 percent?

::: example ex:fas-speed-is-not-enough (Ten degrees of speed)
The mean speed of the molecules of a gas grows as the square root of the absolute temperature (volume P1, Chapter 13). From 25 to 35 °C it grows by the factor
$$ \sqrt{\frac{\qty{308.15}{K}}{\qty{298.15}{K}}} = \qty{1.017}{}. $$
That is 1.7 percent. At the same density, the molecules also meet 1.7 percent more often.
:::

So the reaction grows by 300 percent and the meetings by 2 percent. The usual answer is off by more than a hundred times. Something else must change.

## Most meetings do nothing {#sec:fas-rare-meetings}

How often does a molecule in a gas meet another one? For $\ce{N2O5}$ at 1 bar and 25 °C the gas model gives about five billion meetings in each second. (The model needs the diameter of the molecule. We take 0.45 nm.) If each meeting led to a reaction, most of the gas would be gone in a billionth of a second. But half of it is still there after hours.

So nearly all meetings do nothing. The molecules bounce apart as they were. The question is not how often they meet. It is which meetings count.

## A meeting must bring energy {#sec:fas-energy-of-a-meeting}

When two molecules come close, their electrons repel each other. To form a new bond, the atoms must come closer still, and an old bond has to stretch before it breaks. All this costs energy, and the only energy that a meeting brings is that of the motion.

Not all of the motion helps. Two balls that hit head-on press hard against each other. Two balls that graze each other hardly press at all, no matter how fast they fly. What counts is the part of the motion along the line that joins the two centres. In @fig:fas-two-molecules-meet you see four meetings. The second one is fast, but it hits at a bad angle, and the balls bounce.

::: figure fig:fas-two-molecules-meet {fig=p2-06-two-molecules-meet width=1 interactive=two-molecules-meet}
A drawing of a model with hard balls. Only the part of the energy along the line of centres counts, and it must be 50 kJ/mol or more here.
:::

This gives a simple model of a reaction between A and B.

::: model mod:fas-collision (Collisions that count) {lean="none: a picture of a gas, tested by the simulation and not proved"}
- The molecules of A and B are hard balls in a gas. They fly on straight lines between their meetings.
- The gas has one temperature, and the reaction does not disturb it.
- When an A meets a B, they react if the energy of their motion along the line of centres is $E_\mathrm{a}$ or more. If it is less, they bounce apart.

The smallest energy that is enough, $E_\mathrm{a}$, is the **activation energy**. We give it for one mole of meetings, in kJ/mol.
:::

The model does not contain a rate law. It speaks of single balls. What does a whole crowd of them do?

::: simulation sim:fas-collide (A crowd of discs) {sim=collide}
The program puts 1,000 discs of A and 1,000 of B in a flat box and lets them fly. It has only the laws of motion and the rule of @mod:fas-collision. It counts the reactions in each picosecond, for different numbers of A and of B.

The counts follow the law $r = k\,[\mathrm{A}]^a\,[\mathrm{B}]^b$ with $a = 1.006 \pm 0.019$ and $b = 0.992 \pm 0.019$. The orders are one and one. Nobody told the program so.
:::

You can see the reason in @fig:fas-collide. Put in twice as many A, and each B meets an A twice as often. The rate doubles. Put in twice as many of both, and there are four times as many meetings. A rate law is what a count of meetings looks like from far away.

::: figure fig:fas-collide {fig=p2-06-collide width=1 interactive=collide-crowd}
A gas made up for this figure: 25 A and 25 B in a box of 8 nm at 400 K, with an activation energy of 10 kJ/mol. After 40 ps 18 A are left, after 200 ps 10. A ball that leaves on one side comes in on the other.
:::

## How many meetings count? {#sec:fas-fraction-above}

The molecules of a gas do not all have the same energy, and neither do the meetings. Most meetings are weak, some are stronger, and a few are violent. The theory of gases says how they are spread. We take its result here without a proof. Let $E$ be the energy along the line of centres, for one mole of meetings. The share of the meetings with an energy between $E$ and $E + \mathrm{d}E$ is
$$ \frac{1}{RT}\,e^{-E/RT}\,\mathrm{d}E. $$ {#eq:fas-energy-of-meetings}

The mean energy is $RT$, which is \qty{2.48}{kJ/mol} at 25 °C. An activation energy of 50 kJ/mol is twenty times as much. How many meetings have it?

::: derivation der:fas-fraction-above (The part of the meetings that count)
Add up the shares of all energies from $E_\mathrm{a}$ on:
$$ \int_{E_\mathrm{a}}^{\infty} \frac{1}{RT}\,e^{-E/RT}\,\mathrm{d}E = \left[-e^{-E/RT}\right]_{E_\mathrm{a}}^{\infty} = e^{-E_\mathrm{a}/RT}. $$
At the upper end the exponential is zero. So the part of the meetings with the energy $E_\mathrm{a}$ or more is
$$ f = e^{-E_\mathrm{a}/RT}. $$ {#eq:fas-fraction-above}
For $E_\mathrm{a} = 0$ it is 1: all the meetings count.
:::

::: lean der:fas-fraction-above
**A computer checked this.** Lean checked the integral, for each temperature above zero and each $E_\mathrm{a}$. The shares of the energies went in as they are, $\frac{1}{RT}\,e^{-E/RT}$. That molecules in a gas share their energy in this way is a piece of physics, and Lean did not check it.
:::

::: example ex:fas-nine-in-five-billion (Nine meetings out of five billion)
Take $E_\mathrm{a} = \qty{50}{kJ/mol}$. At 25 °C the part that counts is
$$ \exp\left(-\frac{\qty{50e3}{J/mol}}{\const[4]{R} \times \qty{298.15}{K}}\right) = \qty{1.74e-9}{}. $$
Of five billion meetings in a second, about nine are strong enough. At 35 °C it is
$$ \exp\left(-\frac{\qty{50e3}{J/mol}}{\const[4]{R} \times \qty{308.15}{K}}\right) = \qty{3.35e-9}{}, $$
and that makes about 17 of them.
:::

Nine become seventeen, as @fig:fas-rare-meetings shows. The number of all meetings has hardly changed, but the number of those that count has nearly doubled. This is the answer to the question of the section. Warmth does not make many more meetings. It makes many more of the rare, strong ones.

::: figure fig:fas-rare-meetings {fig=p2-06-rare-meetings width=0.8}
One $\ce{N2O5}$ molecule in its gas at 1 bar. It meets about 5 × 10⁹ others in a second, by the kinetic theory with an assumed diameter of 0.45 nm. Nine of these meetings have 50 kJ/mol or more at 25 °C, and 17 at 35 °C.
:::

Why does a small change in temperature have such a large effect out there? Look at @fig:fas-energy-distribution. Where most meetings are, the two curves lie on each other. The further out you go, the more they differ. At $E = RT$ ten degrees change little. At twenty times $RT$ they double what is left. The higher the activation energy, the further out the meetings are that count, and the more a reaction gains from warmth.

::: figure fig:fas-energy-distribution {fig=p2-06-energy-distribution width=1}
The energy of the meetings along the line of centres, for hard balls. Ten degrees hardly change the curve. Beyond 50 kJ/mol they double what is left, and one sees it only when the tail is drawn 10¹⁰ times larger.
:::

A common picture says that in a warm gas all molecules have more energy than in a cold one. The figure shows that this is wrong. A cold gas also has some violent meetings, and a warm gas is full of weak ones.

## What the model leaves out {#sec:fas-what-the-model-leaves-out}

Molecules are not balls, and the model fails in at least three ways.

- **Shape.** A molecule has a front and a back. Nitrogen monoxide reacts with ozone more easily when its nitrogen is in front, as in @fig:fas-right-and-wrong-way. So even a strong meeting can fail because the molecule hits with the wrong side. The real number of reactions is then smaller than the model says, for some reactions by a large factor.
- **Water.** In the clock the particles are not in a gas. They push their way through water, and two of them that meet stay together for a while and hit many times. The factor $e^{-E_\mathrm{a}/RT}$ is still there, but our count of the meetings is not.
- **A molecule that falls apart.** $\ce{N2O5}$ has the order one, so its rate does not count meetings of pairs. Its energy still comes from meetings: they shake the molecule, and later a bond breaks. How this gives the order one was a puzzle in 1921, and volume P4 solves it.

::: figure fig:fas-right-and-wrong-way {fig=p2-06-right-and-wrong-way width=1}
NO reacts with ozone more easily with its nitrogen in front. A drawing: in an experiment on the part of the reaction that gives light, both sides react, the side of nitrogen more often [@vandenende1980].
:::

::: check chk:why-warm-is-faster
1. Do all the meetings in a gas at 35 °C bring more energy than all those at 25 °C?
2. Which of the two does a rise in temperature change more: the number of meetings, or the part of them that counts?
3. You press the gas together, so that the concentrations of A and of B both double. The temperature stays. By what factor does the rate change in the model? Does $e^{-E_\mathrm{a}/RT}$ change?
4. Two reactions have the activation energies 40 and 80 kJ/mol. Which one gains more when it gets warmer?
:::

If this picture is right, it makes a prediction. The part that counts is $e^{-E_\mathrm{a}/RT}$, so the logarithm of a rate constant, drawn against $1/T$, should be a straight line. Six constants from 1921 are waiting for the test.
