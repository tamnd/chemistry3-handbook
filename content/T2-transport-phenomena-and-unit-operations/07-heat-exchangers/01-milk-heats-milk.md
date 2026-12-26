---
title: Milk heats milk
---

Two streams of equal size stand at the two ends of a wall. The hot one has 60 °C and the cold one 20 °C. You have one choice before anything flows: do they start at the same end or at opposite ends?

## Together {#sec:hxr-together}

Let them start at the same end. This is called *co-flow*. At the entrance the step between them is 40 K, and much heat goes over. The hot stream cools, and the cold one gets warmer. So the step becomes smaller with each metre. After some metres one has 45 °C and the other one 35 °C. After many metres both have 40 °C, and nothing more happens.

::: figure fig:hxr-two-ways-through-one-pipe {fig=t2-07-two-ways-through-one-pipe width=1}
Equal streams of 60 and 20 °C along the same wall. Left: they start together and meet at 40 °C. Right: they run against each other, and the cold stream leaves warmer than the hot one leaves. Computed for a wall of three transfer units (@sec:hxr-units).
:::

This is the middle that everybody expects. The left half of @fig:hxr-two-ways-through-one-pipe shows it. A longer wall does not help, because the last metres have no step left.

## Against each other {#sec:hxr-against}

Now turn one of the streams round. The cold water enters where the hot water leaves.

::: definition def:hxr-counter-flow (Counter-current flow) {lean="none: a definition"}
Two streams are in **counter-current flow** when they run along the two sides of the same wall in opposite directions. We say *counter-flow* for short.
:::

Follow the cold water. When it enters, it meets hot water that is nearly used up. This water has perhaps 30 °C, but 30 is more than 20, so the cold water gets warmer. A metre further it has 25 °C, and it meets water of 35 °C. Each metre brings it to hotter water. At its exit it meets the fresh hot stream of 60 °C. So it can leave with 50 °C, while the hot stream leaves with 30 °C (@fig:hxr-two-ways-through-one-pipe, right).

*The cold stream leaves hotter than the hot stream leaves.* No rule is broken by this. At each single place the heat goes from the hotter water to the colder one. The two exits are not at the same place, so nobody compares them there.

This is the answer to the question of the first page. With a longer wall the cold water gets to 56 °C, then to 58 °C, and so on. It comes as near to 60 °C as you are willing to pay for, and it never passes it. There is no place where it could take the last step, because nothing hotter than 60 °C is there.

::: figure fig:hxr-slide-the-area {fig=t2-07-hxr-slide-the-area width=1 interactive=hxr-slide-the-area}
The two temperatures along the wall for both directions. On screen one slider changes the area of the wall and one changes the flow of the cold water. Look for a setting in which co-flow wins. Computed.
:::

## The step stays alive {#sec:hxr-step}

Why does the direction change so much? Look only at the step, without the temperatures (@fig:hxr-step-stays-alive).

::: figure fig:hxr-step-stays-alive {fig=t2-07-step-stays-alive width=1}
The step between the two streams along the wall, for the same streams and the same wall. In co-flow it starts at 40 K and dies. In counter-flow it is 10 K everywhere. Computed.
:::

In co-flow the first metre does nearly all the work, and the last metre is only steel. In counter-flow each metre does the same work. The step is small, but it is there from one end to the other. This picture will come back in several chapters. *Do not spend the whole difference at once. Spread it.*

::: example ex:hxr-dairy (Who pays for hot milk?)
In a dairy one kilogram of milk in each second goes from 4 to 74 °C. The heat capacity of milk is about 3.9 kJ/(kg K). How much heat must the dairy buy, if 80, 90 or 95 % of it comes back from the hot milk?

*All of it.* The milk has $C = 1\times3.9 = 3.9$ kW/K, and the heat is $3.9\times70 = 273$ kW.

*With an exchanger.* If 90 % comes back, the cold milk is warmed by $0.90\times70 = 63$ K, up to 67 °C. The heater does the last 7 K, and this costs $3.9\times7 = 27$ kW.

