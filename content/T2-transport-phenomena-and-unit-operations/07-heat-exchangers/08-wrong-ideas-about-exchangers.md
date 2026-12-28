---
title: Wrong ideas about exchangers
---

Four ideas come up again and again, and each of them has a test that needs a pencil and nothing else.

::: misconception mis:hxr-middle (Two streams meet in the middle)
**The idea.** Equal streams of 60 and 20 °C can never get past 40 °C, whatever you build.

**Why it feels right.** Two cups that are mixed do end in the middle. And the heat stops when the temperatures are equal.

**What is wrong.** The streams must be equal *at the same place of the wall*. The exits of a counter-flow exchanger are at opposite ends, so nothing makes them equal (@fig:hxr-error-middle-temperature). The middle is the limit for co-flow only (@sec:hxr-against).

**A test.** Do run 2 of @lab:hxr-beat-the-middle with a pencil. Two portions are enough to pass the middle.
:::

::: figure fig:hxr-error-middle-temperature {fig=t2-07-error-middle-temperature width=1}
The temperature that the cold stream reaches, against the size of the wall. The idea of the middle, crossed out, is right for co-flow. Counter-flow passes it at one transfer unit. Computed for equal streams of 60 and 20 °C.
:::

::: misconception mis:hxr-thicker (A thicker wall is always worse)
**The idea.** The wall is in the way of the heat. So make it as thin as you can, at any price.

**Why it feels right.** Each layer adds a resistance, and the wall is the layer that you see.

**What is wrong.** The sum has two more parts, and mostly they are larger (@fig:hxr-error-thicker-is-worse). With air on one side, a wall of 5 mm is as good as a wall of 0.5 mm, and it lasts longer. A wall that leaks after a year is the worst of all.

**A test.** Compute $U$ for 1 and 2 mm of steel, once with water on both sides and once with air on one. The answers are in @sec:hxr-money.
:::

::: figure fig:hxr-error-thicker-is-worse {fig=t2-07-error-thicker-is-worse width=1}
The heat that still goes through, against the thickness of the steel. With fast water on both sides thickness matters. With air on one side the line is flat. Computed, with 100 % for a wall without thickness.
:::

::: misconception mis:hxr-hotter-is-better (A hotter stream makes a better exchanger)
**The idea.** The exchanger gives more heat with hotter water, so it works better.

**Why it feels right.** The heat does grow. In @lab:hxr-real-steps it grew nearly three times on the cold day.

**What is wrong.** The heat is $UA$ times the step. The hotter stream makes the step larger, and $UA$ stays. The share of heat that comes back is a matter of the units only (@sec:hxr-units).

**A test.** Look at the three rows of @lab:hxr-real-steps with the same flow. The heat goes from 209 to 596 W, and the share goes from 0.91 to 0.90.
:::

::: misconception mis:hxr-heat-is-temperature (Heat and temperature are one thing)
**The idea.** A stream of 74 °C has more heat than a stream of 40 °C, so it can warm the other one to 74 °C.

**Why it feels right.** In daily speech "hot" and "much heat" are nearly the same. Students of engineering also mix up heat, energy and temperature, and some still do so after a course [@prince2012].

**What is wrong.** A temperature belongs to a place, and heat is what crosses the wall. How far a stream is warmed depends on the two flows and on the wall as well (@sec:hxr-units). In @ex:hxr-units the same hot milk warms one stream to 67 °C and a stream of double size to 39 °C only.

**A test.** Think of a thin stream of boiling water that runs along a full river. How warm does the river get?
:::

For the first three ideas we found no study that we could read in full. They are our own guess at what goes wrong. Of the study behind the fourth one we read the abstract only.

::: check chk:wrong-ideas-about-exchangers
1. Which of the four ideas is behind this sentence: "On cold days our heat recovery is at its best, because it gives the most heat"?
2. A friend says: "The hot water leaves with 30 °C, so the cold water cannot have more than 30 °C." What do you draw for your friend?
:::
