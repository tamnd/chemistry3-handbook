---
title: Look for the cause
---

Before any calculation, one word needs its meaning.

::: definition def:odd-outlier (Outlier) {lean="none: a word for a place in a set, with no fixed border"}
An **outlier** is a reading that lies far from most of the others of its own set.
:::

That is how statisticians use the word [@anscombe1966, page 141], and it says only where the reading lies. It does not say that the reading is wrong, and it does not say how far is far. So an outlier is not a verdict. It is a question: what happened here? @fig:odd-three-views shows the flour with one possible answer.

::: figure fig:odd-three-views {fig=f3-10-three-views-outlier width=1}
One outlier in three views. (a) What could have happened: the last of these flasks holds another sample than its label says. The flasks are a drawing, and nobody knows if the flour had such an accident. (b) The crowd of the 24 results, on a scale where each step is a factor of 2. (c) What one value does to the mean. Data: [@possolo2015, example E22].
:::

## Causes leave traces {#sec:odd-causes}

A calculator cannot answer this question. The notebook often can. @fig:odd-causes shows five causes, and each of them leaves its own trace.

::: figure fig:odd-causes {fig=f3-10-causes-of-a-far-value width=1}
Five causes of a far value and the traces that they leave, and a sixth case without a trace. All numbers are made up.
:::

*A slip of the pen.* Two digits change places, or the point moves. The display of the instrument had the right number, so an instrument with a memory or a printer still has it. Look there first.

*A mishap in the run.* A bubble leaves the tip of the burette, a drop runs down the outside of the flask, a filter tears. The chemist sees it at that moment, and one hour later nobody remembers. The trace exists only if it was written down at once.

*The wrong sample.* Two flasks have changed places. Then there are two strange values and not one, each where the other belongs. If you find one far value in one set, look for its partner in the next set.

*The instrument.* It was cold, or it had drifted. Then the known standard, read before and after, is off as well.

*The thing itself.* This is the cause that people forget. One spoon of ore can hold a grain of gold, and the spoon beside it none. Then the far value is true, and to strike it out is to throw the gold away. The trace: a second analysis of the same piece gives the far value again.

And there is chance. The bell has no end on either side, so good work now and then gives a far reading. Chance leaves no trace.

## The story of the moved point {#sec:odd-moved-point}

Is 28.95 a slip of the pen? The idea is tempting. In @fig:odd-shifted-point a chemist reads 2.895 and writes 28.95.

::: figure fig:odd-shifted-point {fig=f3-10-shifted-point width=0.8}
How it could have been. We made up this instrument and this page. Only the 28.95 is in the table of the committee.
:::

::: example ex:odd-point (What the point is worth)
How much does it matter if you repair the value or strike it out?

The 24 results add to \qty{102.73}{\micro g/g}, so their mean is $102.73/24 = 4.28$. Without the 28.95 the other 23 add to 73.78, and their mean is $73.78/23 = 3.208$. With 2.895 in its place the sum is 76.675, and the mean is $76.675/24 = 3.195$.

So the two ways differ by about 0.01 µg/g. The 23 results scatter with $s = 0.69$, so their mean is uncertain by $0.69/\sqrt{23} = 0.14$, more than ten times as much. The repair wins nothing. It has a price, though: a 2.895 in the table looks like a measurement, and it is a guess.
:::

Test the story with the table itself. A slip leaves traces, and here are two of them, which point in opposite directions.

*Against it.* No other result has three digits after the point. A 2.895 would be the only one.

*For some kind of slip.* Eighteen results have one digit after the point, and six have two. In @fig:odd-two-decimals you see that these six stand side by side, at the places 13 to 18. The 5.28 and the 28.95 are both among them. If the two far values had nothing to do with this group, how often would that happen? Take two of the 24 results by lot. There are $24 \times 23/2 = 276$ pairs, and $6 \times 5/2 = 15$ of them lie in the group of six. That is one in 18.

::: figure fig:odd-two-decimals {fig=f3-10-two-decimals width=1}
The results in the order of the table. Red-brown: the six with two digits after the point. Each step up the axis is a factor of 2. Data: [@possolo2015, example E22].
:::

