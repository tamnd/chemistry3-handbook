---
title: Plan a Cooling
---

**Not yet tested by a person.** The numbers were measured by the authors of the study. An AI agent took them from the open paper, and a program compares them with the page. No reader has done this lab for us yet.

## The question {#sec:snp-data-lab}

You have six melting points and a pencil. Can you write down a path of temperature that ends with form V and with nothing else? And does a melt in a real laboratory behave as such a plan expects?

::: lab lab:snp-plan-a-cooling (A path to form V) {kind=data data=cocoa-butter-cooling}

You need a pencil and graph paper. The work takes about 40 minutes. The melting points of the forms I to VI are 17.3, 23.3, 25.5, 27.5, 33.8 and 36.3 °C.

**Part 1: the plan.** Cover @ex:snp-cool.

1. Draw an axis from 15 to 50 °C and a line across for each melting point.
2. Draw a path from 50 °C to 20 °C. It may go down, wait, go up and wait again. At the end there is only form V.
3. Write on each part of the path which forms can come there and which ones melt.
4. How many degrees of error does each waiting step allow, up and down?

**Part 2: a real melt.** A group in Belgium melted one cocoa butter and cooled it in two ways [@declerck2021]. Both parts went from 65 °C to 0 °C and stayed there for 90 minutes. The part with *no rest* was then warmed in steps, with one hour at each. The *rested* part first went to 26 °C for 40 hours and back to 0 °C for 90 minutes, and then it took the same steps.

| Held at, °C | No rest: forms | Heat to melt, J/g | Rested: forms | Heat to melt, J/g |
| ---: | ---------- | ----------: | ----- | ----------: |
| 0 | α | 89.2 ± 0.9 | β | 140.3 ± 1.7 |
| 5 | α, a little β′ | 96.1 ± 2.3 | β | 147.6 ± 1.2 |
| 15 | β′, a little α | 101.8 ± 0.6 | β | 134.1 ± 5.3 |
| 25 | β′ and β | 54.7 ± 2.6 | β | 129.5 ± 0.9 |

Table: The crystals that X-rays found, and the heat that melts one gram. Each number is the mean of two runs, and the ± is one standard deviation.

5. **Read down the left side.** Which kind comes first, and in which order do the others follow? Compare with @fig:snp-stairs.
6. **Is the difference at 0 °C a real one?** The doubt of a difference is $\sqrt{s_1^2 + s_2^2}$. By how many such doubts do the two heats differ?
7. **At 25 °C the left side needs only half of the heat.** Give a reason. Do not say that the crystals are worse.
8. **Test the law.** The rested sample was not all solid at 26 °C. Take the heats at 25 °C and at 0 °C and estimate which share was still liquid. This rest got firm only later, at 0 °C. Which form did it take, and which one would it have taken in the left column?

:::

::: figure fig:snp-histories {fig=e3-03-data-two-histories width=1}
The eight heats as bars, with one standard deviation up and down. Data: Declerck and others 2021 [@declerck2021], CC BY 4.0. We drew the figure from the tables of the paper.
:::

## What came out for us

*The plan.* One good path is 50 °C, then 27 °C, then 31.5 °C, then slowly down. The first step has 13.7 °C to spare above form VI. The step at 31.5 °C may go 4.0 °C down and 2.3 °C up. The middle of the gap, 30.6 °C, would be the safest place. Other paths work, too. If you wait at 29 °C from the beginning, only V and VI are below their melting point, and VI does not come out of the melt. You need no second warming then, but you need much patience, for at 29 °C the hill for form V is still high.

*The left side.* α comes first, then β′, and β comes last. This is the order of the stairs. Nobody added anything. The warmth let the molecules move, and each kind went over into a more stable one.

*The doubt.* The difference at 0 °C is 51.1 J/g, and its doubt is $\sqrt{0.9^2 + 1.7^2} = 1.9$ J/g. That is 27 times the doubt. But there are only two runs for each number, so the doubt itself is poorly known.

*Half of the heat.* What is liquid already takes no heat to melt. At 25 °C all α is gone, and much of it has not become a solid again. The paper measured the solid share in another way, and it was below one half [@declerck2021].

*The law.* The quotient of the heats is $129.5/140.3 = 0.92$. So about 8 percent was still liquid at 25 °C. At 0 °C it had crystals of β all around it. The X-rays found only β there, although the melt with no seeds made α at this temperature. The authors, too, speak of a memory of the crystals [@declerck2021].

**What the data say.** The same cocoa butter at the same temperature, 0 °C, is α or β. The thermometer says 0 °C for both. The history makes the difference.

**What the data do not say.** They test the law only for the last 8 percent. They also do not say what a stirred melt does in ten minutes. This study waited 40 hours, and a maker of chocolate cannot.

**A trap.** The last crystal of the rested sample melted at 38 to 40 °C, and in our list form V melts at 33.8 °C and form VI at 36.3 °C. Is it a seventh form? No. The laboratory warms the sample without a stop and writes down when the *last* fat is liquid. The list has the point where *most* of a form melts. Two numbers with the same name need not measure the same thing.

**Change one thing.** Suppose that the rest is at 22 °C and not at 26 °C. The paper gives a range of 17.1 to 24.0 °C for the melting of α [@declerck2021]. What would you find after 40 hours? Say first what you are sure of.
