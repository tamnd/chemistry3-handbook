---
title: Daughters That Keep Step
---

Uranium-238 needs 4.5 billion years to lose one half. Radium-226 needs 1,600 years. So all radium from the birth of the Earth is long gone. Yet there is radium in each old piece of rock that has uranium in it, and wherever nothing entered or left the rock there is the same amount for each gram of uranium. Who fills it up, and who takes care of the amount?

## A staircase of fifteen steps {#sec:clk-staircase}

Uranium-238 does not become lead in one jump. It goes down a staircase, and each step is a nuclide with a half-life of its own.

::: definition def:clk-decay-chain (Decay chain) {lean="none: a definition of words, with nothing to prove"}
A **decay chain** is a row of nuclides in which each one decays into the next, until one of them is stable.
:::

| Step | Nuclide | It sends out | Half-life |
| ---: | :--- | :--- | :--- |
| 1 | uranium-238 | alpha | 4.468 × 10⁹ years |
| 2 | thorium-234 | beta | 24.16 days |
| 3 | protactinium-234, mostly as an excited nucleus | beta | 1.159 minutes |
| 4 | uranium-234 | alpha | 2.455 × 10⁵ years |
| 5 | thorium-230 | alpha | 7.558 × 10⁴ years |
| 6 | radium-226 | alpha | 1,600 years |
| 7 | radon-222 | alpha | 3.822 days |
| 8 | polonium-218 | alpha | 3.097 minutes |
| 9 | lead-214 | beta | 27.06 minutes |
| 10 | bismuth-214 | beta | 19.71 minutes |
| 11 | polonium-214 | alpha | 163.5 microseconds |
| 12 | lead-210 | beta | 22.20 years |
| 13 | bismuth-210 | beta | 5.012 days |
| 14 | polonium-210 | alpha | 138.4 days |
| 15 | lead-206 | nothing | stable |

: The chain from uranium-238 to lead-206 [@iaealivechart2026]. Rare side ways with less than two decays in a thousand are left out. The half-life in line 3 is that of the excited nucleus.

::: figure fig:clk-staircase {fig=p10-03-uranium-staircase width=1 interactive=uranium-staircase}
The chain on the map of nuclides, with neutrons to the right and protons upward. An alpha step goes two down and two to the left. A beta step goes one up and one to the left. The small picture shows which corner of the whole map this is. On the website you can go down the stairs one at a time.
:::

Count the steps. The mass number falls from 238 to 206, that is by 32, and only an alpha particle takes mass away, 4 each time. So there must be 8 alphas. They would lower the number of protons by 16, from 92 to 76. Lead has 82, so 6 betas have lifted it again. The table has 8 and 6.

The half-lives on this staircase go from microseconds to billions of years, over almost 21 powers of ten. One would expect chaos. What one finds in an old rock is perfect order.

## Equal streams {#sec:clk-equal-streams}

Look at one step. Its nuclide is made by the step above and lost to the step below. The number of its atoms grows as long as more come than go. More atoms mean more decays, so the loss grows too, until it has caught up with the gain. Then the number stands still. If the step above is steady, this works for each following step, and in the end every nuclide passes on in each second exactly what it gets.

