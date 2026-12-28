---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. Dyes without a name are invented. No problem asks for a lamp or a flash.

## First steps

::: exercise exr:jab-three-rates {level=1 kind=computation}
**Three doors.** An excited molecule has $k_\mathrm{f} = 1.5 \times 10^{8}$, $k_\mathrm{ic} = 2.5 \times 10^{8}$ and $k_\mathrm{isc} = 1.0 \times 10^{8}\ \mathrm{s^{-1}}$.

1. How long does it live?
2. What becomes of 1000 such molecules?
:::

::: exercise exr:jab-read-a-lifetime {level=1 kind=data views=true}
**Read a lifetime.** Panel A of @fig:jab-problem-decays shows the glow of a dye after a flash, on a plain scale.

1. Read the lifetime. Say which height you used, and why.
2. Read the half-life from the same curve. Does it fit your lifetime?
3. Sketch the same curve on a scale of powers of ten. Where does it cross a tenth?
:::

::: figure fig:jab-problem-decays {fig=p9-02-problem-three-decays width=1}
Three glows after a flash. A belongs to @exr:jab-read-a-lifetime, B to @exr:jab-two-dyes and C to @exr:jab-dark-counts. A has a plain scale, B and C have powers of ten. The numbers are invented.
:::

::: exercise exr:jab-five-lifetimes {level=1 kind=computation}
**How long is long enough?** A flash has made one million excited molecules.

1. How many are left after five lifetimes?
2. After how many lifetimes are a thousand left?
3. After how many lifetimes is, in the mean, one left?
:::

::: exercise exr:jab-who-loses-more {level=1 kind=data}
**Yellow against turquoise.** mVenus has $\Phi_\mathrm{f}$ = 0.64, $\tau$ = 2.7 ns and $\varepsilon$ = 104,000 L/(mol cm). mTurquoise2 has 0.93, 4.0 ns and 30,000 L/(mol cm) [@fpbasemvenus2026; @fpbasemturquoise2026].

1. Which one loses more in the dark, and how many times more?
2. How bright a protein is under a weak lamp of its best colour goes with $\varepsilon\,\Phi_\mathrm{f}$. Which one is brighter, and how many times?
3. Put the answers to 1 and 2 into one sentence that a biologist can use.
:::

## Two ideas at once

::: exercise exr:jab-half-the-loss {level=2 kind=computation}
**Two numbers of a dye.** A dye has a yield of 0.80 and a lifetime of 2.0 ns.

1. Compute $k_\mathrm{f}$, $k_\mathrm{nr}$ and the natural lifetime.
2. A chemist halves the loss. What are the new yield and the new lifetime?
3. Another chemist doubles $k_\mathrm{f}$ and leaves the loss. Do the same. Who has gained more yield? Who has made the lifetime *shorter*?
:::

::: exercise exr:jab-shares-sum {level=2 kind=derivation}
**No molecule is lost.** A state has $m$ ways out with the rate constants $k_1$ to $k_m$.

1. Show that the shares add up to 1 for any $m$.
2. Show that the lifetime is shorter than $1/k_i$ for each of the ways.
3. All $m$ ways are equal. What are the share and the lifetime? Test the result with the dice of @lab:jab-fates-with-dice.
:::

::: exercise exr:jab-map-to-streams {level=2 kind=computation views=true}
**A map without numbers.** @fig:jab-problem-map has the lowest rungs of a molecule and three arrows out of S₁. The thickness of an arrow is drawn to scale with its rate constant. The molecule lives 3.0 ns.

1. Read the three shares.
2. Compute the three rate constants.
3. Draw the streams for the case that the arrow to T₁ is closed. What are the shares now, and what is the lifetime?
:::

::: figure fig:jab-problem-map {fig=p9-02-problem-map-without-numbers width=0.95}
For @exr:jab-map-to-streams. The arrows are 2, 1 and 1 units thick.
:::

::: exercise exr:jab-ten-times {level=2 kind=derivation}
**One way becomes ten times as quick.** A state has the lifetime $\tau$, and way $i$ has the share $\Phi_i$. Then $k_i$ becomes ten times as large, and the others stay.

1. Show that the new lifetime is $\tau' = \tau/(1 + 9\,\Phi_i)$.
2. Use this for the dye of @ex:jab-three-ways, with the glow, with the loss and with the change of spin, one after the other. Compare the case of the loss with the third bar in @fig:jab-shares-bars.
3. For which $\Phi_i$ does the lifetime become ten times shorter? Say in words why it is never more.
:::

