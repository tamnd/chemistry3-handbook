---
title: The curve
---

Libby had a doubt that he could not settle at his desk. Was there always as much carbon-14 in the air as there is today? The number of particles from space changes, the magnetic field of the Earth changes, the sea stores and gives back. Nobody has a bottle of air from the year 300 BC. Or has somebody?

## A tree is a row of bottles {#sec:old-the-rings}

A tree makes one ring in each year. The wood of a ring took its carbon from the air of that one summer, and no fresh carbon goes into it later. *So a ring is a sample of the air with a year written on it*, if you can count the rings from the bark inward.

One tree covers a few hundred years. To go further back you need overlapping trunks. A dry summer makes a thin ring, a wet one makes a thick ring, and all trees of one region share the summers. The row of thin and thick rings works like a bar code. The inner rings of a living tree fit the outer rings of a beam from an old house, and its inner rings fit those of a trunk from a river bed (@fig:old-rings-tell-the-year). In the laboratory @lab:old-rings you do this with strips of paper.

::: figure fig:old-rings-tell-the-year {fig=p10-07-rings-tell-the-year width=1}
Four pieces of wood with the same summers in them. Laid over each other, they give a row of years that is longer than any tree. The rings are invented.
:::

In this way the rings give a year for each piece of wood without any decay. With them the row reaches back almost 14,000 years. Beyond it other things take over that were laid down in layers: the mud of quiet lakes, stones that grew in caves, and corals. They are less sharp, and they reach back to 55,000 years [@reimer2020].

## What the curve shows {#sec:old-the-curve}

Now somebody measures the radiocarbon age of each ring and draws it against the true year. Many laboratories did so, for thousands of rings. The result is a curve that is renewed every few years. The one of today is called *IntCal20*. It is free, and anybody can open its file: 9,501 rows, each with a year, a radiocarbon age and a doubt [@reimer2020].

::: figure fig:old-the-curve-and-the-straight-line {fig=p10-07-the-curve-and-the-straight-line width=1}
The curve IntCal20 against the line that a constant air would give. Below, a piece of 500 years. Drawn from the file of the curve.
:::

Two things strike the eye in @fig:old-the-curve-and-the-straight-line. *On the large scale the curve leaves the line.* Wood that grew 8,000 years ago has a radiocarbon age of about 7,180. So the air of that time held more carbon-14 than Libby's rule assumes. Someone who takes the radiocarbon age for a time is wrong by about 800 years there. *On the small scale the curve is full of waves.* It goes up and down and does not care that a ruler should run one way only.

::: definition def:old-calibration (Calibration of a radiocarbon age) {lean="none: a definition"}
**Radiocarbon calibration** turns a radiocarbon age into years. One lays the measured age, with its doubt, on a curve of samples whose years are known without radiocarbon. The result is a range of years with its probability. It carries the letters "cal": *cal BC*, *cal AD*, or *cal BP*, which counts back from 1950.
:::

The word is the one from the balance and from the pH meter, and so is the thought. An instrument gives a reading. Known samples tell what a reading means. Here the known samples are rings.

## The same height twice {#sec:old-same-height-twice}

Look at the lower part of the figure again and do what the laboratory does. Your sample has 2,250 BP. Draw a level line at this height. Where does it meet the curve?

It meets it near 370 BC. There the curve is on its way down, and at 330 BC it has reached 2,163. Then it climbs again, to 2,236 at 260 BC, and there it is close to your line once more. *So the air of 370 BC and the air of 260 BC leave the same share in a sample of today.* The plant of 370 BC has decayed for 110 years more. But it began with more, because the air was richer. Both came down to the same number.

That is the answer to the opening question. The plant died once. The laboratory counted right. What has two answers is the question "which year has this share?".

::: figure fig:old-one-count-two-dates {fig=p10-07-one-count-two-dates width=1 interactive=old-one-count-two-dates}
The count of the linen on the curve. Left, the chance of each radiocarbon age, from the count. Below, the chance for each year. On screen a slider moves the age. The count is ours, the curve is real.
:::

## A chance for each year {#sec:old-chance-for-each-year}

