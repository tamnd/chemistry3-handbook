---
title: Wrong Ideas about Noise
---

## Three wrong ideas {#sec:noi-wrong-ideas}

What do students think of a mean? This has been studied. In one study of first-year students of physics, most got better at taking and working out data during a laboratory course, but only about 20 percent showed the understanding that one needs to compare two sets of data [@volkwyn2008]. Another study describes two ways of thinking. For some students each reading is a point by itself, and one of them is the right one. For others the readings are a set, and only the whole set says something [@buffler2001]. We read the summaries of both papers and not the whole of them. For the second and the third idea below we have no study. That people think so is a guess of the writer.

::: misconception mis:noi-more-is-truer (The more repeats, the truer the result)
A thousand readings must be better than ten. For the *scatter* this is right. But the mean of a thousand readings goes to the place where the instrument points, and nobody has said that this is the true place. If the blank was dirty, all thousand readings have the dirt in them (@fig:noi-steady-and-wrong). The mean becomes steady, and it looks trustworthy. It is a wrong number with many good digits.

*A better sentence:* repeats remove what changes from reading to reading, and they keep what does not (@sec:noi-neighbours). With a drift they even make it worse (@sec:noi-when-to-stop).
:::

::: figure fig:noi-steady-and-wrong {fig=a3-02-misconception-always-repeat width=1}
The mean of all readings so far, up to the thousandth. It settles down, and it settles at the wrong height. Simulated, with a true value of 50 and a blank that was 2 too low.
:::

::: misconception mis:noi-bad-instrument (Noise means that the instrument is bad)
A good instrument should give a line without fur. But the rain on the roof falls on a perfect detector too. A display that *never* trembles should make you ask. Perhaps a program has smoothed it, or the last digits were cut off, or the instrument has only a few steps for its numbers.

*A better question:* how large is the noise beside the root of the count? If it is near the root, the noise is that of the counting itself. Then only more counts help: more light, more time, or a detector that misses fewer photons (@sec:noi-root).
:::

::: misconception mis:noi-smooth-is-sure (A smooth line is a sure line)
The eye trusts a calm curve. But a filter does not add a photon. It takes the noise away, and with it a part of each narrow peak. And after the filter you cannot see any more how much noise there was.

*A better habit:* look at the raw record first, and ask of each smooth line how wide its window was (@sec:noi-smooth, @sec:noi-no-new-light).
:::
