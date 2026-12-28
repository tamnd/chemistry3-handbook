---
title: How One Knows
---

Nobody has a stop watch for a nanosecond, and no eye has seen a molecule wait. So where does a number like 2.6 ns come from? This section has two answers. One counts the light, and the other watches a colour.

## One photon at a time {#sec:jab-one-photon}

A lifetime is a mean of many waiting times. So measure one waiting time, and then a million more.

A short flash of a laser goes into the solution. The same moment starts an electronic clock. Then the machine waits for a single photon of the glow. When a detector catches it, the clock stops. That gives one time, for example 1.7 ns. The computer puts one mark into the box from 1.5 to 2.0 ns. Then comes the next flash [@wei2017].

::: figure fig:jab-one-photon {fig=p9-02-one-photon-at-a-time width=1 interactive=one-photon-at-a-time}
Start, wait, stop, one more mark. On the web page you go through the steps and send more flashes. The times are invented.
:::

After many flashes the boxes hold a picture. Early boxes are high, late boxes are low, and the tops follow the decay. Each photon has told only its own time. Together they tell the lifetime. The method has the long name *time-correlated single photon counting*.

::: figure fig:jab-histogram {fig=p9-02-histogram-grows width=1}
The same invented decay with a lifetime of 3.0 ns, seen with 50, 500 and 5000 photons. The line is the true curve. With 50 photons you can guess that it falls. With 5000 you can see how.
:::

The mean of all arrival times is an estimate of $\tau$. In our invented records it is 3.32 ns for 50 photons, 3.13 ns for 500 and 2.96 ns for 5000. How good must you expect it to be? A count of $N$ has a share of $1/\sqrt{N}$ as its scatter (@eq:noi-share), and the same is true here: 14 % for 50 photons, 4.5 % for 500 and 1.4 % for 5000. All three records stay inside this limit.

There is a trap, and it is a pretty one. The clock stops at the *first* photon. If the glow is so strong that two photons arrive after one flash, the second one is not counted. The second one is always the late one. So late times are lost, and the lifetime comes out too short. The cure sounds strange: *make the light weaker.* The machine is set so that only about one flash in a hundred gives a photon at all [@wikipediaultrafast2026], or five in a hundred at the most [@fratta2026]. The other flashes are wasted, and lasers have many.

## A curve becomes a line {#sec:jab-line}

How do you read $\tau$ from the boxes? Put the counts on a scale of powers of ten. By @eq:jab-decay

$$ \ln F = \ln F_0 - \frac{t}{\tau} , $$ {#eq:jab-line}

where $F$ is the glow that the detector sees. It is a straight line, and it falls the more steeply, the shorter the lifetime is.

::: figure fig:jab-line-figure {fig=p9-02-line-on-a-power-scale width=1}
The 5000 photons of @fig:jab-histogram on a scale of powers of ten. The points lie on a line. It falls to a tenth in 6.9 ns, so $\tau = 6.9/2.303 = 3.0$ ns. At the end only a few photons are left in each box, and the points begin to jump.
:::

You need no logarithm and no computer for the reading. Find the time in which the line falls to a tenth, and divide by 2.3.

The line can do more. It tells whether you have *one* kind of molecule in one kind of place. A bend means that there are two lifetimes, or that something else is wrong. In Problem 11 you find two dyes in one glass this way.

## Following a colour {#sec:jab-colour}

Many excited molecules give no light. How do you time a triplet that stays dark?

You look at its colour. An excited molecule has other levels above it than a molecule in S₀, and so it takes other light. You met the method in @sec:jum-two-flashes: a strong flash makes the excited molecules, and a second beam looks through the glass and sees a new colour come and go. When Ronald Norrish and George Porter built such a machine in the years after 1945, it saw what lived for a thousandth of a second and less [@porter1967]. The two shared one half of the Nobel Prize in Chemistry of 1967, and the other half went to Manfred Eigen [@nobelchemistry1967]. Today the second flash can follow the first after a few femtoseconds. The 180 fs of β-carotene were found with a relative of this method.

The two methods help each other. Light tells about the states that glow. Colour tells about the ones that do not.

## Two papers, two numbers {#sec:jab-two-papers}

Now the honest part. We took 19.2 ns for quinine, from the report on a standard in dilute acid [@velapoldi1980]. In 2018 a group in Norway tested a microscope with quinine sulfate in stronger sulfuric acid, 1 mol/L. They found 2.3 ns [@kristoffersen2018]. The two numbers differ by a factor of eight.

Is it the acid? No. The report on the standard has a table for this question. The amount of H⁺ in sulfuric acid goes there from 0.01 to 10 mol/L, and the lifetime stays between 19 and 22 ns. At 1 mol/L it is 20.2 ns. So the liquid is not the reason, and we must look at the measurement.

One thing can be checked with the tools of this chapter. The laser of the microscope sent a flash each 12.5 ns. A glow with a lifetime of 19.2 ns falls in that time only to $\mathrm{e}^{-12.5/19.2} = 0.52$. So when the next flash comes, half of the light of the last one is still there. A lifetime that is longer than the time between two flashes is hard to see with such a machine. The machine may have seen only a quicker part of the glow. That is our guess. The group itself wrote that older papers had seen *two* lifetimes in quinine, and that it saw only one.

Keep two habits from this. *A lifetime belongs to a molecule in a certain liquid, with a certain machine.* And before you trust a lifetime, ask how long the machine waited between two flashes.

::: check chk:jab-lifetime-from-a-line
@fig:jab-check-line shows the glow of two dyes on a scale of powers of ten.

1. Read the lifetime of dye A and of dye B.
2. Dye C lives 0.5 ns. After how many nanoseconds does its line cross the lowest line of the drawing, a hundredth of the start?
:::

::: figure fig:jab-check-line {fig=p9-02-check-lifetime-from-a-line width=0.95}
For @chk:jab-lifetime-from-a-line. Two invented dyes.
:::
