---
title: An Optimum Is a Race
---

Books say that an enzyme has a *best temperature*. For the PPO of the Amasya apple it is 18 °C [@oktay1995]. For that of a banana it is 30 °C [@unal2007], and for bromelain it is 50 °C [@martins2014] or about 60 °C [@efsa2026bromelain], depending on who measured. Two laboratories, one kind of enzyme, two best temperatures? *Is the best temperature a property of the enzyme at all?*

## Two things go faster at once {#sec:cut-hill}

Warm a tube with an enzyme and its substrate. Two things happen, and both of them go faster with each degree.

- The *reaction* gets faster. Its activation energy $E_\mathrm{a}$ is often near 50 kJ/mol, so ten degrees give a factor of about 2.
- The *loss* gets faster. More and more molecules of the enzyme let go of their shape. This has a much larger energy, which we call $E_\mathrm{d}$. For the PPO of a banana it is 155 kJ/mol [@unal2007], for that of a pomegranate 113 [@rayan2020], and for that of a jackfruit 103 [@tao2013jackfruit]. For bromelain you found 152 in @ex:cut-bromelain. Near 60 °C ten degrees give a factor of 3 to 5.

In the cold the loss is so slow that nobody sees it. So the warmth first helps. But the loss grows faster than the help. At some temperature it catches up, and from there on more warmth means less.

