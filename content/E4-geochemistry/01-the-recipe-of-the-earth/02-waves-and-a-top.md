---
title: Waves and a Top
---

A doctor knocks on your chest and listens. A cook spins an egg on the table to find out whether it is boiled. Both look into a thing without opening it. We do the same with the Earth: first we listen, and then we watch it turn.

## Listen: a border at 2890 km {#sec:wtc-listen}

A strong earthquake shakes the whole planet a little. Two kinds of waves run through the deep inside. In a P wave the rock is pushed and pulled along the way of the wave, as in sound. In an S wave it swings to the side. P waves go through everything, solid or liquid. S waves go only through solids, because a liquid does not push back when you shear it [@wikipediaseismicwave2026].

You can use this as a test. Behind an earthquake, on the other side of the Earth, the instruments wait. If S waves come through the middle, the middle is solid. If they do not come, something in between is liquid. @fig:wtc-waves shows both.

::: figure fig:wtc-waves {fig=e4-01-waves-that-bend width=1}
The Earth and an earthquake at the top. The P waves, blue, go through the core and bend at its border. The S waves, red, end there. The ways are drawn after the words of the source and not computed.
:::

They do not come. In 1906 Richard Oldham compared the times of many earthquakes. Far away from each of them the times of the S waves made a jump, and he concluded that the Earth has a dense core [@wikipediaoldham2026]. Today its border is known within a few kilometres: 2890 km below us, or 3480 km from the centre. The outer core is liquid [@wikipediaoutercore2026].

There is one more border. In 1929 a strong earthquake shook New Zealand, and stations in Russia recorded weak waves where nobody expected any. Inge Lehmann worked on these curves for years. In 1936 she said what they mean: inside the liquid core there is a second, solid one, and it throws some waves to the side [@wikipedialehmann2026]. Its radius is 1220 km [@wikipediaoutercore2026].

Think about how sure this is. No person will ever hold a piece of the inner core. Still, "there is a border at this depth" is a measurement, as sure as the doctor's "here begins the lung". It is one of the best numbers in this chapter. What the waves do *not* tell us is the element. You cannot hear iron.

## Turn: what a top knows {#sec:wtc-turn}

Take two balls with the same size and the same mass. One is of the same material all through. The other one is light outside and has a heavy lump in its centre. They look alike, and on the scale they are alike. Can you tell them apart without opening them? Look at @fig:wtc-two-tops.

::: figure fig:wtc-two-tops {fig=e4-01-two-tops width=1}
Two balls with equal mass and equal size, and the same push for the same time. The ball with the heavy centre spins faster. The two numbers are $k$ in @eq:wtc-turning-number, and the right one is that of the Earth.
:::

Spin them. Mass that lies far from the axis has a long way to go in each turn, so it is hard to get moving. Mass near the axis is nearly for free. The ball with its weight in the centre gives way more easily, and it turns faster after the same push.

Physics has a name for the resistance against turning: the [moment of inertia]{.idx}, $C$. Each bit of mass counts with the square of its distance from the axis. For a ball we write

