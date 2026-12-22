---
title: One tablet, many answers
---

@fig:man-iodine-by-laboratory shows all the results. Each laboratory has its own row, and the rows stand in the order of the means.

::: figure fig:man-iodine-by-laboratory {fig=f3-11-iodine-by-laboratory width=1}
The iodine in one powder, 30 results from 11 laboratories. The band is the certified value of NIST with its range for 95 percent, 130.9 ± 6.5 mg/kg. Data: [@phillips2016, Table 2 and page 6].
:::

Look at one row first. The dots stand close together, in L118 so close that they touch. Then look from row to row. Some groups do not meet at all. L115 and L118 both repeat themselves within 3 mg/kg, and there is a gap of 14 mg/kg between the highest result of the one and the lowest of the other. L137 is far away from everybody.

A trial like this has a name.

::: definition def:man-trial (Interlaboratory trial) {lean="none: a word for a plan of work, with nothing to prove"}
In an **interlaboratory trial** many laboratories measure the same quantity in the same material. None of them knows the results of the others before all have reported.
:::

There are two reasons to make one. If all laboratories must follow the same written method, the trial tests the method. If each uses its own, as here, it tests the laboratories. You can also learn something from it as a reader of reports, and that is the use of this chapter.

## Is it the same powder? {#sec:man-same-powder}

Before you blame the laboratories, ask about the bottles. If one of them had more iodine in it, the laboratory that got it would be right with a high result. @fig:man-way-of-a-sample follows the powder from the maker to the report.

::: figure fig:man-way-of-a-sample {fig=f3-11-way-of-a-sample width=1}
The way of a sample, from one large heap to many reports. At each arrow something can go wrong. The first two are the work of the sender, and a sender can test them.
:::

Whoever sends the samples has to make sure that the bottles are equal. All tablets come from one large batch, and the bottles are filled from it. Then some bottles are taken out by lot and analysed. For a certified value NIST tests at least six samples and takes two portions from the same package, so that the stated uncertainty contains the differences between the packages [@phillips2016, page 4]. For our tablets that is the 6.5 mg/kg. Two bottles may differ by some mg/kg, then. But L118 and L137 lie 63 mg/kg apart. The powder did not do that. It happened in the laboratories.

## What a laboratory brings with it {#sec:man-what-a-house-brings}

What is different from house to house? The balance, the flasks, the hands. The solution with a known amount of iodine that the instrument is compared with. The way to get the iodine out of the powder. In this trial some used hot acid, some microwaves, some a solvent, and there were four kinds of instrument at the end [@phillips2016, page 7].

Iodine makes it hard. In acid a part of it can turn into hydrogen iodide, which is a gas, and leave the vessel. It can stick to the wall of some vessels. And traces of one sample can stay in the instrument and come out with the next one. The report names all three [@phillips2016, page 7].

Now think of one laboratory in which each time a tenth of the iodine leaves with the acid. All three of its results are a tenth too low, and they agree. This is the push that all readings share, from @sec:sca-shared-push. One laboratory cannot see its own push. When you put many laboratories side by side, you see how large such pushes are. @fig:man-three-views has this idea in three pictures.

::: figure fig:man-three-views {fig=f3-11-three-views-trial width=1}
A trial in three views. (a) One powder goes into many bottles. (b) Each laboratory has a crowd of its own, and each crowd has its own middle. All results are simulated. (c) The square of the whole scatter is the sum of two squares. The next section derives it.
:::

What happened at L137? This laboratory also measured the second sample of the trial, a dry cat food. It found 30.5 mg/kg there, and the value of NIST is 3.2.

::: example ex:man-l137 (A factor, or an offset?)
Does one simple mistake explain both results of L137?

*A wrong factor*, for example in a dilution, multiplies each result by the same number. In the tablets the result is $204.3/130.9 = 1.56$ times the value of NIST, and in the cat food $30.5/3.23 = 9.4$ times. These two are not the same.

*An offset*, for example iodine from a dirty vessel, adds the same amount to each result. In the tablets it would be $204.3 - 130.9 = 73$ mg/kg and in the cat food $30.5 - 3.2 = 27$ mg/kg. That is not the same either.

So it was neither of the two, or both at once, or something else. The report gives no reason, and we do not know it. But look at the repeats: 202, 204 and 207. Three portions were weighed out, and the unknown cause was in all three.
:::

::: check chk:one-tablet-many-answers
1. A factory sends one sample to its own laboratory every day for a month. Is this an interlaboratory trial?
2. A sender fills 40 bottles from a large barrel without mixing it. What can the trial show then?
3. In a trial with the same written method for all, ten laboratories find 12 percent too little. All agree. What do you conclude?
4. L139 found 101, 112 and 97 mg/kg in the tablets, and 2.8 mg/kg in the cat food. NIST has 130.9 and 3.23. Does a factor explain both, or an offset?
:::