::: definition def:clk-secular-equilibrium (Secular equilibrium) {lean="none: a definition, with nothing to prove"}
A long-lived mother and her daughters are in **secular equilibrium** when all of them have the same activity:
$$ \lambda_1 N_1 = \lambda_2 N_2 = \lambda_3 N_3 = \dots $$ {#eq:clk-equal-activities}
We say that the daughters keep step.
:::

"Secular" is an old word for "over the ages". And "equilibrium" is used here in a loose way. In a chemical equilibrium each step also runs backwards. Here nothing runs back. It is a steady state, as in the middle of a reaction chain (@sec:req-steady), and it needs a mother that hardly changes in the time of our watching.

Equal activities are *not* equal numbers. By @eq:clk-atoms-behind the number is the activity times the mean life, so a daughter with a long life stands there in a crowd, and one with a short life has only a few atoms at a time. @fig:clk-basins has the picture: the same water runs through a wide lake and through a narrow gutter.

::: figure fig:clk-basins {fig=p10-03-narrow-steps-same-flow width=1}
A river over basins of different size. The stream is the same at each edge. What differs is how much water stands in the basin, and that depends on how long the water stays. The numbers under the basins are atoms for a billion atoms of uranium-238.
:::

For a billion atoms of uranium-238 in an old closed rock there are 55,000 of uranium-234, 358 of radium-226 and 5 of lead-210. For radon-222 it is 0.0023, so one needs 430 billion atoms of uranium to meet, on average, one of radon. All of them have the same number of decays per second. Now the question of the opening has its answer. Uranium fills the radium up. And nobody takes care of the amount: if there is too little, less is lost than comes, and if there is too much, more is lost. *The balance finds itself.*

## How long until they keep step? {#sec:clk-how-long}

Take a mother that hardly changes, and begin without any daughter. In @eq:clk-daughter the constant $\lambda_1$ is tiny beside $\lambda_2$. Then the first exponential stays at 1 and the difference in front is $\lambda_2$, and what is left reads, for the activities,

$$ \mathcal{A}_2 = \mathcal{A}_1\left(1 - \mathrm{e}^{-\lambda_2 t}\right). $$ {#eq:clk-grows-in}

The mother has dropped out of the time. *Only the half-life of the daughter says how fast the balance comes.* After one of her half-lives half of the balance is there, after two of them three quarters, and after 6.6 of them 99 percent.

::: example ex:clk-radon (Radon above radium)
Radon gathers above radium that is shut in. How much of it can there be above one gram, and when is it there?

*At most* the radon has the activity of the radium, $3.66\times 10^{10}$ Bq. The number of its atoms is this times its mean life of 5.51 days, which is $4.76\times 10^{5}$ s:
$$ N = 3.66\times 10^{10}\ \mathrm{s}^{-1}\times 4.76\times 10^{5}\ \mathrm{s} = 1.74\times 10^{16}. $$
That is $2.9\times 10^{-8}$ mol. As a gas at 0 °C and 1 atm, with 22.4 L/mol, it fills 0.65 mm³, a grain of sand.

*When?* $1 - (1/2)^{t/3.822\,\mathrm{d}} = 0.99$ gives $t = 3.822\ \mathrm{d}\times\log_2 100 = 25.4$ days.

*Check.* In 25 days the radium loses 30 atoms of each million. So "hardly changes" was fair.
:::

::: figure fig:clk-radon-grows {fig=p10-03-radon-grows-in width=1}
Radon above radium that was shut in at day 0. After 3.8 days half of the balance is there, after 25 days 99 percent. The lower curve is radon that was cut off from its radium on day 0. The two always add up to 1. Computed from @eq:clk-grows-in.
:::

The two curves of @fig:clk-radon-grows mirror each other, and they must. Shut in or cut off, it is the same radon with the same chance. What grows in one jar is exactly what fades in the other.

For the whole staircase the slowest daughter rules. Here it is uranium-234 with 245,500 years. After 6.6 times this, 1.6 million years, a rock that nothing enters or leaves keeps step to one percent. Then one gram of uranium-238 with its 13 daughters has $14\times 12{,}400 = 174{,}000$ decays per second, fourteen times as many as the uranium by itself.

If water carries one element out of the rock, or a gas escapes, the steps below it fall behind. A geologist who finds unequal activities knows that something has happened, and by the size of the gap also how long ago. Problem @exr:clk-missing-stair has such a rock.

::: figure fig:clk-in-step {fig=p10-03-check-in-step-or-not width=1}
Two pairs of mother and daughter, for @chk:clk-in-step. The axes show activities. The numbers are invented.
:::

::: check chk:clk-in-step
1. In which of the two pairs of @fig:clk-in-step does the daughter keep step with a mother that hardly changes?
2. What is the half-life of the daughter in pair A, read from the figure?
3. In pair B the daughter is a little more active than the mother in the end. Is this a mistake in the drawing?
4. In an old rock, which nuclide of the table in @sec:clk-staircase has the fewest atoms?
:::
