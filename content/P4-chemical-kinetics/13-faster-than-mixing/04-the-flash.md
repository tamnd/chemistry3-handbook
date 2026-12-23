---
title: The flash
---

Chapter 6 had a trouble with hidden substances. They are few, because each of them leaves as soon as it is born. The stock is the flow times the stay (@eq:nev-stock), and the stay is short. You cannot make the stay longer. But what if the whole flow of an hour came in one blow?

## The first makes, the second looks {#sec:jum-two-flashes}

::: definition def:jum-flash-photolysis (Flash photolysis) {lean="none: a definition of a method"}
In **flash photolysis** a strong, short flash splits or excites many molecules at the same moment. A second light, weaker and with a known delay, shows what is there.
:::

The word *photolysis* means a cutting by light. @fig:jum-two-flashes shows both flashes. For a moment there is more of the hidden substance than ever before, and in this moment its spectrum can be written down.

::: figure fig:jum-two-flashes {fig=p4-13-two-flashes width=1}
The first flash makes the hidden substance everywhere in the cell. The second flash comes a little later, goes through the cell, and a prism spreads it into colours. The dark bands tell what is there at this moment. A drawing.
:::

You can ask the second light two kinds of questions, and people use both [@porter1967].

- **All colours at one time.** One picture shows every substance that takes a colour out of the light. It is one moment. For the next moment you do the whole thing again, with another delay.
- **One colour at all times.** The second light stays on, and the detector follows a single colour. One flash gives the whole curve of one band.

The first kind tells you *who* is there. The second tells you *how long*.

::: figure fig:jum-flash-delay {fig=p4-13-flash-delay width=1}
An invented row of spectra. The same mixture gets the same flash five times, and the second light comes later each time. One band is lower after the flash and stays low. One comes and goes. One comes and stays.
:::

Take your time with @fig:jum-flash-delay. Each line is one moment. At the top is the mixture before the flash, with one band. *Which band belongs to the hidden substance?* Do not look for the highest one. Look for the one that is missing in the first line *and* in the last.

## A film of a band {#sec:jum-film-of-a-band}

Read the same row down one colour, and you have a curve against time. For the hidden band it is the curve that you know from @fig:nev-hidden-curve: up and down. But there is one difference. There the substance came slowly from A. Here the flash made it all at once, so the curve begins at the top.

::: figure fig:jum-band-that-comes-and-goes {fig=p4-13-band-that-comes-and-goes width=1}
Two colours of the row against time. The hidden band falls with a time of 2.0 µs, and the band of the product rises with the same time. This is a sign that one becomes the other. Computed.
:::

Look at the two curves in @fig:jum-band-that-comes-and-goes. The hidden band falls with a time of 2.0 µs, and the product rises with 2.0 µs. *If X turns into P and into nothing else, both must have the same time.* So a common time is what you look for, and it is a better argument than a pretty picture. It is still no proof. Two things can be equally fast by chance, or both can wait for a third.

::: figure fig:jum-slide-the-delay {fig=p4-13-slide-the-delay width=1 interactive=slide-the-delay}
Four moments after the flash. In the reader you move the second flash along the time, and see the three bands change and the points of each band grow into a curve.
:::

::: example ex:jum-flash (From five numbers to a constant)
The height of a hidden band after a flash is 64, 39, 24, 14 and 5 at 1, 2, 3, 4 and 6 µs. (Invented.) Is it one step of the first order, and how long does the substance live?

*The logarithms* are 4.16, 3.66, 3.18, 2.64 and 1.61. For each microsecond they fall by 0.50, 0.48, 0.54 and, over the last two, 0.52. That is a straight line within the reading.

*The constant.* From the first to the last point: $(4.16 - 1.61)/5.0$ = 0.51 per µs. So $k = \qty{5.1e5}{s^{-1}}$, and the mean life is 2.0 µs.

*A test.* A flash twice as strong makes twice as much of X. If X falls apart by itself, the time stays 2.0 µs. If two X must meet, a stronger flash makes the time *shorter*. The strength of the flash is the knob that tells these two apart.
:::

## Norrish and Porter {#sec:jum-norrish-and-porter}

In 1947 the Faraday Society met to talk about substances that live for a short time. One speaker said that the direct methods "simply cannot reach" such small amounts, "far less" measure them within a thousandth of a second [@porter1967]. Two years later the first paper on the flash was in print [@norrish1949].

George Porter and Ronald Norrish in Cambridge wanted to see free radicals, and for this they built a strong flash. Friends in the navy gave them what they needed to store the charge. After the flash the radicals were there, and they left within milliseconds. What light should show them? *A second flash, a little later.* Today this looks like the obvious thing to do, "but it was many months before it became obvious to me", Porter said in his Nobel lecture [@porter1967]. A good idea often looks like nothing when somebody has had it.

::: figure fig:jum-norrish-and-porter {fig=p4-13-norrish-and-porter width=1}
Two flashes and a wheel. In the first instrument a turning wheel closed one contact after the other, and so it set the delay between the flashes. A plate took the picture. A drawing, after the lectures of [@norrish1967; @porter1967].
:::

The first flashes were long, two to three thousandths of a second [@norrish1967]. The delay came from a turning wheel with two contacts, as in @fig:jum-norrish-and-porter. The lamp was strong, and later lamps were stronger still. The speaker at the ceremony put them at 600,000 kilowatts, more than all of Stockholm used on a winter afternoon, and that for about a millionth of a second [@nobelchemistry1967]. (Such a flash harms the eyes, and the people who work with it never look into its light.)

What did they see? In chlorine gas the bands of the molecules were gone after the flash, and they came back in some milliseconds, as the atoms found each other again [@norrish1967]. And once a spectrum turned up that nobody had asked for. It belonged to $\ce{ClO}$. An ordinary measurement would have found nothing at all, because a few milliseconds later everything was back at its start [@porter1967]. *A flask in which nothing happens can be a flask in which much happened, and you came late.*

::: figure fig:jum-nobel-1967 {fig=p4-13-nobel-1967 width=1}
The prize of 1967, in three names: Eigen, Norrish and Porter. Under each name stands what it became possible to see.
:::

## What limits a flash {#sec:jum-what-limits-a-flash}

The flash itself takes time. As long as it burns, it still makes new X while the old X leaves. So a flash of 10 µs is no good for a life of 1 µs: you see the shape of the lamp and not of the chemistry. It is the same trap as the slow sensor of Chapter 1 (@sec:rat-whose-tail), only at the other end of the experiment.

The first flashes had milliseconds. Better lamps came down to microseconds, and lasers brought it to nanoseconds, and further. But then the *delay* became the trouble. A wheel cannot make a delay of a nanosecond, and below that wires and switches are slow too. What is fast enough to make a delay for light?

::: check chk:the-flash
1. In @fig:jum-check-delay, which band belongs to the hidden substance, which to the start and which to the product?
2. You want to know *what* a hidden substance is. Do you take all colours at one time, or one colour at all times?
3. A band falls after the flash with a time of 5 µs. You make the flash twice as strong, and the band falls to half in half the time. What does the substance do?
4. A lamp burns for 20 µs. Which lives can you measure well with it: 1 µs, 20 µs or 1 ms?
:::

::: figure fig:jum-check-delay {fig=p4-13-check-delay width=0.8}
For check question 1. The heights of three bands after a flash at time zero. Invented.
:::
