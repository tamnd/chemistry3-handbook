---
title: Wrong Ideas about Tests
---

For the first two ideas we looked for a study and found none. That people think so is a guess of the writer. For the third one there are studies.

::: misconception mis:vad-good-name (A good machine needs no test)
It has a famous name, it cost more than a car, and it has a certificate. So its numbers are right, and testing it would be an insult.

A machine answers the question that it is asked: how much light arrives at this moment. It does not know that somebody filled up the wrong solvent, that the standard is a year old, or that the filter holds something back. In @sec:vad-hot-day the machine was perfect, and the caffeine was missing.

And even inside the machine things move. The column in @fig:vad-old-column came with a certificate, too. It was true on the first morning.

*A better sentence:* "The name tells me which machine I have. This morning's test tells me what it can do today (@sec:vad-morning-test)."
:::

::: figure fig:vad-good-name {fig=a3-13-misconception-good-name width=0.9}
A machine with a gold star, a perfect line and a wrong number. The error came in before the machine, with the filter.
:::

::: misconception mis:vad-high-r2 (A high R² proves the method)
0.9999 is almost 1, and 1 is perfect. So the method is 99.99 percent right.

Do a small sum. Take a line of standards with $R^2 = 0.9999$, and use it for a tea that loses a tenth on the filter. The result is 10 percent too low. Now make the standards worse, so that $R^2$ falls to 0.999. The result is still 10 percent too low. The two numbers have nothing to do with each other (@fig:vad-line).

And $R^2$ is not a share of truth. It compares the scatter around the line with the whole spread of the points. Take the points farther apart and it rises, though nothing got better (@sec:fit-other-range).

*A better sentence:* "The line is straight for pure standards. What happens to my sample I learn from a known addition (@sec:vad-known-addition)."
:::

::: misconception mis:vad-repeats-make-true (If I repeat often enough, the mean becomes true)
One reading can be wrong, but the mean of a hundred must be right.

Students in their first year of physics often see readings in one of two ways: each one as a point by itself, or all together as a set with a mean and a spread [@buffler2001]. We read only the abstract. The second way is the better one, and it can lead into a new trap. The spread shows how far the readings lie *from each other*. It does not show how far all of them lie from the truth.

Look at @fig:vad-clouds. If a group repeats, its dot comes nearer to the slanted line. It does not come nearer to the crossing in the middle. A weak standard stays weak a hundred times. Repeats shrink $s_\text{in}$, and they cannot touch $s_\text{between}$.

*A better sentence:* "Repeats tell me how much I scatter. Whether I am right, somebody else's standard must tell me (@sec:vad-two-numbers)."
:::