*The step.* The hot milk comes with 74 °C and meets milk of 67 °C. At the other end it has $74 - 63 = 11$ °C and meets milk of 4 °C. So the step is 7 K at both ends, and it is 7 K at each place between.

| Share that comes back | Bought in kW | Step in K |
| ---: | ---: | ---: |
| none | 273 | |
| 80 % | 55 | 14 |
| 90 % | 27 | 7 |
| 95 % | 14 | 3.5 |

*Look back.* What the dairy buys is the step, times 3.9 kW/K. Half the step is half the bill. It is also half the drive for the heat, so the plates must be larger. How much larger comes in @sec:hxr-units. The hot milk leaves with 11 °C and not with 4 °C, so the dairy buys the same 27 kW a second time, as cold.
:::

These are numbers for a machine with its gauges and its rules. A dairy holds milk at 72 to 75 °C for 15 to 20 seconds [@tetrapakheat2026]. The figures of this chapter say nothing about how to treat milk at home.

## Blood warms blood {#sec:hxr-leg}

A penguin stands on ice. Its feet need blood, and the blood comes from a body that must stay warm. If it went straight down and came back with the temperature of the ice, the bird would heat the ground of the Antarctic.

::: figure fig:hxr-penguin-foot {fig=t2-07-penguin-foot width=1}
The leg of a bird as an exchanger. Warm blood goes down, cold blood comes up beside it. The foot stays cold, and the heat stays in the body. A drawing with invented temperatures.
:::

Many birds have a different way. In their legs the vessels that bring blood down lie close to the vessels that bring it back [@wikipediacountercurrent2026]. The blood on its way down gives its heat to the blood on its way up (@fig:hxr-penguin-foot). The foot gets cool blood, and the body gets its heat back. In penguins a similar set of vessels lies in the wing. The foot stays only a little warmer than the ice, and so it has little heat to lose.

## Four shapes, one idea {#sec:hxr-shapes}

In a dairy the wall is a stack of plates, with gaps of 1.3 to 1.5 mm [@wikipediaplateexchanger2026]. Richard Seligman built one in 1923 that dairies and breweries could use [@wikipediaplateexchanger2026]. A German patent for plates is older, from 1878 [@tetrapakheat2026].

::: figure fig:hxr-shell-and-tubes {fig=t2-07-shell-and-tubes width=1}
Shell and tubes, cut open. One stream goes through a bundle of tubes. The other one runs round them in the shell. The plates across the shell send it to and fro.
:::

In a chemical plant most walls are tubes. A bundle of them lies in a wide shell (@fig:hxr-shell-and-tubes). Tubes hold more pressure than flat plates, and a tube that leaks can be closed at its two ends. The price is the direction. In the shell the stream runs partly across the tubes, so it is not pure counter-flow, and a little of the gain is lost.

::: figure fig:hxr-plates-shell-spiral {fig=t2-07-plates-shell-spiral width=1}
Four shapes with one idea: two tubes one inside the other, shell and tubes, plates, and a spiral. In each of them look for the wall, and then for the two directions.
:::

The other shapes in @fig:hxr-plates-shell-spiral do the same thing with other walls. When you see a new one, ask two questions. Where is the wall? And do the streams run together, against each other, or across?

::: figure fig:hxr-check-which-direction {fig=t2-07-check-which-direction width=1}
Four pairs of curves along a wall. Heat goes from the red stream to the blue one. Two of the pairs are impossible.
:::

::: check chk:milk-heats-milk
1. Look at @fig:hxr-check-which-direction. Which two pairs cannot be, and why? Which of the possible pairs is co-flow?
2. Hot water comes in with 80 °C, and cold water of the same flow with 10 °C. What is the highest temperature of the cold water in co-flow, and what is it in counter-flow?
3. In a dairy 95 % of the heat comes back in place of 90 %. By how much does the bill for heat fall?
:::
