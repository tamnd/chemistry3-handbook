---
title: The Buffer Test
---

A pH-meter tells you how many protons are on offer in the water. It does not tell you how many are still sitting on their acids, ready to go. In a buffer with pH 5 the free ones are ten millionths of a mole in a litre. The ones on the acid can be ten thousand times as many.

Do these count? For some reactions no, for others yes. That is a fact about the *pass*, and you can find it out with a pipette and four flasks.

## Same pH, more buffer {#sec:nbr-four-flasks}

::: figure fig:nbr-four-flasks {fig=o3-12-four-flasks-one-ph width=1}
Four flasks with one pH and more and more buffer. The free protons, blue, are equally many in each. The acid HA, orange, grows from flask to flask, and its base A⁻ with it. The counts are a model.
:::

In @fig:nbr-four-flasks the ratio of acid and base is the same everywhere, so the pH is too. The one thing that grows is the amount. Now run your reaction in each flask and draw $k_\mathrm{obs}$ against $[\mathrm{HA}]$. That is the whole test. What are the possible answers?

::: figure fig:nbr-flat-or-rising {fig=o3-12-flat-or-rising width=1}
Two reactions in the same four flasks. The points of A lie on a flat line, those of B on a rising one. Both lines were made up for this book. Where a line meets the axis at the left, there is no buffer.
:::

*Flat.* Only the free protons count. It is all the same which acid made them.

*Rising.* The acid HA itself brings its proton to the pass. The slope of the line is $k_\mathrm{HA}$. At zero buffer something is left, and that is the sum of all the other roads at this pH.

::: definition def:nbr-specific (Specific acid catalysis) {lean="none: a name for a kind of rate law"}
In **specific acid catalysis** the rate depends on the concentration of $\ce{H3O+}$, and no other acid in the solution has a term of its own.
:::

::: definition def:nbr-general (General acid catalysis) {lean="none: a name for a kind of rate law"}
In **general acid catalysis** each acid HA in the solution has its own term $k_\mathrm{HA}[\mathrm{HA}]$ in the rate law.
:::

The two names are old, and they are not good friends of the memory. *Specific* means: one acid only, the one that water makes. *General* means: acids in general. For bases there are the same two words.

Now look back at your line in the forecast. The first answer belongs to specific catalysis. The other two are general catalysis with a different start. If the other roads are nothing beside HA, twice the buffer doubles the rate. If they are not, the rate grows but does not double.

::: example ex:nbr-buffer (Four flasks and a line)
A model reaction runs in four flasks with one pH. The acid form of the buffer is 0.02, 0.04, 0.06 and 0.08 mol/L. The clock gives $k_\mathrm{obs}$ = 1.4, 1.8, 2.2 and 2.6, each time $10^{-3}$ per second.

*The slope.* From flask to flask it is $0.4 \times 10^{-3}$ per second for 0.02 mol/L. So $k_\mathrm{HA} = 0.4 \times 10^{-3}/0.02 = 0.020$ L/(mol s).

*The start.* Go back from the first flask by one step: $1.4 - 0.4 = 1.0$, so $1.0 \times 10^{-3}$ per second without buffer.

*What it means.* The catalysis is general. In the fourth flask the acid does $1.6/2.6$, that is 62 percent of the work. Somebody who had measured only this flask and called its rate "the rate at pH 5" would be wrong by a factor of 2.6.
:::

## First, or during? {#sec:nbr-first-or-during}

Why should one reaction ask who brings the proton, and another one not? Think of a door. In the first case somebody has opened it long before you arrive. You find it open or closed, and you cannot tell who has opened it. In the second case somebody opens it *while* you go through. Then it matters who holds the handle.

::: figure fig:nbr-two-mechanisms {fig=o3-12-proton-first-or-proton-during width=1}
Two reactions that need a proton. Above, an acetal: the proton comes on and goes off fast, and then the bond breaks slowly. Below, α-methoxystyrene, an alkene with an oxygen atom beside its double bond: the proton goes to carbon, and this is itself the slow step. Each arrow is one pair of electrons.
:::

Above in @fig:nbr-two-mechanisms, the proton is *first*. It sits on the oxygen atom in a fast equilibrium, and the slow step comes after it. The share of molecules with a proton is set by the pH. On the pass stand the molecule and one proton, and the old carrier has left long ago. So we get specific catalysis.

Below, the proton comes *during* the slow step. On the pass it lies between two owners, the carbon atom and the oxygen atom of the acid. So the acid is a part of the pass. A strong acid gives the proton away more easily than a weak one, and each has its own constant. So we get general catalysis.

The lower reaction is a measured one. J. P. Richard and Kathleen Williams measured its rate for α-methoxystyrene with five acids in water at 25 °C [@richard2007]. The products are a ketone and an alcohol. Take a solution at pH 4.60. The constant for $\ce{H3O+}$ is 85 L/(mol s), and that for ethanoic acid (acetic acid) is 0.13. The free proton is 650 times as good a helper. But there are so few of it:
$$ 85 \times 10^{-\qty{4.60}{}} = \qty{0.0021}{}\ \mathrm{s}^{-1}, \qquad \qty{0.13}{} \times \qty{0.10}{} = \qty{0.013}{}\ \mathrm{s}^{-1}\ \text{for \qty{0.10}{} mol/L of ethanoic acid.} $$
The weak acid does six times as much as the strong one. "Acid catalysis" and "low pH" are not the same thing.