So perhaps the six come from another day or another hand, although the list is said to come from the same conditions. One in 18 is no proof. We also found the clue after we had searched for one, and whoever searches long enough finds something (@pit:fit-looking-for-shapes). But it tells you what to ask first, if you could still telephone the laboratory: who wrote down these six?

## A cause that was nearly caught {#sec:odd-second-look}

The magnesium rod of Chapter 3 has a lone value too, and there we know more.

::: example ex:odd-magnesium (The lone 0.082)
The 100 results of the rod have the mean 0.0678 percent and $s = 0.0030$ percent. One result is 0.082. It is $(0.0820 - 0.0678)/0.00304 = 4.7$ standard deviations too high. Was this spot of the metal rich in magnesium, or did the chemist misread the instrument?

Each spot was analysed twice, once in each round. So ask the metal again. The first round gave 0.072 for this spot, and that is 1.4 standard deviations above the mean, nothing special. A rich spot would have been rich in both rounds.

Now take the difference of the two results, first minus second, for all 50 spots, as in @fig:odd-magnesium-pairs. The second round came out lower, by 0.0022 percent on the average. At our spot it came out higher, by 0.010. No other of the 50 differences is so far from the rest.
:::

::: figure fig:odd-magnesium-pairs {fig=f3-10-magnesium-pairs width=0.9}
First round minus second round at each of the 50 spots, in thousandths of a percent. The arrow marks the mean. The spot with the 0.082 is the lone dot at the left end. Data: [@youden1984, Table 6].
:::

William Youden, who tells the story, thinks that the chemist misread the instrument. He strikes the value out, and only the 0.072 is left for this spot [@youden1984, pages 43 to 45]. He has no proof, but he has a reason that does not depend on the wish for a small $s$. A second look at the same spot is the best tool that a chemist has here. So keep what is left of a sample until the numbers are understood.

## Write the rule first {#sec:odd-rule-first}

Suppose that you titrate, and a bubble leaves the tip of the burette. The volume comes out 0.4 mL too large, so you strike it out, with the bubble as the reason. Two runs later there is a bubble again. This time the volume fits the others. Do you strike it out?

If you keep it, then the bubble was not your reason. The number was. You struck out what you did not like and gave the bubble as an excuse. In @fig:odd-rule-before you see the same work in two notebooks.

::: figure fig:odd-rule-before {fig=f3-10-rule-before width=1}
Two notebooks with the same six titrations, all numbers made up. Left: the rule stands above the data, and it takes both runs with a bubble. Right: no rule, and only the run that looks wrong goes.
:::

On the left a run is dropped for its cause, and nobody looks at its number. On the right the number decides. A notebook that is kept in this way shows less scatter than the work had. So there is a test for your reason. **Would you also have struck the reading out if it had come out in the middle?** If the answer is no, you have no reason yet.

A rule about a cause, written before the measurement, passes this test by itself. For example:

- A run with a bubble does not count.
- The first reading after the instrument is switched on does not count.
- If two readings differ by more than 0.2 mL, a third one is made, and all three count.

Such rules are part of the method, like the size of the flask.

And if you find no cause? Then you have to live with the far value, and opinions differ. A handbook of the American bureau of standards, written for laboratories, says that a value with a trustworthy explanation should go, and that a value without one should rather stay in the mean. It adds that some experienced people would never strike one out, and others would, because one bad value can do more harm than the loss of a good one [@natrella1963, page 17-1]. All agree on one point. The value is recorded in every case. Draw one thin line through it, so that it can still be read, and write the reason beside it.

::: pitfall pit:odd-silent-repair (The silent repair)
Never change a number in a table because you are sure what was meant. Write a remark: "28.95 as printed, perhaps 2.895". A reader can then judge. A repaired number without a remark cannot be found again, not even by you.
:::

::: check chk:look-for-the-cause
1. In a set of copper results one is far too high. In the next set of the same day one is far too low. Which cause do you look for first?
2. A student writes: "24.60 mL, outlier, not used." What is missing?
3. Somebody finds 0.3 g of gold in one bag of river sand and none in nine others. Should the one bag be left out of the mean?
4. A rule says: "Each reading that lies more than 0.2 mL from the mean is dropped." It was written before the work. Is it as good as the rule about the bubble?
:::

For 28.95 there is no notebook, no second look and no rule. All that is left is the list of numbers. Then the first job is to see the heap as it is without its far values, and for that we need another middle than the mean.
