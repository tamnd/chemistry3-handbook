---
title: Counting at the top
---

You sit on the pass with a pencil. In front of you is a short flat piece of the way, and you mark its two ends with stones. How many people cross in an hour?

Look at the piece. Say that on average four people stand between the stones, that half of them walk to the right, and that each of these needs a minute from one stone to the other. Then two people leave the piece on the right side in each minute, and 120 in an hour. You did not ask anybody where they came from. The number of those who go over is
$$ \text{those on the piece who go to the right} \times \frac{\text{speed}}{\text{length of the piece}}. $$ {#eq:pas-flow}

::: figure fig:pas-count-at-the-top {fig=p4-08-count-at-the-top width=1}
The count on the pass. How many are on the short piece, how many of them go to the right, and how fast?
:::

For molecules we need two things: how many are at the top, and how fast they go. You know both already, in other clothes.

## How many are at the top? {#sec:pas-how-many}

Put a molecule into a warm crowd. It can be in many states: here or there, slow or fast, turning or swinging. In a balance the states are filled by one rule. A state that costs the energy $E$ more is filled less, by the factor $\mathrm{e}^{-E/k_\mathrm{B}T}$. (P1 found this factor for the speeds in a gas, @eq:gas-maxwell. P2 used it for the share above a height, @der:fas-fraction-above.)

So the number at a place depends on two things: how high the place lies, and *how many states* it has. A wide meadow has room for more people than a narrow path at the same height.

How do you count states when a molecule moves along a line? Quantum mechanics has a simple rule for it. Draw a picture with the place on one axis and the momentum $p = mv$ on the other. One state needs an area of the size of the Planck constant $h$. So a piece of the length $\delta$ and a strip of momentum $\mathrm{d}p$ together have $\delta\,\mathrm{d}p/h$ states. This is where $h$ comes into chemistry in this chapter, and it is the only place.

We write $q$ for the number of states that the warmth can reach, each one counted with its factor. It is a pure number. P6 is the home of this count. Here we need only what it means: *large $q$, much room*.

## How fast do they leave? {#sec:pas-how-fast}

At the top the way is flat. There a molecule moves freely for a moment, with the speeds of the warm crowd. In P1 you met the crowd in three dimensions. Here we need one direction only. Those who go to the right have the mean speed $\sqrt{2k_\mathrm{B}T/(\pi m)}$, where $m$ is the mass that moves along the way.

Now put the two together.

::: derivation der:pas-count-at-the-top (From the count to the rate) {lean="none: an integral of the exponential of a square, and a product"}
Take molecules of one kind, A, in the valley, and a short piece of the length $\delta$ at the top.

*Step 1. States on the piece.* The motion along the way has $\delta\,\mathrm{d}p/h$ states in each strip of momentum. Each one costs the energy $p^2/2m$ more than standing still at the top. Add them all with their factors:
$$ q_\text{way} = \frac{\delta}{h}\int_{-\infty}^{\infty}\mathrm{e}^{-p^2/2mk_\mathrm{B}T}\,\mathrm{d}p = \frac{\delta\,\sqrt{2\pi m k_\mathrm{B}T}}{h}. $$
All other motions at the top, across the way, turning and swinging, have the count $q^\ddagger$.

*Step 2. The balance.* Let $q_\mathrm{A}$ be the count in the valley, and $E_0$ the height of the lowest state at the pass above the lowest one in the valley, for one mole. If the piece is in balance with the valley, the numbers of molecules stand in the ratio of the counts:
$$ \frac{N_\text{piece}}{N_\mathrm{A}} = \frac{\delta\,\sqrt{2\pi m k_\mathrm{B}T}}{h}\;\frac{q^\ddagger}{q_\mathrm{A}}\;\mathrm{e}^{-E_0/RT}. $$

*Step 3. The flow.* Half of those on the piece go to the right. Their mean speed is $\sqrt{2k_\mathrm{B}T/(\pi m)}$. By @eq:pas-flow the number that leaves in a second is
$$ r = \tfrac{1}{2}\,N_\text{piece}\;\frac{1}{\delta}\sqrt{\frac{2k_\mathrm{B}T}{\pi m}}. $$

*Step 4. The product.* The length $\delta$ cancels. What is left of the roots is
$$ \tfrac{1}{2}\cdot\frac{\sqrt{2\pi m k_\mathrm{B}T}}{h}\cdot\sqrt{\frac{2k_\mathrm{B}T}{\pi m}} = \tfrac{1}{2}\cdot\frac{2k_\mathrm{B}T}{h} = \frac{k_\mathrm{B}T}{h}. $$
The mass has cancelled too. Divide by $N_\mathrm{A}$, and the constant of first order is
$$ k = \frac{k_\mathrm{B}T}{h}\;\frac{q^\ddagger}{q_\mathrm{A}}\;\mathrm{e}^{-E_0/RT}. $$ {#eq:pas-count}
:::

Stop for a moment at step 4. You put the stones anywhere you like, and it makes no difference. That is good, because nobody told you where to put them. A longer piece holds more molecules, but each of them needs longer to leave. A heavier molecule goes more slowly, but it has more states at the same warmth. Both cancel to the last factor (@fig:pas-short-strip).

::: figure fig:pas-short-strip {fig=p4-08-short-strip width=1}
A short piece and one three times as long. Three times as many stand on it, and each of them takes three times as long to leave. The same number crosses in a minute.
:::

## Six million million in a second {#sec:pas-the-number}

What is left in front is $k_\mathrm{B}T/h$. At 25 °C it is
$$ \frac{k_\mathrm{B}T}{h} = \frac{\qty{1.3806e-23}{J/K}\times\qty{298.15}{K}}{\qty{6.6261e-34}{J.s}} = \qty{6.21e12}{1/s}. $$ {#eq:pas-the-number}
It has no molecule in it. It is the same for a small gas molecule and for a protein, and it grows in a straight line with the temperature (@fig:pas-six-times-ten).

::: figure fig:pas-six-times-ten {fig=p4-08-six-times-ten-to-the-twelve width=0.85}
The number $k_\mathrm{B}T/h$ against the temperature. It is a straight line through zero, and it knows no substance.
:::

What does it mean? O1 calls it the number of tries in a second (@eq:hil-from-height-to-k). That is a good word for the memory. But do not think of a molecule that runs against the hill six million million times in a second. No motion in the molecule needs to have this frequency. The number is half of a crowd, a mean speed and the size of a quantum state, put together.

::: example ex:pas-how-many-at-the-top (Who is up there now?)
A step has a height of 80 kJ/mol at 25 °C, all counts included. How many molecules of one mole are at the pass at this moment, and how long do they stay?

Choose the piece so short that it has room for one state of the motion along the way. The share up there is then $\mathrm{e}^{-80/2.479} = 9.6 \times 10^{-15}$. In one mole this is $9.6 \times 10^{-15} \times 6.02 \times 10^{23} = 5.8 \times 10^{9}$ molecules. It is almost nobody: if the mole were all the people on Earth, there would be less than a ten-thousandth of one person on the pass.

By @eq:pas-count the place empties $6.2 \times 10^{12}$ times in a second, so each stays for about 0.16 ps. Light goes 0.05 mm in this time. The flow is $5.8 \times 10^{9} \times 6.2 \times 10^{12} = 3.6 \times 10^{22}$ molecules in a second, 6 percent of the mole. An almost empty place whose door never stays shut empties a whole mole in about a minute.
:::

## The formula in the form that you will use {#sec:pas-eyring}

@eq:pas-count has the shape of an equilibrium constant: a ratio of counts, times an exponential with an energy. So give it the name of one. Call it $K^\ddagger$, and remember that the motion along the way is not in it any more. Every equilibrium constant has a Gibbs energy, $\Delta G^\circ = -RT\ln K$ (@der:far-k-gibbs), and a Gibbs energy has an enthalpy and an entropy in it. This gives the equation of this chapter.

::: law law:pas-eyring (The Eyring equation) {evidence=lab:pas-eyring-1921 lean="none: a renaming of the count with K = exp(-G/RT)"}
A step with $m$ partners has at the temperature $T$ the constant
$$ k = \kappa\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{-\Delta G^\ddagger/RT} = \kappa\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{\Delta S^\ddagger/R}\,\mathrm{e}^{-\Delta H^\ddagger/RT}. $$ {#eq:pas-eyring}
Here $c^\circ$ is the standard concentration and $\kappa$ is the share of those who cross and do not come back. If nobody comes back, $\kappa = 1$. The **Eyring equation** holds when the top is in balance with the valley, and when the step over the top is an ordinary motion of nuclei on one surface.
:::

Two new letters came in. For $m = 2$ the count at the top is compared with *two* free partners in a volume, and the constant gets the unit of a concentration below the line. The factor $(c^\circ)^{1-m}$ carries this unit, and @sec:pas-standard-state shows what it does to the height. The letter $\kappa$ is the honest place for all that the walkers do after your count. We set it to one until @sec:where-it-breaks.

## What did we assume? {#sec:pas-what-we-assumed}

The derivation went fast at one place. "If the piece is in balance with the valley." Why should it be? Molecules leave the top all the time, and on the right side nothing comes back at the start of a reaction. That does not look like a balance.

Here is the argument. First wait until the whole reaction is in balance. Then the top is in balance with both valleys, and as many go to the right as to the left. Those who go to the right came from the left valley. Now take away everything in the right valley. Those who came from the right are missing. But those who come from the left do not notice this. They go up and over as before (@fig:pas-one-way-traffic). So we count only them, and for them the number of the balance is still right.

::: figure fig:pas-one-way-traffic {fig=p4-08-one-way-traffic width=1}
Left, both valleys are full and in balance: at the top one stream goes to the right and one to the left. Right, the right valley is empty. The stream from the left is the same as before. Drawings.
:::

For this argument three things must be true.

1. *The left valley is a warm crowd.* The molecules that go away over the pass must be replaced fast enough, by collisions, so that the high states stay filled (@fig:pas-balance-with-the-top).
2. *Who is over is over.* A molecule that goes to the right at the top goes all the way down, and does not turn round.
3. *The way over is an ordinary walk.* The nuclei move as in the mechanics of Newton along the way, and the electrons stay in their lowest state.

::: figure fig:pas-balance-with-the-top {fig=p4-08-balance-with-the-top width=1}
The assumption of the count. Molecules climb and fall by collisions all the time. Only a few of them leave over the top, and the others fill up their places.
:::

None of these is a law of nature. They are bets, and in most flasks they are good bets. @sec:where-it-breaks shows how each of them is lost.

::: check chk:counting-at-the-top
1. On a pass you count 12 people on a piece of 30 m. Half of them go to the right, with 1.5 m/s. How many cross to the right in one minute?
2. You make the piece twice as long. What happens to the count and to the flow?
3. How large is $k_\mathrm{B}T/h$ at 0 °C and at 100 °C? Can this change make a reaction much faster?
4. In @fig:pas-check-assumptions, which of the four sentences are assumptions of the theory, and which one is a result?
:::

::: figure fig:pas-check-assumptions {fig=p4-08-check-assumptions width=1}
For the check question 4. Four sentences about the pass.
:::

You can now go from a height to a rate. In the laboratory you stand at the other end: you have a rate and want the height.
