---
title: Distance, Time and a Layer
---

A candle in a dark hall lights a book at one metre. At three metres you cannot read any more. The candle is the same, no wall is between you, and the air has taken nothing. *Where is the light?* It is all there. It has only been spread over more room.

## The square of the distance {#sec:rys-square}

::: law law:rys-inverse-square (The law of the square) {lean="none: the area of a sphere, recalled"}
A small source sends its rays evenly to all sides. If nothing in between takes any, the number that meets each square centimetre falls with the square of the distance,
$$ \frac{I_2}{I_1} = \left(\frac{r_1}{r_2}\right)^2 . $$ {#eq:rys-square}
:::

The reason is a ball around the source. All rays cross it, whatever its size, and its area is $4\pi r^2$ (@fig:rys-square). You met the same rule in a problem of *Mathematics for Chemists* (@exr:slo-inverse-square).

::: figure fig:rys-square {fig=p10-05-square-of-the-distance width=1}
The same nine rays at one, two and three metres. They fall on one tile, on four and on nine.
:::

::: example ex:rys-three-metres (From one metre to three)
*Question.* A counter one metre from a small source shows 900 counts per minute more than the background. What does it show at three metres?

*Work.* $900\times(1/3)^2 = 100$ counts per minute above the background.

*Check.* From one to three metres is a factor of three. In between, at two metres, there would be 225. The three numbers are 900, 225 and 100, and each times its distance squared is 900.

*What it means.* Two steps back take away eight ninths. No shield is so cheap. But the law asks for a *small* source and an empty room. Beside a large thing, a floor or a wall that sends out rays itself, two steps back help far less.
:::

Read the law the other way round, too. From one metre to ten centimetres the number grows *hundredfold*. This is why nobody who works with a source takes it in the fingers. The tool in their hand is not there for its strength, but for its length.

## Three ways to get less {#sec:rys-three-ways}

A dose is made of what comes in each second and of how many seconds you stay. So there are three ways to get less of it.

- *Distance.* The square does the work.
- *Time.* Half the time is half the dose. It is the simplest of the three, and people forget it most.
- *A layer.* It takes away a share, and which one depends on the energy and on the material. For alpha and beta rays a thin one is enough. For photons think in half layers.

@fig:rys-three-ways puts numbers to one case: a small source of caesium photons, somebody one metre away, one hour.

::: figure fig:rys-three-ways {fig=p10-05-three-ways-to-get-less width=1}
What is left of a dose, in percent, in one computed case with photons of 662 keV. Each bar changes one thing, and the last one changes all three.
:::

At three metres it is a ninth. With twenty minutes it is a third. Behind one centimetre of lead it is 29 percent, or in truth a little more, because of the scattered photons (@sec:rys-narrow-and-broad). All three together leave about one percent. *They multiply, for each works on what the others have left.*

You see why people at work think of all three, and in this order. Going away is free. Being quick is free, if one has practised without the source. A layer costs money, weighs much and can be of the wrong kind, as with lead against beta rays. And a fourth way comes before all of them: not to have the source there at all, if the question can be answered without it. Our labs are made in this way.

## And afterwards? {#sec:rys-afterwards}

Behind the wall is the person, and the wall itself has stopped millions of photons. Is it dangerous now?

::: misconception mis:rys-wall-remembers (What stopped the rays is radioactive now)
*"The lead apron has taken up so many rays, it must be full of them."* A photon that ended in lead has pushed an electron. The electron has come to rest, and some warmth is left. No nucleus of the lead has changed (@sec:rys-heat), and nothing waits inside to come out later. Students of 16 years in a British study often mixed up what was reached by rays with what carries the material [@millar1996]. The question that helps is the one of *Atoms and the Periodic Table*: is there material *on* it or *in* it (@mis:dec-near-is-radioactive)? Rays that can change a nucleus exist, and Chapter 10 is about them. The photons of the nuclides in this chapter cannot.
:::

::: check chk:rys-three-ways
1. At half a metre a counter shows 400 counts per minute above the background. What does it show at one metre?
2. Which saves more: twice the distance, or half the time?
3. Why does the law of the square not hold for the light in front of a white wall that is lit evenly?
4. Somebody steps back from one metre to two and stays four times as long. What has been gained?
:::