A line on the hazards belongs here. Ethanoic acid without water burns the skin and the eyes, and it catches fire [@pubchem2026]. We found no hazard lines for α-methoxystyrene, and that does not mean that it is harmless. We need its rate constants and not the substance.

## Which half of the buffer? {#sec:nbr-which-half}

A buffer has two halves, the acid and its base. When you add buffer you add both. So a rising line could also be the work of the *base*. How would you find out?

Do the test again at another pH.

::: figure fig:nbr-three-ph {fig=o3-12-buffer-lines-at-three-ph width=1}
The rate constant against the *whole* buffer, acid and base together, at three pH values. Left, a reaction that the acid half helps: the line is steepest where most of the buffer is acid. Right, one that the base half helps. Model constants; the buffer has p$K_\mathrm{a}$ 5.0.
:::

The axis of @fig:nbr-three-ph has the whole buffer. At low pH most of it is acid, at high pH most of it is base. If the lines get steeper toward low pH, the acid is the helper. If they get steeper toward high pH, it is the base. And if the slope is the same at each pH, both halves help equally well.

Sometimes both are needed at once, one to give a proton and one to take one. Then the rate law has a term with $[\mathrm{HA}][\mathrm{A}^-]$, and the line is no line any more. It bends upward.

## Four things that spoil the test {#sec:nbr-spoil}

The test looks easy, and there are four ways to fool yourself.

::: figure fig:nbr-salt {fig=o3-12-salt-spoils-the-test width=1}
One reaction, three ways to do the test. In the first row more buffer also means more ions, and the line rises for a wrong reason. In the second, a salt that does nothing else fills up the ions to the same amount in each flask. The third shows a pH that slips a little from flask to flask. Model numbers.
:::

*More ions.* A buffer brings ions with it, and ions change the rate of any reaction between charged partners (@law:cro-salt). So chemists add a salt that takes no part, until each flask has the same amount of ions. In the experiments with α-methoxystyrene it was potassium chloride, and the ionic strength was 1.0 mol/L in every flask.

*A pH that slips.* With more ions the p$K_\mathrm{a}$ of the buffer moves too, and the pH with it. So you measure the pH in each flask. You do not take it from the label.

*Too little.* If HA adds 5 percent and your clock is good to 5 percent, you see a flat line and write "specific". But the flat line says only "$k_\mathrm{HA}$ is smaller than so much". Say how much.

*The wrong buffer.* Some bases do more than take a proton. They attack the molecule themselves, as a partner and not as a helper. Sometimes the products are different, and then you find them. Often they are not, for water opens the new piece afterwards, and at the end you have the same products as with a helper. Then only the piece in between shows it. Or you take a base with crowded groups, which can take a proton and cannot attack.

::: figure fig:nbr-stepwise {fig=o3-12-buffer-test-by-step width=1 interactive=buffer-test-by-step}
The test step by step. On paper: the points after two, three and four flasks with the band of lines that still fit. In the reader you fill flask after flask and see the band shrink. The rate constants are those of @ex:nbr-buffer, with an error of 5 percent.
:::

With two flasks you can draw any line you like. In @fig:nbr-stepwise you see what the third and the fourth are for.

## What the test rules out {#sec:nbr-what-out}

Say it as in Chapter 1, with "rule out" and "agree with".

A *rising* line rules out that the proton only sits there before the slow step and nothing else helps. A *flat* line agrees with "proton first". But it agrees with something else too: the proton could come during the slow step, and $\ce{H3O+}$ could be so much better at it than your weak acid that you cannot see the weak one. In the next section you will learn when that must happen.

And a rising line does not say "the acid gives its proton in the slow step" either. There is a twin. First $\ce{H+}$ sits down fast, and then the *base* $\ce{A-}$ takes another proton away in the slow step. Count the atoms on the pass: the molecule, $\ce{H+}$ and $\ce{A-}$. Together they are the molecule and HA. Two roads, one rate law. In Chapter 1 you met such twins, and only another experiment can part them (@exr:nbr-twins).

## Before you go on {#sec:nbr-check-two}

::: figure fig:nbr-check-buffer {fig=o3-12-check-general-or-specific width=1}
Three model reactions, each in two buffers with the same pH. Full points: ethanoic acid. Open points: a buffer with a stronger acid.
:::

::: check chk:nbr-buffer
1. Which of the three reactions of @fig:nbr-check-buffer is general and which is specific? Look at both buffers.
2. In reaction B both lines start at the same place. Why must they?
3. In reaction C the lines start at two different places. What has gone wrong?
4. At pH 5 a reaction needs 0.1 mol/L of buffer to double its rate. What do you do if somebody asks you for "the rate at pH 5"?
:::
