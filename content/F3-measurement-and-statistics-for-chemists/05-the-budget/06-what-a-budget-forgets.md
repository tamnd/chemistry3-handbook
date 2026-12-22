---
title: What a budget forgets
---

A budget is a list, and somebody wrote it. It holds the doubts that this person thought of. What about the others?

You cannot write down a doubt that you have not thought of. But you can find out that one is missing. First look at a case where it took twenty years.

## Two parts in a thousand {#sec:bud-millikan}

In 1913 Robert Millikan published his value for the charge of the electron. You know the drops of oil from Volume P1 (@sec:nuc-size-of-the-charge). His table has 58 drops, and they agree so well that their scatter leaves a doubt of only one part in 3000.

He did not believe this number for a moment. "It would be erroneous to infer" that the charge is known so well, he wrote, because four factors go into all drops alike [@millikan1913, p. 140]. He names them (@fig:bud-millikan-drop), and he gives each a limit:

- how strongly the air holds back a drop, which is called the viscosity of the air: at most 0.1 percent;
- the distance between the two plates, 16.00 mm to within 0.01 mm: a little less than 0.1 percent;
- the voltmeter: a little less than 0.1 percent;
- the distance between two hairlines in the telescope: at most 0.1 percent.

::: figure fig:bud-millikan-drop {fig=f3-05-millikan-drop width=0.9}
Where the four doubts sit. A drop of oil falls through air between two plates, and a voltage pulls it up again. An observer takes the time from one hairline of the telescope to the other. All 58 drops went through the same air, between the same plates. Not to scale.
:::

Then he takes the root of the sum of the squares, as we did. Four lines of 0.1 give $\sqrt{4} \times 0.1 = 0.2$ percent. His result is 4.774 ± 0.009 in the unit of that time, $10^{-10}$ of an electrostatic unit. It is a model of a budget. He saw that repeating would not help him. He looked for the shared pushes, named them, and gave each a size and a reason.

Today the value is 4.803 [@codata2022]. The gap is 0.61 percent, three times his whole uncertainty (@fig:bud-millikan-budget). What went wrong?

::: figure fig:bud-millikan-budget {fig=f3-05-millikan-budget width=0.95}
The budget of 1913 and what it missed. (a) The four lines, their total and the gap to the value of today, all in percent. (b) The value of Millikan with his range, and the value of today. Data: [@millikan1913, p. 140], [@codata2022].
:::

## Five roads and one ditch {#sec:bud-five-viscosities}

The doubt sat in the first line. Millikan knew that the viscosity of the air is the delicate point, and he had it measured with all care. He found five results that he trusted, from five sorts of apparatus, and he brought them all to 23 °C [@millikan1913, pp. 113 and 114].

| Who, and when | How | Viscosity, $10^{-5}$ Pa s |
| ------------------------- | --------------------------------- | -------- |
| Rapp, 1913 | flow through a narrow tube | 1.8227 |
| Gilchrist, 1913 | turning cylinder, steady | 1.8257 |
| Hogg, 1905 | swinging cylinder | 1.8227 |
| Tomlinson, 1886 | swinging pendulum | 1.8258 |
| Grindley and Gibson, 1908 | flow through a wide pipe | 1.8232 |
| **mean** | | **1.8240** |

The largest is only 0.17 percent above the smallest. So he wrote that the viscosity is known to somewhat less than one part in 1000. Would you have written anything else?

Now go backwards. The charge depends on the viscosity as its power 3/2. If all of the gap came from there, the true viscosity would have to be larger by the factor $1.0061^{2/3} = 1.0041$. This gives $1.8314\times10^{-5}$ Pa s. Look for it in @fig:bud-five-viscosities. All five results lie on one side of it.

::: figure fig:bud-five-viscosities {fig=f3-05-five-viscosities width=0.9}
Five values for the viscosity of air at 23 °C, as Millikan listed them, with the limit of 0.1 percent that he gave to their mean. The dashed line is the value that the charge of today asks for. Data: [@millikan1913, pp. 113 and 114]; the dashed line is computed.
:::