::: exercise exr:jab-clock-of-the-hand {level=2 kind=estimation}
**The clock of the hand.** You press the button of a stop watch when you see a light go out. Your hand is late by about 0.2 s.

1. How many lifetimes of quinine are 0.2 s?
2. What share of an afterglow with a lifetime of 2 s is left after 0.2 s?
3. What is the shortest lifetime that you could time by hand with an error of a tenth or so? Give a power of ten and your reason.
:::

::: exercise exr:jab-glows-longer {level=2 kind=context}
**A sentence from an advertisement.** "Our new dye glows three times longer than the old one, so it gives three times as much light."

1. In which case is the sentence right?
2. Invent numbers for two dyes for which it is wrong.
3. Which *one* further number would you ask the seller for?
:::

## An evening's work

::: exercise exr:jab-two-dyes {level=3 kind=data}
**Two dyes in one glass.** A flash lifts two dyes at once. In panel B of @fig:jab-problem-decays the glow falls first quickly and then slowly. The counts are:

| $t$, ns | 0 | 1 | 2 | 3 | 5 | 10 | 15 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counts | 1000 | 458 | 242 | 150 | 79.0 | 27.1 | 10.0 | 3.7 |

1. Find the longer lifetime from the late points.
2. Go back along this line to $t = 0$. How many of the 1000 counts belong to the slow dye?
3. Take the slow part away from the early points and find the shorter lifetime.
4. Which of the two dyes has sent more photons in all?
:::

::: exercise exr:jab-dark-counts {level=3 kind=data}
**A counter that never sleeps.** A detector also gives counts when no light is there. Panel C of @fig:jab-problem-decays shows such a record of a dye with one lifetime:

| $t$, ns | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counts in a box | 1020 | 388 | 155 | 69.8 | 38.3 | 26.7 | 22.5 | 20.0 |

1. How many counts in each box are dark counts?
2. Somebody lays a line on the scale of powers of ten through the points at 12 and 20 ns. Which lifetime comes out?
3. Take the dark counts away and find the lifetime.
4. How do you tell this case from two dyes in one glass?
:::

::: exercise exr:jab-chain {level=3 kind=derivation}
**S₂, S₁, S₀.** β-Carotene goes from S₂ to S₁ with $\tau_2$ = 0.18 ps and from S₁ to S₀ with $\tau_1$ = 9 ps [@shim2008]. At $t = 0$ all excited molecules are in S₂.

1. Write the two rate laws for the numbers in S₂ and in S₁.
2. Show that the share in S₁ is
$$ \frac{N_1}{N_0} = \frac{k_2}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right), \qquad k_2 = 1/\tau_2,\quad k_1 = 1/\tau_1 . $$
3. When is S₁ fullest, and how full is it then?
4. What does the curve look like for somebody whose machine is too slow for anything below 1 ps?
:::

::: exercise exr:jab-lifetime-as-colour {level=3 kind=context}
**A colour that the eye does not have.** In a cell two proteins glow in the same green. One has $\tau$ = 2.6 ns, and the other has 1.0 ns. A microscope counts the photons of each point in two gates: from 0 to 2 ns, and from 2 to 4 ns after the flash.

1. Show that the ratio of the second count to the first is $\mathrm{e}^{-2\,\mathrm{ns}/\tau}$, and compute it for both proteins.
2. Point P gives 800 and 370 counts, point Q gives 2000 and 270. Which protein sits where?
3. Point Q is brighter. Does this disturb your answer? Say why a picture of lifetimes is safer here than a picture of brightness.
4. Point R gives 1000 and 300. Name two ways to explain it.
:::

::: exercise exr:jab-one-percent {level=3 kind=estimation}
**A second or a day?** You want a lifetime with an error of 1 %.

1. How many photons must the detector count? Use @eq:noi-share.
2. A laser flashes one million times in a second, and one flash in a hundred gives a count. How long does the measurement take?
3. A picture has 128 × 128 points, and each needs its own lifetime. How long does it take, one point after the other?
4. The laser of the microscope in @sec:jab-two-papers flashes 80 million times in a second. How long does it take now? Which lifetimes can you no longer measure with it?
:::
