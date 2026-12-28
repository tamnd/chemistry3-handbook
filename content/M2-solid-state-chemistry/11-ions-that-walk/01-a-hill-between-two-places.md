---
title: A hill between two places
---

Think of a sodium ion in salt. Six chloride ions hold it from six sides. It is never at rest, for it swings about its place more than a million million times in a second. Can it leave?

## No ion flies through {#sec:hop-no-flight}

In a perfect crystal it cannot. All sodium places around it are full, and no ion takes the place of another one for free. But a real crystal has some empty places (@def:vac-vacancy). Suppose that one of them is right beside our ion. Now there is somewhere to go.

The way is short, only 399 pm, and still it is hard. Two chloride ions stand close on both sides of the straight line. In truth the ion makes a small bow, and goes through a triangle of three chloride ions into one of the small holes of the packing (@sec:hol-all-small). From there it goes through a second triangle into the empty place.

Look at the triangle from the front (@fig:hop-window). A chloride ion and a sodium ion are 282 pm apart in the crystal, from middle to middle. In the middle of the triangle there is room for only 230 pm. So the ion has to push the three chloride ions apart. This costs energy, and the energy must come from heat.

::: figure fig:hop-window {fig=m2-11-hill-and-window width=1}
Left, an ion, a narrow way and an empty place, with the energy below. Right, the narrowest point of the way in salt. The dashed ring is a sodium ion in its true size.
:::

So there is a hill between two valleys. The valleys are the two places, and the top of the hill is the window. For an empty sodium place in salt the hill is 0.80 eV high, or 77.2 kJ/mol [@dreyfus1962].

::: definition def:hop-hopping (Hopping of ions) {lean="none: a definition, with nothing to prove"}
The **hopping of ions** is their way through a solid. An ion swings on its place for a long time. Now and then it gets enough energy from the heat, goes over the hill to a neighbouring place that is free, and stays there. The energy from the valley to the top of the hill is $E_\mathrm{m}$, the energy of motion.
:::

Two words need care. *The ion hops*, and *the empty place hops* mean the same event. When the ion goes to the right, the empty place goes to the left. We shall mostly follow the empty place, because it can move again at once, while the ion has to wait for the next empty place.

## Many tries, few hops {#sec:hop-tries}

How often does it work? Take each swing towards the window as one try. A typical number is $10^{13}$ tries in a second [@good2011]. Most of them fail. The part that has enough energy is the Boltzmann factor of the hill (@eq:bol-factor). So the number of hops in one second is
$$ \Gamma = \nu_0\,\mathrm{e}^{-E_\mathrm{m}/k_\mathrm{B}T} , $$ {#eq:hop-rate}
where $\nu_0$ is the number of tries in one second. You know this form. It is the law of Arrhenius (@eq:fas-arrhenius) for a reaction in which nothing changes but the place.

::: example ex:hop-hops (A hill of 0.80 eV)
*With $10^{13}$ tries in a second, how often does an empty place in salt hop at 300 K, and how often at 1000 K?*

*The energy of heat.* $k_\mathrm{B}T$ is 0.02585 eV at 300 K and 0.08617 eV at 1000 K.

*The exponent.* $0.80/0.02585 = 30.95$, and $0.80/0.08617 = 9.284$.

*The hops.*
$$ \begin{aligned} \Gamma(\qty{300}{K}) &= 10^{13} \times \mathrm{e}^{-\qty{30.95}{}} = \qty{0.36}{s^{-1}} , \\ \Gamma(\qty{1000}{K}) &= 10^{13} \times \mathrm{e}^{-\qty{9.284}{}} = \qty{9.3e8}{s^{-1}} . \end{aligned} $$

So there is one hop in about three seconds in the cold, and nearly a thousand million hops in one second in the heat.

*Look back.* The temperature became 3.3 times higher, and the hops became 2.5 thousand million times more. An exponent does this. And even at 1000 K only one try in 11,000 is a hop. The ion spends nearly all its time at home.
:::

::: figure fig:hop-tries {fig=m2-11-tries-and-hops width=1 interactive=tries-and-hops}
The hill of salt beside the energy $k_\mathrm{B}T$, drawn on the same scale. In the moving figure you choose the hill and the temperature.
:::

Try other hills in the moving figure, or look at @fig:hop-hills. At 300 K a hill of 0.10 eV lets an ion hop $2 \times 10^{11}$ times in a second. With 1.2 eV it hops once in five months. One solid lets its ions run, and the other one holds them for good. Between the two there is only a factor of twelve in a small number.

::: figure fig:hop-hills {fig=m2-11-hops-against-temperature width=1}
Hops in one second for four hills. The axis below goes in steps of $1/T$, so that each hill gives a straight line. All lines come from the number of tries at the far left.
:::

## Find the hill from two rates {#sec:hop-find-hill}

Nobody sees a hill. But one can measure rates at two temperatures, and divide them. Then the number of tries falls out, and what stays is
$$ E_\mathrm{m} = \frac{k_\mathrm{B}\ln(\Gamma_2/\Gamma_1)}{1/T_1 - 1/T_2} . $$ {#eq:hop-two-rates}
This is the two-point form that you know from reactions (@eq:fas-arrhenius-two-point), with $k_\mathrm{B}$ in place of $R$ because we count for one ion and not for a mole.

Here is a rule for the head. At 300 K each 0.060 eV more makes the hops ten times rarer. At 1000 K it needs 0.198 eV for this. So small differences between hills matter most when it is cold.

::: figure fig:hop-check-hill {fig=m2-11-check-which-hill width=0.8}
Hops in one second for two ions in two solids.
:::

::: check chk:hop-which-hill
1. Which line in @fig:hop-check-hill belongs to the higher hill?
2. How high is the hill of A? Read the ends of the line and use @eq:hop-two-rates.
3. Will the two lines meet somewhere at a high temperature? What would this say about the tries?
4. A friend says "at 300 K the ion has no energy for the hill, so it never hops". What do you answer?
:::
