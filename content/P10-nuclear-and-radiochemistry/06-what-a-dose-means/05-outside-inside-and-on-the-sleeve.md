---
title: Outside, inside and on the sleeve
---

Two rooms smell of nothing and look the same. In the first a lamp shines. In the second the walls have wet paint. In which room can you touch things, and which one follows you home on your sleeve?

## A lamp and wet paint {#sec:dse-outside-inside}

You know the two words from @def:dec-contamination. *Irradiation* is the lamp: rays come from a source that stays where it is. *Contamination* is the paint: the source itself gets onto things, as dust, liquid or gas.

::: figure fig:dse-lamp-paint {fig=p10-06-lamp-and-paint width=1}
Left: a room with a lamp. When you leave, it is over. Right: a room with wet paint. You leave, and some of it comes along. Drawn as a comparison; neither the lamp nor the paint is radioactive.
:::

The difference decides what helps.

*Against a source outside* three things help, and all of them are used where people work with X-rays. *Less time* means less energy: half the time is half the dose. *More distance* helps faster than that. The rays of a small source spread over a larger and larger ball. At double the distance the same rays cover four times the area, so a quarter arrives. *A layer in between* takes its share, much with lead and little with paper, if the rays are gamma rays.

*Against dust* a wall of lead is no help when the dust is on both sides of it. Here the question is whether it can be kept away from the mouth and the lungs, and whether it can be washed off. That is why such work is done with gloves in closed boxes, and why nobody eats there.

*Waiting* helps with both, if the half-life is short. For a source with a half-life of two hours one night does most of the work: after ten hours, five half-lives, about 3 percent are left. With a half-life of thirty years no waiting helps a person.

What people do in a real accident is a matter for trained people. The authorities say it on the radio and on their pages, and that is what one follows. This section only tells you why their rules look as they do.

## Two ways out of the body {#sec:dse-two-ways-out}

When a substance has got into a body, distance is gone. It stays as near as it can be, and it gives its dose for as long as it stays. How long is that?

Its atoms disappear in two ways. They decay, and the body gets rid of them. A nucleus with two ways of decay showed you the same thing in Chapter 3: the two chances add up.

::: derivation der:dse-two-ways (Two ways out at once) {lean="none: the sum of two rates"}
In each second a share $\lambda$ of the atoms decays, and a share $k_\mathrm{b}$ leaves the body. Both take from the same stock of $N$ atoms:
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -(\lambda + k_\mathrm{b})\,N $$
So the stock falls as with one single rate, the sum. Each rate is $\ln 2$ over its half-life. The $\ln 2$ cancels, and
$$ \frac{1}{t_\text{both}} = \frac{1}{t_{1/2}} + \frac{1}{t_\mathrm{b}} $$ {#eq:dse-two-ways}
where $t_\mathrm{b}$ is the time in which the body loses half of a stable substance of the same kind.
:::

::: figure fig:dse-leaving {fig=p10-06-leaving-the-body width=1}
An invented substance. Half of it decays in 10 days, and the body loses half of it in 5 days. Together half is gone after 3.3 days. Model.
:::

*The faster way wins.* The common time is always shorter than both. If one way is much faster than the other, it decides nearly everything. A nuclide with a half-life of a billion years, such as potassium-40, leaves the body as fast as ordinary potassium does. A nuclide with a half-life of two hours is nearly all gone on the next day, whatever the body does.

A dose from inside is counted at once for all the years in which the substance will stay. So "0.0001 mSv for a banana" is a sum over a future, and for potassium this future never comes.

## Strawberries in a beam {#sec:dse-strawberries}

Some food goes through a beam of rays before it is sold, because the rays kill germs. Does it carry something home?

::: figure fig:dse-strawberries {fig=p10-06-strawberries-in-a-beam width=1}
The box passes through the beam. No radioactive substance touches the fruit, and behind the beam nothing goes on. Drawn.
:::

It is the lamp and not the paint. The fruit gets a dose, and bonds are broken in the germs and also in the fruit. But no radioactive atom comes along, and the usual beams do not make new ones. The authority for food of the United States says it in one sentence: irradiation does not make foods radioactive [@fdafood2026].

::: remark (Ask for the material)
The word "irradiated" sounds as if something were left. Ask one question: *is there radioactive material on it or in it?* If the answer is no, the beam left no source behind. The potassium-40 that is in every food was there before, and it has not changed.
:::

::: figure fig:dse-check-wash {fig=p10-06-check-wash-or-wait width=1}
Four cases and four measures. Which measure helps in which case?
:::

::: check chk:outside-inside-and-on-the-sleeve
1. Go through the cases of @fig:dse-check-wash, and give one reason for each.
2. Somebody stands 1 m from a small source for ten minutes, and somebody else 3 m from it for an hour. Who gets more?
3. A nuclide has a half-life of 6 hours, and the body loses half of the substance in 6 hours. After what time is a quarter left?
4. Your friend does not want to eat from a lunch box that went through the X-ray machine of an airport. What do you say?
:::