$$ C = k\,M R^2 , $$ {#eq:wtc-turning-number}

and call $k$ the *turning number* in this chapter. It has no unit, and it knows nothing about how large or how heavy the ball is. It only knows *where the mass sits*. If the mass is spread evenly, $k$ is exactly 0.4. If all the mass sits in a thin shell, it is $\tfrac{2}{3}$. And if much of it sits near the centre, $k$ falls below 0.4 [@wikipediainertiafactor2026].

*But nobody can give the Earth a push.* Nobody has to. The Sun and the Moon pull at the bulge of the turning Earth, and its axis swings slowly around, like the axis of a tired top. From this swing and from the ways of satellites one gets $k$ [@wikipediainertiafactor2026]. For the Earth it is

$$ k = \qty{0.3307}{} \quad\text{[@sossi2025]}. $$

It is well below 0.4. Much of the mass of the Earth lies near its centre. This says it once more, and it needs no stone, no pressure and no earthquake. @fig:wtc-heavy-middle shows how the number falls when more of the mass sits in the core.

::: figure fig:wtc-heavy-middle {fig=e4-01-a-heavy-middle width=1 interactive=a-heavy-middle}
The turning number of a ball with a core, against the share of the mass in the core. The core has the size of the core of the Earth. A model with two parts, each of one density. On the web you move the share.
:::

## Two sums, two unknowns {#sec:wtc-two-sums}

Now we put the two together. Our model is as simple as it can be: a ball with *two* parts, a core and a mantle, and each part has one density all through. We know the radius $R$, the mass $M$, the radius $a$ of the core from the waves, and the turning number $k$. We look for two densities, $\rho_\mathrm{c}$ and $\rho_\mathrm{m}$. Two unknowns need two equations. @fig:wtc-two-equations shows the plan.

::: figure fig:wtc-two-equations {fig=e4-01-two-shells-two-equations width=1}
Four measured numbers go in, two densities come out. The first sum counts the mass, the second one counts the mass with its distance from the axis.
:::

The two sums become short if we measure in a clever way. Take the radius of the core as a part of the whole, $q = a/R$, and take each density as a part of the mean density $\bar\rho$. Then

$$ \begin{aligned} 1 &= \frac{\rho_\mathrm{c}}{\bar\rho}\,q^3 + \frac{\rho_\mathrm{m}}{\bar\rho}\,(1 - q^3) , \\ \frac{k}{\qty{0.4}{}} &= \frac{\rho_\mathrm{c}}{\bar\rho}\,q^5 + \frac{\rho_\mathrm{m}}{\bar\rho}\,(1 - q^5) . \end{aligned} $$ {#eq:wtc-two-shells}

::: derivation der:wtc-two-shells (Where the two sums come from)
*The mass.* The core has the volume $\tfrac43\pi a^3$, and the mantle has the rest, $\tfrac43\pi(R^3 - a^3)$. Multiply each volume by its density and add:
$$ M = \tfrac43\pi\left[\rho_\mathrm{c}\,a^3 + \rho_\mathrm{m}\,(R^3 - a^3)\right] . $$
Divide by $M = \tfrac43\pi R^3\bar\rho$. You have the first line.

*The turning.* A full ball of one density has $C = \tfrac25 M R^2$. Its mass is $\tfrac43\pi R^3\rho$, so $C = \tfrac{8}{15}\pi\rho R^5$. This is why the fifth power comes in. The core is such a ball with the radius $a$. The mantle is a ball with the radius $R$ from which a ball with the radius $a$ has been taken out. The resistances add up:
$$ k M R^2 = \tfrac{8}{15}\pi\left[\rho_\mathrm{c}\,a^5 + \rho_\mathrm{m}\,(R^5 - a^5)\right] . $$
Divide by $\tfrac25 M R^2$. You have the second line.
:::

*Read it.* In the first line the core counts with $q^3$, in the second one with $q^5$. For the Earth $q^3 = 0.163$ and $q^5 = 0.049$. The core is a good part of the *mass*, and it takes hardly any part in the *turning*. This is why the two sums know different things.

::: example ex:wtc-two-shells (The density of the core)
*Use $R = 6371$ km, $a = 3481$ km, $\bar\rho = 5513$ kg/m³ and $k = 0.3307$. Find both densities and the share of the mass in the core.*

The numbers of the Earth are $q = 0.5464$, $q^2 = 0.29853$, $q^3 = 0.1631$ and $k/0.4 = 0.82675$.

Multiply the first line by $q^2$ and take it from the second. The core drops out, and for the mantle there stays

$$ \frac{\rho_\mathrm{m}}{\bar\rho} = \frac{k/\qty{0.4}{} - q^2}{1 - q^2} = \frac{\qty{0.82675}{} - \qty{0.29853}{}}{1 - \qty{0.29853}{}} = \qty{0.7530}{} . $$

So the mantle has $0.7530 \times 5513 = 4150$ kg/m³. Put this into the first line:

$$ \frac{\rho_\mathrm{c}}{\bar\rho} = \frac{1 - \qty{0.7530}{} \times (1 - \qty{0.1631}{})}{\qty{0.1631}{}} = \qty{2.267}{} , $$

and the core has 12,500 kg/m³. Its share of the mass is $2.267 \times 0.1631 = 0.370$, or 37 percent.

*Test it.* Put both densities back into the second line: $2.267 \times 0.0487 + 0.7530 \times 0.9513 = 0.827$. It fits. We also threw 400,000 random points into such a ball with a program and added up their distances from the axis. The result was $k = 0.3305$.
:::

A core that is three times as dense as its mantle: this is no squeezed rock with a soft change. It is another material.

## What is wrong with 37 percent? {#sec:wtc-too-much}

The measured share is not 37 percent. It is 32.5 [@sossi2025]. Our result is too large by a seventh. *Where is the mistake?* The sum is right, and the four numbers are right. So it must be the model.

Look at what we demanded: one density for the whole mantle. But deep rock is squeezed. The true mantle is denser at its bottom than at its top, and that brings mass inwards. The turning number notices it. Our model has no place for "a mantle with a heavy bottom". It can put mass inwards only by giving more to the core, and this is what it does.

::: remark rem:wtc-model-answers (A model answers in its own words)
A model can give only the answers that it has words for. If the truth has a part that the model does not have, the sum books it on another account. The numbers still come out smooth. So ask of each result: which account is missing?
:::

Take 32.5 percent for the core and the true volume, and you get a mean density of 11,000 kg/m³ for the core and 4450 for the mantle. These are the better values. To get the share of 32.5 percent, people do not use two parts but many thin shells, and the ways of all the waves tell the density of each one.

And yet: four numbers and two lines came within 14 percent of the truth. That is a good price for half a page.

::: check chk:wtc-which-number
@fig:wtc-check-number shows three cut planets of the same size and mass. Their turning numbers are 0.40, 0.37 and 0.33.

1. Which number belongs to which planet?
2. Somebody claims $k = 0.45$ for a planet. How must its mass lie?
3. Two planets have the same $k$. Do they have the same core?

::: figure fig:wtc-check-number {fig=e4-01-check-which-number-fits width=1}
Three planets of one mass and one size, for the check. A darker colour is a denser material.
:::
:::

You can now compute the density of a core from its size, the mass of the planet and the way it turns. You know how large the core is and how heavy. *But what is it made of?* For this we need a sample, and the sky sends one.
