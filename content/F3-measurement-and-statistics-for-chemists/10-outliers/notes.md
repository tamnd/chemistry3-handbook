---
title: Notes
---

## History

::: note {for=history}
In 1805 Legendre advised his readers to drop a point when its residual comes out too large. How large is too large, he did not say [@farebrother2023]. A hundred and fifty years later people at the National Bureau of Standards in Washington worked on it from several sides. In 1952 Lieblein computed what the best two of three are worth, after Youden had asked [@lieblein1952]. In 1963 the bureau printed a handbook for laboratories with a whole chapter on far values. It has a warning in it: the only sure way to avoid publishing any "bad" results is to throw away all results [@natrella1963, page 17-2].
:::

The test of this chapter is from a paper by Frank Grubbs of 1950. We did not read that paper. We took the formula and the numbers that we compared with from two pages of NIST [@nistgrubbs]. For the limited vote of @lab:odd-flour we followed the description of NIST and wrote our own program. We did not read the paper of the committee or the book of Huber. Of the survey among chemistry students we read only the summary [@johansen2020].

## One open question

What happened to the 28.95? The list of the 24 results was printed by a committee in 1989, and we know it from the book of NIST that took it over. If the committee knew more, its own paper could say so. We did not get to read it. If you can, tell us.

A larger question has no single answer. An instrument that measures every second makes tens of thousands of values in a day, and nobody can look at each of them. A program has to sort them. When may it throw a value away, and when must it call a person? The satellite of @fig:odd-ozone had a good rule for this: mark, and keep.

## Where it goes

Chapter 9 has a rogue in a line, and all that you learned here holds for its residuals too. In Chapter 11 the readings are whole laboratories, and one of them stands far from the others. There the question returns: is it wrong, or is it the only one that is right? Volume F8 treats methods in which each value has a vote that shrinks when it lies far out. NIST used one of them for the flour, and you can do it by hand in @lab:odd-flour.

## Other books

The handbook of statistical methods by NIST is free on the web. It has a page on what far values are [@nistoutliers] and one on the test of Grubbs, with an example that you can compute again [@nistgrubbs]. Youden wrote his small book for schools, and the story of the magnesium rod is only one of many good ones in it [@youden1984]. Example E22 of NIST's guide treats the flour in two pages. It is harder than this chapter [@possolo2015].

## Talk about it

1. A skating judge gives 9.9 to a skater from his own country. Suppose that the rules drop the highest and the lowest mark of each skater before the mean is taken. Is this fair? How does it differ from dropping the reading that you do not like?
2. A friend says: "I repeated the experiment until it worked." Which question do you ask, and what should stand in the notebook?
3. Who should decide about a far value, the person who did the work or somebody who does not know what result is hoped for?

And one thing to show, with a die and a sheet of paper. Take readings of a thing whose true value is zero: one or two counts as $-1$, three or four as 0, five or six as $+1$. Ask a friend to take the best two of three throws, and use all three yourself. After twenty rounds add up the squares of both answers. @ex:odd-best-two tells you what to expect, and your friend will not believe it.
