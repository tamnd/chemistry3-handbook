---
title: Counting on a picture
---

"About a third of it is dark." Two people look at the same picture, and one says a quarter and the other says a half. Eyes are bad judges of areas. But eyes can count, and a count can be turned into a share.

## Points instead of areas {#sec:spo-points}

Lay a net of points over the picture. For each point ask one question: does it hit the dark phase or not? Then count the hits.

::: figure fig:spo-grid-on-a-picture {fig=m3-02-grid-on-a-picture width=1}
A hundred points on a picture with two phases. The points that hit the dark one have a ring. Count them, and you have the share in percent.
:::

::: law law:spo-points (Points, areas and volumes) {lean="none: an argument about means, given in the text"}
For a cut and points that were laid without a choice, the share of the points that hit a phase is, in the mean, its share of the volume:
$$ \frac{\text{hits}}{\text{points}} \;\approx\; \frac{\text{area of the phase}}{\text{area of the picture}} \;\approx\; \frac{\text{volume of the phase}}{\text{volume of the piece}} . $$ {#eq:spo-points}
:::

Why is this so? Take it in two steps.

*From points to the area.* Throw one point on the picture without looking. Its chance to hit the dark phase is the dark share of the area. With a hundred points the share of the hits comes near to this chance.

*From the area to the volume.* Cut the piece in thought into thin slices, like a loaf of bread. The dark volume in one slice is the dark area times the thickness. Add up all slices. So the dark share of the volume is the mean of the dark shares of all cuts. One cut is a sample of this mean. The rule for areas has the name of the French geologist Achille Delesse, who lived in the nineteenth century [@wikipediadelesse2026].

The words "without a choice" carry the load here. Who photographs the prettiest place measures the prettiest place.

## How sure is a count? {#sec:spo-how-sure}

A hundred points are a hundred tosses of a coin that falls dark with the chance $P$. You know the spread of such a count from F1 (@eq:cha-spread). As a share it is
$$ s = \sqrt{\frac{P(1-P)}{n}} . $$ {#eq:spo-count-error}

::: example ex:spo-count (Twenty-eight hits)
*Given.* 28 of 100 points hit the dark phase.

*The error.* $s = \sqrt{0.28\times0.72/100} = 0.045$. So the share is $28 \pm 4.5$ percent. In two cases out of three the truth lies in this range.

*Better?* With 400 points the same share would be good to $\pm 2.2$ percent. Four times the work halves the error.

*Look back.* The first ten minutes teach you most. After that each digit costs a hundred times as much as the one before it.
:::

::: figure fig:spo-error-shrinks {fig=m3-02-error-shrinks-with-points width=0.9}
The error of a share of 28 percent against the number of points, computed. Both axes go in powers of ten.
:::

Two remarks belong to this formula. A regular net does better than points thrown at random, because it cannot leave a corner out. For the pattern of our lab it halves the error. But no net can do better than the picture. If it shows only ten dark grains, a million points tell you all about *these ten* and little about the piece. Then you need more pictures and not more points.

## A line that cuts {#sec:spo-line}

Points tell how much. How *fine* a pattern is, a line can tell. Draw a straight line over the net of borders and count how often it cuts one. The length of the line divided by the number of cuts is the *mean cut length* $\ell$. It is the usual measure for the size of grains.

::: figure fig:spo-line-that-cuts {fig=m3-02-line-that-cuts width=1}
A line of 400 µm over a net of borders. Count the cuts and divide.
:::

The same count gives the area of the borders, and this is a small wonder. Let $S$ be the area of the borders in each unit of volume. A long line through the solid meets
$$ \frac{1}{\ell} = \frac{S}{2}, \qquad\text{so}\qquad S = \frac{2}{\ell} $$ {#eq:spo-line-area}
borders for each unit of its length. The factor one half comes from the slant. A line hits a small patch of border only as large as it looks from the direction of the line, and over all directions a patch shows in the mean half of its area.

For our cubes $S$ was $3/d$, so $\ell = 2d/3$. The line gives a shorter length than the edge, because it often cuts only a corner. A length on a picture is a measure, and it is not the true width of anything.

## What a flat cut hides {#sec:spo-flat-cut-hides}

Cut an orange beside its middle. The round face is smaller than the orange. The same happens to each grain and each pore when somebody cuts a piece and polishes it.

::: figure fig:spo-flat-cut-hides {fig=m3-02-flat-cut-hides width=1}
Balls of one size and a flat cut. The circles on the cut have many sizes, and none is larger than the ball.
:::

So circles of many sizes do not prove that the balls had many sizes. Of balls of *one* radius, cut anywhere, the circles have in the mean 0.79 of the true radius, and one circle in seven shows less than half of it.

Worse, a cut can lie about the form. A line on a cut can be a needle, and it can also be a plate that is seen from its edge. In quenched steel people saw thin streaks and called them needles for many years. In truth they were plates [@wikipediastereology2026]. A needle is hardly ever cut along its length. It shows as a dot nearly always. So a picture full of streaks means plates.

::: check chk:counting-on-a-picture
1. A net of 50 points has 10 hits. What are the share and its error?
2. A line of 1.0 mm cuts 25 borders. What is the mean cut length, and how much border is in one cubic millimetre?
3. All dark spots on a cut are round dots of one size. Why can the dark phase hardly be balls? What could it be, and how would you find out?
:::
