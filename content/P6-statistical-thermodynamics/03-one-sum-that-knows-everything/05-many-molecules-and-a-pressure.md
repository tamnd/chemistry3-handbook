---
title: Many molecules, and a pressure
---

One molecule has $q$. A sample has $Q$. How do you get from one to the other? And where in all this is the pressure?

## Two molecules with names {#sec:prt-two-molecules}

Begin with two molecules at fixed places, A and B. Each has two states with the factors 1 and $a$. @fig:prt-squares has all states of the pair in a table.

::: figure fig:prt-squares {fig=p6-03-squares-with-names width=1}
Two molecules at fixed places, each with two states. The states of A stand along one side, those of B along the other. Each field is a state of the pair, and it has the product of the two factors.
:::

The energies add, so the factors multiply. The four fields have 1, $a$, $a$ and $a^2$. Their sum is $1 + 2a + a^2$, and this is $(1+a)^2$. *The sum of the pair is the product of the two sums.* With a third molecule the table becomes a cube, and so on.

::: law law:prt-product (Independent parts multiply) {lean="none: a product of two sums is the sum of all products"}
A thing has two parts. The energy of each does not depend on what the other one does, and each state of one can go with each state of the other. Then
$$ q = q_1\,q_2. $$ {#eq:prt-product}
For $N$ equal molecules at fixed places, which do not feel each other, $Q = q^N$.
:::

::: example ex:prt-two-molecules (Two and a mole)
At 300 K and 1 kJ/mol $a = 0.6697$. The four fields add up to
$$ 1 + 2\times\qty{0.6697}{} + \qty{0.6697}{}^2 = \qty{2.788}{}, $$
and $q^2 = 1.6697^2 = \qty{2.788}{}$. For a mole $\ln Q$ is
$$ \qty{6.022e23}{} \times \ln\qty{1.6697}{} = \qty{3.087e23}{}. $$
$Q$ itself is a number with more than $10^{23}$ digits. Nobody ever writes it down. We need only its logarithm, and this is $N$ times that of one molecule. So $A$, $U$ and $S$ are $N$ times those of one molecule too.
:::

The two parts need not be two molecules. They can be two *motions* of one. If a molecule shakes in the same way however fast it turns, each turn goes with each shake. The states fill a rectangle, as in @fig:prt-rectangle, and $q = q_\text{turn}\,q_\text{shake}$. In a real molecule this is nearly true. Chapters 4 and 5 use it to cut a gas into flying, turning and shaking.

::: figure fig:prt-rectangle {fig=p6-03-product-of-two-motions width=1}
Two motions of one molecule. Each column is a level of the first and each row a level of the second. The area of each field is its factor. All fields together fill a rectangle.
:::

::: pitfall pit:prt-alike (Fixed places only)
In a crystal you can say "the molecule at this place". In a gas you cannot. There "A up and B down" and "B up and A down" are not two states but *one*, because nobody can tell A from B. So $q^N$ counts too much for a gas. For $U$ and $C_V$ this does no harm, but the entropy and $A$ come out wrong. Chapter 4 finds the missing factor.
:::

## Move the seats {#sec:prt-move-the-levels}

Until now all levels stood still. What moves a level? The box does. The levels of a particle between two walls go as $1/L^2$ (@eq:box-levels). Push the wall in, and each level goes up, as in @fig:prt-levels-move.

::: figure fig:prt-levels-move {fig=p6-03-levels-move-up width=1}
The first four levels of a particle between two walls, before and after the box is made shorter by a tenth. Each level goes up by 23 %.
:::

So there are two ways to give energy to a crowd. Put them side by side.

- *Heat.* The levels stay, and the shares change. More molecules sit higher.
- *Work.* The wall moves slowly. The shares stay, and the levels change. The same molecules sit in the same seats, and the seats are lifted.

For a small change of $U = N\sum p_i\varepsilon_i$ this is the rule for a product:
$$ \mathrm{d}U = N\sum_i \varepsilon_i\,\mathrm{d}p_i + N\sum_i p_i\,\mathrm{d}\varepsilon_i. $$ {#eq:prt-heat-and-work}

::: figure fig:prt-heat-or-work {fig=p6-03-heat-or-work width=1}
Two ways to give the same energy to ten molecules. Left: heat, more molecules go to higher levels. Right: work, the levels go up and each molecule stays on its own.
:::

P3 has $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ for the same change (@eq:gib-fundamental). The first term changes the entropy, and @eq:prt-p-ln-p says that the entropy depends only on the shares. So the terms belong to each other in pairs. The shares carry $T\,\mathrm{d}S$, and the levels carry $-p\,\mathrm{d}V$. Heat and work were two words in P3. Here they are two different things that happen to a ladder.

## The pressure {#sec:prt-pressure}

The second pair gives the pressure at once.

::: law law:prt-pressure (The pressure from the levels) {lean="none: the second term of the change of the energy, compared with P3"}
For $N$ molecules that do not feel each other
$$ p = -N\sum_i p_i\,\frac{\partial \varepsilon_i}{\partial V} = NkT\left(\frac{\partial\ln q}{\partial V}\right)_T. $$ {#eq:prt-pressure}
For any sample $p = kT\,(\partial \ln Q/\partial V)_T$.
:::

::: derivation der:prt-pressure (The second form) {lean="none: calculus, the derivative of a sum of exponentials"}
1. Change the volume a little at a constant temperature. Each term of $q$ changes with its level:
$$ \frac{\partial}{\partial V}\,\mathrm{e}^{-\varepsilon_i/(kT)} = -\frac{1}{kT}\,\frac{\partial\varepsilon_i}{\partial V}\;\mathrm{e}^{-\varepsilon_i/(kT)}. $$
2. Add over all states and divide by $q$:
$$ kT\,\frac{\partial \ln q}{\partial V} = -\sum_i p_i\,\frac{\partial\varepsilon_i}{\partial V}. $$
3. Multiply by $N$. The same follows from $\mathrm{d}A = -S\,\mathrm{d}T - p\,\mathrm{d}V$, because $p$ is then $-(\partial A/\partial V)_T$ and $A = -kT\ln Q$.
:::

In words: a molecule in a level that would go *up* when you push resists the push. The pressure is the mean of this resistance. It has nothing of a hit on a wall in it. Is it still the pressure that you know?

::: example ex:prt-cube (A gas from its levels)
A particle flies in a cube with the side $L$. Its levels go as $1/L^2$, and $V = L^3$, so they go as $V^{-2/3}$. The slope of such a power is
$$ \frac{\partial\varepsilon_i}{\partial V} = -\frac{2}{3}\,\frac{\varepsilon_i}{V}. $$
It is the same rule for *every* level. So @eq:prt-pressure gives
$$ p = \frac23\,\frac{N}{V}\sum_i p_i\,\varepsilon_i = \frac{2U}{3V}. $$
A mole of single atoms has the energy of flight $\tfrac32RT$ (@eq:gas-kinetic). At $T = \qty{298.15}{K}$ this is $U = \qty{3718}{J}$. In the volume $V = \qty{0.02479}{m^3}$
$$ p = \frac{2\times\qty{3718}{J}}{3\times\qty{0.02479}{m^3}} = \qty{1.00e5}{Pa}. $$
This is 1 bar, as in each table of gases.

*Look back.* We did not count one hit. P1 counted the hits and found the same $pV = \tfrac23U$ (@eq:gas-hits). A particle that flies fast and a level that goes up are one thing in two languages.
:::

Now push slowly, with walls that let no heat through. The shares stay, so the entropy stays. In a box with one length $L$ all levels go up by the same factor. A crowd with the same shares on a stretched ladder is a Boltzmann crowd again, but for a higher temperature: $\varepsilon/(kT)$ must stay the same for each level. So $T$ grows by the same factor as the levels. In @fig:prt-squeeze you can do it.

::: figure fig:prt-squeeze {fig=p6-03-squeeze-a-box width=1 interactive=squeeze-a-box}
A box with a wall that moves slowly. The lengths are 1.0, 0.9 and 0.8. The levels go up, each molecule stays on its level, and the temperature goes up with the levels.
:::

::: example ex:prt-squeeze (Ten percent shorter)
Make all three sides of a cube shorter by a tenth. Each level goes up by the factor $1/0.9^2 = \qty{1.235}{}$. A gas of single atoms with 300 K gets
$$ \qty{1.235}{}\times\qty{300}{K} = \qty{370}{K}. $$
P3 has a rule for this, @eq:acc-adiabat-tv. For single atoms $\gamma - 1 = \tfrac23$. The volume is $0.9^3 = 0.729$ of the old one, and $0.729^{-2/3} = 1.235$. It is the same number.

*Look back.* The pump of a bicycle gets warm. Now you know what happens inside: nobody is hit harder on purpose. The seats go up, and everybody is still sitting on them.
:::

## The map {#sec:prt-map}

@fig:prt-map puts the chapter on one page. In the middle stands $\ln Q$. A slope against $T$ leads to the energy, and its slope to the heat capacity. A slope against $V$ leads to the pressure. The value itself is $-A/(kT)$, and the entropy is what lies between $U$ and $A$.

::: figure fig:prt-map {fig=p6-03-from-q-to-everything width=1}
From the levels to the sum, and from the sum to all quantities of P3. Each arrow says what you do.
:::

So the receipt was a bad picture, or a good one with a warning. One sum forgets its parts. A sum that you know for *each temperature and each volume* forgets nothing that a heater, a thermometer or a pressure gauge could ever ask.

::: check chk:prt-heat-or-work
A box with ten molecules becomes *longer* by a tenth, slowly, and no heat can pass its walls. *(a)* What happens to the levels, to the shares and to the temperature? *(b)* Now the box stays long, and it stands in a store with the old temperature until it is at rest. What changes now?
:::
