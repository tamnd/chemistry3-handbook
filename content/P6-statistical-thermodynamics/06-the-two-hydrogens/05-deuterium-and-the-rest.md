---
title: Deuterium and the rest
---

Is hydrogen the only molecule with two kinds? The argument with the sign holds for each molecule with two equal nuclei. So let us count for others.

## Two deuterons {#sec:oph-deuterium}

The nucleus of deuterium has a proton and a neutron. Its spin is one, and so it can stand in three ways: up, across and down. Particles with a whole spin have the other rule of Q1. *Exchange them, and the function keeps its sign.* Both parts of the argument change.

- *How many states of the spins?* Three times three makes nine. In three of them both spins stand alike, and these keep their sign. The other six form three pairs. Each pair gives one function with plus and one with minus. So six keep their sign, and three change it.
- *Which turn goes with which?* Now the product must be *plus*. The six go with even $J$, and the three go with odd $J$.

::: figure fig:oph-deuterium {fig=p6-06-deuterium-weights width=1}
The two ladders of $\ce{D2}$. Even $J$ have the weight six, and odd $J$ have the weight three. The common kind is ortho again, but now it is the one with even $J$.
:::

::: law law:oph-any-spin (Two equal nuclei) {lean="none: a count of pairs, done in the text"}
Two equal nuclei, each with the spin $I$, have $(2I+1)^2$ states. Of these $(I+1)(2I+1)$ keep their sign in an exchange, and $I(2I+1)$ change it. The two weights are to each other as
$$ (I+1) : I . $$ {#eq:oph-weights}
:::

For the proton with $I = \tfrac12$ this is three to one, and for the deuteron with $I = 1$ it is two to one.

::: example ex:oph-deuterium (Deuterium, warm and cold)
Deuterium has $\theta_\mathrm{r} = \qty{43.03}{K}$. At 25 °C both sums are 3.636, so one third is para, 33.33 %. At 20 K the even ladder gives $6\times1$. The odd one gives $3\times3\,\mathrm{e}^{-4.303} = 0.1218$. So $0.1218/6.1218 = 1.99$ % is para, and the table of 1948 has 1.998 [@woolley1948].

*Look back.* Cold hydrogen becomes all para, and cold deuterium becomes nearly all ortho. The names go with the number of the spins. The cold goes with $J = 0$.
:::

In deuterium only one third of the molecules sits on the wrong ladder, and the step is half as high. The change sets free 224 J for each mole at 20 K. This is a fifth of the heat in hydrogen.

HD has two *different* nuclei. An exchange is no symmetry there, and the sign has nothing to say. HD has one kind of molecule and all levels, and its heat has the hump that hydrogen should have had. Table 5 of the paper of 1948 gives 1.10 $R$ at 50 K [@woolley1948], as our sum does.

## Why nobody notices {#sec:oph-nobody-notices}

@fig:oph-who shows six molecules. Nitrogen, too, has two kinds. The nucleus of common nitrogen has the spin one, as the deuteron has, so its weights are six and three. Why does no book on gases warn you?

::: figure fig:oph-who {fig=p6-06-who-has-two-kinds width=1}
Six molecules: the spins of the equal nuclei, the weights, and what a thermometer and light see of them. The three isotopes in the last lines are the common ones.
:::

Because of $\theta_\mathrm{r}$. For nitrogen it is 2.86 K, and nitrogen is a gas only above 77 K. At 77 K the even and the odd sum are both 13.68. The two kinds take the same heat, one $R$, and their shares never change. Two gases that agree in each number are one gas for a thermometer. You would have to go below 15 K to see a difference, and there is no gas left. Hydrogen is the exception, because its two atoms are so light.

But *light* sees each level by itself, and it needs no cold. In the spectrum of nitrogen the lines of even $J$ are twice as strong as their neighbours. With the heavier $\ce{^{15}N}$ the spin is one half, and the strengths change to one and three. And common oxygen has the spin zero. Then $I/(I+1)$ is nothing, and *every second line is missing* [@wikipediarotspec2026]. In @fig:oph-lines you see all three.

::: figure fig:oph-lines {fig=p6-06-missing-lines width=1}
How the molecules are spread over the levels at 298 K, as computed: $\ce{^{14}N2}$, $\ce{^{15}N2}$ and $\ce{^{16}O2}$. Light finds this pattern in the strengths of the lines.
:::

In oxygen the odd levels are left and not the even ones. This is an exception to the rule of the plain cases. The two unpaired electrons of oxygen (@sec:stp-oxygen-spin) give a part that changes its sign, and so the turning has to change it, too.

::: figure fig:oph-hot {fig=p6-06-hot-limit-is-the-two width=1}
The even sum, the odd sum, and the mean with the weights one to three, against $T/\theta_\mathrm{r}$. Above $T = 3\,\theta_\mathrm{r}$ all three run beside $T/(2\,\theta_\mathrm{r})$. The heats need more: about $5\,\theta_\mathrm{r}$.
:::

@fig:oph-hot shows the bridge to Chapter 5 for all of them. From $3\,\theta_\mathrm{r}$ on the two sums differ by one percent or less. For a sum or a share you need no weights then. You divide by two, and you are done. Hydrogen reaches this at 256 K.

The *heat* takes longer, because it is made of slopes, and slopes show small differences. At $3\,\theta_\mathrm{r}$ para still takes 1.19 $R$ and ortho 0.81 $R$. The mixture takes 0.91 $R$, and "divide by two" says 1.00 $R$. At $5\,\theta_\mathrm{r}$ the two kinds differ by 0.01 $R$ only. For hydrogen this is 427 K. So in a warm room hydrogen has the shares of the hot limit, but its heat is still 0.96 $R$.

## Water, too {#sec:oph-water}

Water has two protons, and half a turn exchanges them. So there is ortho water and para water, three to one (@fig:oph-water).

::: figure fig:oph-water {fig=p6-06-water-too width=1}
A molecule of water. Half a turn about the dashed axis exchanges the two protons. The lowest level of ortho water lies 23.8 cm⁻¹ above that of para water.
:::

The step between the two lowest levels is 23.8 cm⁻¹, as the constants of @law:stp-water tell. This is 34 K. In warm steam nobody sees it in the heat. But the catalog of lines counts the spins, and its sum for water at 300 K is 178.1 [@jplwater2026]. Our formula gives 43.5 without them. The ratio is 4.09, for four states of the spins and a small rest from the stretching.

Do the two waters differ for a chemist? In 2018 a group in Basel parted a beam of cold water molecules into the two kinds and let each react with the ion $\ce{N2H+}$. Para water reacted faster, by about one quarter [@kilaj2018]. The atoms are the same, the bonds are the same, and the difference is a sign.