"Near 370 or near 260" is still loose. How does the laboratory get the limits of its ranges? It asks each year the same question. *If the plant had been cut in this year, how easily would this count have come out?*

Take the year 330 BC. The curve has 2,163 there, with a doubt of 15 years. The count says 2,250 with a doubt of 25. Together the doubt is $\sqrt{25^2+15^2} = 29$ years. The count lies 87 years off, which is three times this doubt. That happens seldom, so 330 BC gets a small weight. For 260 BC the count is off by 14 years. This happens all the time, so the year gets a large weight.

::: proposition prop:old-chance-for-a-year (The weight of a year) {lean="none: a rule for a measurement, with the bell curve as a model of the doubt"}
Let the count give the radiocarbon age $a$ with the standard uncertainty $u$. Let the curve have the height $c(y)$ in the year $y$, with the uncertainty $u_c(y)$. If all years were equally likely before the count, then the chance of the year $y$ is proportional to
$$ w(y) = \frac{1}{s}\,\exp\!\left(-\frac{(a-c(y))^2}{2s^2}\right), \qquad s^2 = u^2 + u_c(y)^2 . $$ {#eq:old-chance-for-a-year}
Dividing by the sum of all weights gives the chance.
:::

> **From "how easily" to "how likely".** Two bags look alike. One holds 9 red balls and 1 white ball, the other 3 red and 7 white. You draw one ball from one bag, and it is red. Which bag was it? Red comes out three times as easily from the first bag, 9 to 3. If both bags were equally likely before, the first is now three times as likely: 3 in 4 against 1 in 4. This way of turning the question around is called the rule of Bayes. Here each year is a bag, and the count is the ball. If you knew something before, for example from the layer in which the cloth lay, the bags would not have been alike. Then you multiply by what you knew.

The computer does this for each year and adds up. Then it collects the most likely years first until it has 95 percent. What comes out for the linen?

- 389 to 350 BC, with 31 percent;
- 311 to 207 BC, with 64 percent.

The remaining 5 percent are spread over the other years. Limits are printed rounded to five or ten years, because the last digit has no meaning: 390 to 350 BC, or 310 to 205 BC. *Between them lies a stretch of forty years in which the plant was hardly cut at all.* This is why one may not give the middle. "About 300 BC, give or take 90 years" would name a year as the best that is only two fifths as likely as 260 BC.

## Would a better count help? {#sec:old-better-count}

You would like to send the strip back and ask for more counts. Try it first on paper.

::: figure fig:old-better-count-still-two {fig=p10-07-better-count-still-two width=1}
The same radiocarbon age with a doubt of 100, 25 and 12 years, each laid on IntCal20. The dark pieces hold 95 percent.
:::

With a doubt of 100 years there is, practically, one long range, from 546 to 40 BC. It looks simple, because it is blurred. With 25 years it has fallen into two. With 12 years, four times the counting and more, the pieces are a little narrower, and *they are still two groups*. A sharper eye sees two trees where there are two trees.

So two ranges are no sign of bad work. Often it is the other way round. What helps is a different kind of knowledge. A piece of wood with fifty rings can be counted ring by ring. Fifty years of the curve have a shape, and a shape fits in one place only. A find from the same layer helps too, or a coin. The curve itself also has a few steps that belong to one single year. In the rings of 774 and 775 the radiocarbon jumps up all over the world. A second jump of this kind, in the year 993, was found in wood that Norse people had cut on Newfoundland. From this ring to the bark somebody counted 28 more, and so the tree was felled in 1021 [@wikipediadendrochronology2026]. *That is a date with one year, and it needed a ring with a name.*

::: check chk:the-curve
1. @fig:old-check-how-many-ranges has three counts with the same doubt. How many ranges will each one get? Which will be the shortest, and what about the curve makes it short?
2. A friend says "2,250 BP means 300 BC, because 2,250 less 1,950 is 300". Which two things has he mixed up? What does the curve say about the year 300 BC itself?
3. A laboratory gives 95 percent to two ranges together. Is it allowed to print only the more likely one, with the words "95 percent"?
:::

::: figure fig:old-check-how-many-ranges {fig=p10-07-check-how-many-ranges width=1}
Three invented counts, each with a doubt of 25 years, at three places of the real curve.
:::