That was the reason. In the 1930s people measured the charge on another road, with X-rays, crystals and the current that takes silver out of a solution. They got 4.802, and the oil drops did not fit. After a long search the fault was found in the viscosity. The value that Millikan used in the end rested almost entirely on the work of one of his students, who had made "a rather subtle experimental error" [@nistcharge2026]. With a corrected viscosity the drops gave the same charge as the crystals.

Why did five roads agree on a wrong value? Nobody can say for sure today. But there is a danger that you can feel in yourself. When a new result agrees with the old ones, you stop searching for faults. When it does not, you go on. In this way results can lean on each other although no wire connects them.

## Three tests {#sec:bud-three-tests}

What would have shown the missing line earlier? There are three tests, and each of them is blind to something.

**A known value.** You do your work on a thing whose value you know, and look if it lies inside your range. This chapter has done it all the time. @fig:bud-known-value-inside collects the four results. If the known value lies outside, by two or three times your $u$, a line is missing or too small.

::: figure fig:bud-known-value-inside {fig=f3-05-known-value-inside width=0.9}
Four results of this chapter with one standard uncertainty on each side, and the value of the table for each (dashed). Water by the opening, water after the test with the coins, salt water on its own, and salt water against water. Displays: simulated.
:::

But a known value inside is not a certificate. A wide range catches it even when half of the budget is nonsense. The first result in the picture holds the table value inside, and the scale was off by 1.45 percent all the same.

**The scatter against the budget.** Some lines change from one repeat to the next, like the hand. Others stay, like the marks. Add the squares of only those that change. That is the scatter that the budget foretells for your repeats. Now compare it with the $s$ that you find.

Think of a kitchen jug that is filled to its mark ten times. The budget says that the eye can place the water to 0.9 percent, and that all other lines stay as they are. In @fig:bud-scatter-against-budget are three simulated runs of ten. In the first, the scatter fits and the known value is inside. In the second, the ten results scatter by 2.2 percent. Something changes from filling to filling that is not in the list, perhaps the water that stays on the wall. In the third, the scatter is fine and all ten are 5 percent off. Here a line is missing that does not change, and no repeat will ever show it.

::: figure fig:bud-scatter-against-budget {fig=f3-05-scatter-against-budget width=1 interactive=scatter-against-budget}
Ten results against one budget, in percent from the known value (dashed). The short bar is the scatter that the budget foretells, and the long bar is its total for the mean. (a) All fits. (b) Too much scatter. (c) Too far away. Simulated.
:::

An $s$ that is much *smaller* than foretold is news too. Either your hand is better than you thought, or it has begun to aim at the last number.

**Another road.** The same thing is measured in a way that shares as little as possible with the first. This is what caught the oil drops. A second person with the same tools shares nearly everything. A second method shares little, and it costs the most.

| What you see | What it says |
| ------------------------------------ | ------------------------------------------------ |
| known value inside, scatter as foretold | no sign of a missing line; go on |
| scatter much larger than foretold | a line is missing that changes each time |
| scatter fine, known value outside | a line is missing that stays |
| scatter much smaller than foretold | the line of the hand is too large, or the hand aims |
| two roads disagree | a line is missing in one of them, or in both |

And what if a test fails? The cheap way is to make the largest line longer until everything fits. Then you have a budget that agrees with your result, and it says nothing any more. The honest way is to look for the line. If you do not find it, write the gap itself into the budget, as we did with the rod, and tell your reader that you do not know its cause.

::: check chk:what-a-budget-forgets
1. Millikan gave limits of 0.1 percent and added them as squares. Treat each as a flat shape. How large is his standard uncertainty then, and how many of them is the gap?
2. Ten fillings of a jug scatter by 0.9 percent, as foretold. Which of these is still possible: a wrong mark, a wrong scale, an eye that is always too high?
3. Your result has the known value inside, and your friend's has not. Is yours the better measurement?
4. Two laboratories measure the same water with the same model of instrument and agree. Which test is this, and what is it blind to?
:::
