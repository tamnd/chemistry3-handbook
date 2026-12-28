---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. All samples here are on paper. Where a problem does not name a source, its numbers are invented.

Useful formulas: $\Phi_\mathrm{T} = 1/(1 + (r/R_0)^6)$ and $r = R_0\,(1/\Phi_\mathrm{T} - 1)^{1/6}$. For a sixth root take the square root and then the cube root.

## First steps

::: exercise exr:rul-share-near {level=1 kind=computation}
A pair of dyes has $R_0$ = 6.0 nm.

1. Which share jumps at 5.4 nm?
2. Which share jumps at 6.6 nm?
3. The first dye is 0.6 nm nearer than $R_0$, and the second is 0.6 nm farther. Are the two shares equally far from one half?
:::

::: exercise exr:rul-distance-back {level=1 kind=computation}
A share of 0.65 was measured with a pair that has $R_0$ = 5.65 nm.

1. How far apart are the two dyes?
2. Somebody used $R_0$ = 5.85 nm by mistake. Which distance is in the report?
3. The share was in truth 0.60. By how much does the distance change?
:::

::: exercise exr:rul-which-sign {level=1 kind=context views=true}
**Six notes from a notebook.** A taker was added to a giver. Say for each note whether it is a sign of a jump, whether it could come from something else, and from what.

1. "The glow of the giver has fallen by 30 percent."
2. "The lifetime of the giver has fallen by 30 percent."
3. "The solution now glows yellow as well."
4. "The taker also glows yellow without the giver, a little."
5. "When we make the solution ten times thinner, the yellow glow goes away and the blue one comes back."
6. Now choose one note that belongs to a jump. Say what you would *see*, what the *molecules* do, and what stands in the *formula*.
:::

::: exercise exr:rul-leaf {level=1 kind=estimation}
Förster gave 8 nm as the critical distance between two molecules of chlorophyll a [@forster1948]. The oily part of a membrane is about 3 nm thick.

1. Can the energy of a chlorophyll on one face of the oily part jump to one on the other face? Which share would go?
2. Chlorophylls in an antenna are about 1.5 nm apart. How many times faster than the other ways out is the jump, by the formula?
3. A chlorophyll by itself would keep its energy for about 5 ns. How long does it wait before the energy jumps? Say why you should not believe this number too much.
:::

## Two ideas at once

::: exercise exr:rul-count-the-fates {level=2 kind=computation}
**A thousand givers.** mTurquoise2 has the yield 0.93 and the lifetime 4.0 ns. A taker stands at 1.1 $R_0$.

1. A thousand givers are excited. How many hand their energy on? How many glow, and how many make only heat?
2. What is the lifetime now?
3. The taker mVenus has the yield 0.64. How many yellow photons come out?
4. How many photons come out in all, compared with a sample without a taker?
:::

::: exercise exr:rul-two-lifetimes {level=2 kind=derivation}
**From two clocks.** The lifetime of the giver is $\tau_0$ without a taker and $\tau$ with one.

1. Write the distance $r$ with $R_0$, $\tau$ and $\tau_0$ only.
2. Test it at $\tau = \tau_0/2$.
3. $\tau_0$ = 3.2 ns, $\tau$ = 0.80 ns and $R_0$ = 5.0 nm. What is $r$?
4. In the tube one giver in five has no taker, because the tying did not work everywhere. The brightness of the whole tube is used for the share. Is the distance in the report too large or too small? What would you see in the decay?
:::

::: exercise exr:rul-by-columns {level=2 kind=data}
**Overlap from two curves.** @fig:rul-problem-curves shows the glow of a giver and the coefficient of a taker in columns of 20 nm.

1. Read the columns and compute $J_\mathrm{ov}$ with @eq:rul-overlap.
2. The giver has the yield 0.50, $n$ = 1.33 and $\kappa^2$ = 2/3. What is $R_0$?
3. Which single column gives the most? What happens to $R_0$ if you forget it?
:::

::: figure fig:rul-problem-curves {fig=p9-07-problem-two-curves width=0.95}
For @exr:rul-by-columns. The numbers stand on the columns. Invented curves.
:::

::: exercise exr:rul-hinge {level=2 kind=computation views=true}
**A protein like a hinge.** In @fig:rul-hinge a giver and a taker sit at the two ends of a protein. When it is closed, they are 4.0 nm apart, and when it is open, 7.0 nm. $R_0$ is 5.5 nm.

1. Compute the share for both forms.
2. A tube shows the share 0.53. Which distance does the formula give?
3. Is there a molecule with this distance in the tube? Give two stories that fit the number: one with one kind of molecule and one with two kinds.
4. Say for the two stories what the tube looks like, what the molecules do, and what a table of single molecules would show.
:::

::: figure fig:rul-hinge {fig=p9-07-problem-hinge-protein width=1}
For @exr:rul-hinge. A protein that opens like a hinge, with a giver and a taker at its ends. Invented distances, drawn to scale.
:::

::: exercise exr:rul-half-the-yield {level=2 kind=derivation}
**A giver that got weaker.** In another liquid the yield of a giver falls from 0.80 to 0.40. The rate constant of its glow stays the same, and so do the spectra and $n$.