::: law law:cut-race (The race) {evidence=lab:fas-n2o5 lean="none: a product of the equation of Arrhenius and a loss of first order"}
An enzyme is kept at the temperature $T$ for the time $t$. Its activity at the end is the rate that a whole enzyme has at this temperature, times the share of the enzyme that still has its shape:
$$ A(T,t) = A_0\,\mathrm{e}^{-E_\mathrm{a}/(RT)}\;\mathrm{e}^{-k_\mathrm{d}(T)\,t}, \qquad k_\mathrm{d}(T) = k_0\,\mathrm{e}^{-E_\mathrm{d}/(RT)}. $$ {#eq:cut-race}
The first factor rises with $T$ and the second one falls. Their product is a hill, and the place of its top depends on $t$. The law holds when the loss is of first order and cannot go back.
:::

::: figure fig:cut-hill {fig=e3-06-hill-of-two-curves width=0.95 interactive=hill-of-two-curves}
Two curves and their product. Ochre: the rate of a whole enzyme, 1 at 90 °C. Blue: the share that is left. Red: the activity, the product of the two, drawn so that its top is at 1. Slide the time of the test and see where the hill goes. Model with 50 and 155 kJ/mol, and a half-life of 85.6 min at 60 °C.
:::

*Where is the top?* One line of algebra gives a result that is worth keeping.

::: derivation der:cut-optimum (The top of the hill) {lean="none: one derivative that is set to zero, with the steps in the text"}
1. Take the logarithm. It has its top at the same temperature:
$$ \ln A = \ln A_0 - \frac{E_\mathrm{a}}{RT} - k_\mathrm{d}\,t. $$
2. Take the derivative. For $k_\mathrm{d}$ it is $k_\mathrm{d}\,E_\mathrm{d}/(RT^2)$, because of the equation of Arrhenius:
$$ \frac{\mathrm{d}\ln A}{\mathrm{d}T} = \frac{E_\mathrm{a}}{RT^2} - \frac{E_\mathrm{d}}{RT^2}\,k_\mathrm{d}\,t. $$
3. At the top this is zero. The factor $1/(RT^2)$ drops out:
$$ k_\mathrm{d}(T_\mathrm{opt})\;t = \frac{E_\mathrm{a}}{E_\mathrm{d}}. $$ {#eq:cut-optimum}
:::

Read it in words. *The best temperature is the one at which a certain share of the enzyme has gone by the end of the test.* With 50 and 155 kJ/mol the share that is left is $\mathrm{e}^{-50/155} = 0.72$. So at its best temperature an enzyme has lost more than a quarter of itself. And a longer test needs a smaller $k_\mathrm{d}$, so it has its best temperature further down.

## Compute it {#sec:cut-moving-top}

::: example ex:cut-optimum (One enzyme, four best temperatures)
*Question.* The PPO of a banana has a half-life of 85.6 min at 60 °C, and its loss has an activation energy of 155 kJ/mol [@unal2007]. Its reaction gets 50 kJ/mol, our choice. What is the best temperature for a test of 10 min, and what for 1 h?

*Plan.* Get $k_\mathrm{d}$ at 60 °C from the half-life. Get the $k_\mathrm{d}$ that the top needs from @eq:cut-optimum. Then find the temperature that has it, with the equation of Arrhenius.

*Work.* At 60 °C: $k_\mathrm{d} = \ln 2/(85.6\ \mathrm{min}) = 0.00810$ per minute. For the top one needs $k_\mathrm{d}\,t = 50/155 = 0.323$. In a test of 10 min this is $k_\mathrm{d} = 0.0323$ per minute, 3.98 times as much as at 60 °C. So
$$ \frac{1}{T_\mathrm{opt}} = \frac{1}{\qty{333.15}{}} - \frac{\qty{8.314}{} \times \ln \qty{3.98}{}}{155\,000} = \qty{0.0030016}{} - \qty{0.0000741}{} = \qty{0.0029275}{}\ \mathrm{K^{-1}}, $$
and $T_\mathrm{opt} = 341.6$ K = 68 °C. In a test of 1 h it is $k_\mathrm{d} = 0.00538$ per minute, 0.664 times the value at 60 °C, and the same way leads to 58 °C.

*Check.* The longer test has the lower best temperature. At 58 °C the half-life is $\ln 2/0.00538 = 129$ min, longer than at 60 °C, as it should be. After an hour 72 percent are left.

*What it means.* One enzyme, two best temperatures, and nobody made a mistake. A best temperature without the time of the test is half a number.
:::

::: figure fig:cut-optimum-moves {fig=e3-06-optimum-moves width=0.95}
The same enzyme in four tests: one minute, ten minutes, an hour and a day. Each curve is drawn with its own top at the height 1. The top goes from 83 °C down to 40 °C. A model: the loss was measured only between 60 and 75 °C, and the curve for a day lies far outside of this range.
:::

Take this back to the kitchen. In a pan you ask for minutes, so an enzyme can work at 60 °C for a while and do much. On a shelf you ask for weeks. A cheese at 8 °C has enzymes that last for half a year. Nobody would call 8 °C their best temperature in a test tube, but for this *time* it may be a good one.

## Where the model breaks {#sec:cut-model-breaks}

Now put the model on trial. The same paper that gave the half-life also gave a best temperature for the PPO of the banana: 30 °C [@unal2007]. Our model says 83 °C for a test of one minute and 68 °C for ten. No time that one would take for such a test brings it to 30 °C. At 30 °C nearly nothing of the enzyme is lost in an hour.

The enzyme of the jackfruit says it even louder. It is stable below 40 °C, and its best temperature is 8 °C [@tao2013jackfruit]. So between 8 and 40 °C it gets slower with each degree *although it is not lost*.

Something else must go on, and it must be able to go back. One idea has been worked out: between the good shape and the lost one there is a third form. It has no activity, and it turns back into the good one in the cold. Good and idle form are in an equilibrium that shifts with the temperature [@daniel2013]. With this, enzymes can have a true best temperature of their own, and on top of it the race of this section. There are simpler reasons besides. Warm water holds less oxygen, and PPO needs it. And a hot test can use up its substrate before the clock is read.

::: figure fig:cut-six-tops {fig=e3-06-six-best-temperatures width=0.95}
Best temperatures from six papers, as measured [@tao2013jackfruit; @oktay1995; @rayan2020; @unal2007; @martins2014; @efsa2026bromelain]. The tests had different substrates and different times, so this is no ranking of the fruits.
:::

What remains of the race? It is right where the loss is what you see: in a long test, in a hot one, in a tin. Below that a paper's best temperature is a report about a test, with this substrate, this pH and this time. So read the line below the table before you read the number in it.

And the last answer to the prediction: at 90 °C the browning stops soon, while the slice in the room goes on. In our model half of the enzyme is gone after 50 seconds. How much brown is made in this short time? The model gives a strange answer. It says that the enzyme works about 50 times as fast as in the room before it is lost, and this would be as much quinone as an hour in the room makes. The paper on the banana speaks against this, because its enzyme is slower above 30 °C and not faster. So here the model must not be trusted, and somebody has to measure it. One more thing decides: how fast the heat comes in. The inside of a thick piece stays in the dangerous middle for minutes, and it can get *browner* than without heat.

::: check chk:cut-race
1. Which of the two energies would you have to know if you want to say how long a tin must be heated to end the enzyme?
2. A shop sells an enzyme "with its optimum at 65 °C". Which question do you ask before you use it for a whole night?
3. Suppose that $E_\mathrm{a}$ and $E_\mathrm{d}$ were equal. What would @eq:cut-optimum say about the share that is left at the top?
4. An enzyme has half of its activity at 50 °C compared with 30 °C. You cool it to 30 °C and measure again. Which two results are possible, and what does each of them tell you?
:::