1. By how many percent does $R_0$ change?
2. What happens to the lifetime $\tau_0$? Show that the rate constant $k_\mathrm{T}$ at a fixed distance has *not* changed.
3. Why does the share fall all the same?
4. At the old $R_0$ the share was 0.50. What is it now?
:::

::: exercise exr:rul-a-hundredth {level=2 kind=context}
**A sentence from a report.** "With this method we saw that the two parts of the protein move from 5.12 to 5.31 nm. The error is 0.01 nm." The pair has $R_0$ = 5.2 nm, and the values come from many photons.

1. How well must the share be known for an error of 0.01 nm?
2. The Förster distance is known within 7 percent. What is the doubt of each distance?
3. Is the sentence worthless? Say which part of it you would believe, and under which condition.
4. Write a better sentence.
:::

## Problems with a longer breath

::: exercise exr:rul-wrong-mean {level=3 kind=derivation}
**The wrong mean.** In a tube one half of the pairs stands at the distance $r_1$ and the other half at $r_2$. Only the mean of the shares is measured. The pair has $R_0$ = 6.0 nm.

1. $r_1$ = 4 nm and $r_2$ = 8 nm. Which distance do you compute from the mean share? Compare with the mean of the two distances.
2. Now 6 and 10 nm. And now 2 and 6 nm. In which direction does the computed distance go wrong each time?
3. Use the shape of the curve in @fig:rul-problem-mean to explain the direction. When is the computed distance larger than the true mean?
4. The authors of the test of 2018 write that the distance from the mean share is not the mean distance. The dyes on their arms wobble quickly. Does your result still apply when each pair wobbles many times between 5 and 7 nm before the energy jumps?
:::

::: figure fig:rul-problem-mean {fig=p9-07-problem-two-distances width=0.95}
For @exr:rul-wrong-mean. The share for $R_0$ = 6.0 nm. Two pairs stand at 4 and at 8 nm, and the ring lies halfway between them on the straight line.
:::

::: exercise exr:rul-ten-laboratories {level=3 kind=data}
**Ten reports.** Ten laboratories measured one string. They found the shares 0.41, 0.44, 0.39, 0.43, 0.42, 0.58, 0.40, 0.43, 0.42 and 0.41. The pair has $R_0$ = 5.7 nm with a doubt of 6 percent.

1. Compute the mean and the spread (the standard deviation) of all ten, and of nine without the sixth.
2. May you leave the sixth one out? What would you do first? Name two mistakes in the correction of the counts that would make a share too large.
3. Compute the distance from the nine, with its doubt from the spread.
4. The mean of nine has a smaller doubt than one of them, by $\sqrt9$. What is the doubt of the distance in the end? Does a tenth or a hundredth laboratory help?
:::

::: exercise exr:rul-antenna {level=3 kind=context}
**Why so close?** In an antenna the pigments stand 1 to 2 nm apart, though 8 nm would be enough for one half.

1. A photon lands on a chlorophyll, and its energy needs 100 jumps to reach the centre. At 8 nm for each step, which part of the energy arrives? Give the power of ten.
2. The share for *one* step must be so large that 95 of a hundred photons arrive after 100 jumps. Which share is this, and at which distance does the formula give it?
3. The jump also goes back, and sideways. Why is this no loss, as long as each step is quick?
4. Closer is better, it seems. What speaks against pigments that touch? Think of @sec:rul-exchange and of what an electron does between neighbours. (An idea is enough.)
:::

::: exercise exr:rul-exchange-or-dipole {level=3 kind=data}
**Which way was it?** For two pairs A and B on stiff frames the rate constants of the transfer were measured. They stand in @fig:rul-problem-rates.

1. For each pair compute by which factor the rate falls from the first to the second distance.
2. Compute what a sixth power would give, and what an exchange with $\beta = 11.5\ \mathrm{nm^{-1}}$ would give. Which pair is which?
3. Predict the rate of each pair at 2.4 nm.
4. The giver of B lives 50 µs without a taker. At which distance does one half of its energy go over?
5. With only one distance for each pair, could you have decided?
:::

::: figure fig:rul-problem-rates {fig=p9-07-problem-exchange-or-dipole width=0.95}
For @exr:rul-exchange-or-dipole. Rate constants of two pairs at two distances, on a power scale. Invented numbers.
:::

::: exercise exr:rul-many-takers {level=3 kind=estimation}
**A crowd of takers.** One giver sits in the middle, and $N$ takers stand around it, all at the same distance $r$. Each of them opens its own door.

1. Show that $\Phi_\mathrm{T} = N/(N + (r/R_0)^6)$.
2. How many takers at $R_0$ are needed for a share of 0.9? And at 1.5 $R_0$?
3. Take $R_0$ = 6 nm and takers that are balls of 3 nm across, like small proteins. How many of them fit on a sphere around the giver with the radius 1.5 $R_0$? Is the crowd of question 2 possible?
4. By which factor has the reach of the giver grown, if we call the reach the distance with a share of one half?
:::
