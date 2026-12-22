---
title: Perrin counts
---

The air has weight. So why does it not fall down? Every molecule in it is pulled to the ground, like every stone. One could think that the air should lie on the floor as a thin carpet, with nothing above it.

It does not, because the molecules never rest. Each one is thrown up and down by its neighbours, and the pull of the Earth brings it back only little by little. The result is a peace between two parties, the weight and the kicks. The air is dense at the bottom and thin at the top. Each time you climb 5.9 km, half of the air is left [@williams2024].

Perrin had a simple and bold thought. If a grain in water is kicked about like a molecule, then a cloud of grains should behave like a gas of giant molecules. It should thin out with height too. And grains can be seen and counted.

## Two atmospheres

@fig:ato-air-and-grains puts the two side by side. In both, equal steps up take away equal *shares*. Of 100 grains there are 50 left after one step, 25 after two, 12.5 after three. The step that leaves half is called the half height.

::: figure fig:ato-air-and-grains {fig=p1-01-air-and-grains width=1}
Air and grains, drawn by the same rule. The step that leaves half is 5.9 km for the air [@williams2024] and 29 µm for one of Perrin's grains. The numbers on the right say what share of all lies between two lines. The colder air high up is left out.
:::

Why equal shares? Think of the air as a pile of thin layers. A layer is held up by the layer below it, which presses a little more than the layer above. That little more carries the weight of the molecules in the layer. Where there are half as many molecules, there is half the weight to carry, so the change from one layer to the next is half as large as well. The loss is always the same share of what is there. The arrows in @fig:ato-layers-of-air say the same.

::: figure fig:ato-layers-of-air {fig=p1-01-layers-of-air width=1}
Three layers of air, each as thick as one half height. The push from below carries two things: the push from above and the weight of the layer. With half the molecules all three arrows are half as long. The dots are only counters, for a real layer has far too many molecules to draw.
:::

How large a share? That depends on the weight of *one* particle. Make each particle twice as heavy, and each layer has twice as much to carry. The numbers then fall twice as fast, and the half height is half as large. This is the sentence that Perrin needed:

> The half height goes down in the same proportion as the weight of one particle goes up.

Now you can weigh a molecule of air. You compare its half height with that of something whose weight you know.

## A sea one tenth of a millimetre deep

Perrin rubbed gamboge, the yellow resin of a water colour, in water. It gave a swarm of yellow balls of all sizes. He needed balls of *one* size, and sorted them in a centrifuge. From one kilogram of gamboge he had after some months a few tenths of a gram with grains of the size that he wanted [@perrin1913].

A drop of this went into a flat cell, 100 µm deep, under a microscope. @fig:ato-perrin-setup shows it from the side. A strong microscope sees only one thin layer sharply. Turn its screw, and the sharp layer moves up or down, and the screw tells how far.

::: figure fig:ato-perrin-setup {fig=p1-01-perrin-setup width=1}
The cell from the side. Only the grains in the sharp layer are counted, through a small hole that lets the eye see a few of them. The grains are drawn far too large. Drawn after the description in the book [@perrin1913].
:::

How do you count things that never stand still? You look for a short moment. Perrin made the window so small that five grains or fewer were in it, because the eye takes in such a number at a glance. Then a shutter opened for a moment, and he noted the number: 3, 2, 0, 3, 2, 2, 5. One such number says little. The mean of two hundred says much more. Before he counted, he waited until the grains had found their peace. In water one hour was enough: after three hours and after fifteen days the shares were still the same [@perrin1913].

For grains with a radius of 0.212 µm he counted 13,000 of them in all at four heights. He set the number at the lowest one to 100, and @fig:ato-perrin-levels shows all four.

::: figure fig:ato-perrin-levels {fig=p1-01-perrin-levels width=1}
Perrin's four numbers as dots. Above each window is the height over the floor of the cell, and below it the number of grains, with 100 for the lowest. He found 100, 47, 22.6 and 12 [@perrin1913].
:::

Look along the four windows. From 5 to 35 µm the number falls to about half. From 35 to 65 µm it falls to about half again, and once more in the last step. It is the rule of the air, in a sea that is thinner than a fingernail. Perrin writes that he felt a strong emotion when he saw these numbers for the first time [@perrin1913].

## Weigh a molecule

The rest is the rule of three. We need the half height and the weight of a grain.

@fig:ato-perrin-log-line gives the half height. On its axis each step down is a half, so a fall by equal shares is a straight line.

::: figure fig:ato-perrin-log-line {fig=p1-01-perrin-log-line width=0.85}
The number of grains against the height above the lowest level. The line is our fit to Perrin's four numbers. It takes 29.3 µm for each half. The dashed line is for grains with a radius 10 percent larger.
:::

::: example ex:ato-weigh-a-molecule (The mass of one molecule of air)
Perrin's grains had the radius 0.212 µm. A cubic centimetre of the resin weighed 0.2067 g more than a cubic centimetre of water. How heavy is a molecule of air?

*The grain.* Its volume is
$$ V = \frac{4}{3}\pi r^3 = \frac{4}{3}\pi \times (\qty{2.12e-5}{cm})^3 = \qty{3.99e-14}{cm^3}. $$
The water carries a part of the grain, so only the difference of the densities pulls it down:
$$ m = V \Delta\rho = \qty{3.99e-14}{cm^3} \times \qty{0.2067}{g/cm^3} = \qty{8.25e-15}{g}. $$

*The comparison.* The air halves in 5.9 km, which is $5.9\times10^9$ µm, and the grains halve in 29.3 µm. The air has the longer half height by the factor
$$ \frac{\qty{5.9}{}\times10^9}{\qty{29.3}{}} = \qty{2.01}{}\times10^8, $$
so its molecule is lighter by this factor. It weighs $8.25\times10^{-15}\ \text{g} / (2.01\times10^8) = 4.1\times10^{-23}$ g.
:::

Read that once more. A yellow resin, a microscope with a screw, much patience, and there is the mass of a thing that nobody can see: $4.1\times10^{-23}$ g.

Now one more step. Chemists knew the mass of one *mole* of a gas long before they knew the mass of a molecule. A mole is a fixed large number of things, and @sec:the-mole makes that precise. One mole of air weighs 28.97 g [@williams2024]. So the number of molecules in it is
$$ \frac{\qty{28.97}{}\ \text{g}}{\qty{4.1e-23}{}\ \text{g}} = \qty{7.1e23}{}. $$
Perrin proposed to name this number after Amedeo Avogadro [@perrin1910]. It is written $N_\mathrm{A}$.

## The law in one line

We went through the air to see the reason. A law with symbols does the same in one line, and it also takes care of the temperature: in warmer water the kicks are stronger and the grains reach higher.

::: model mod:ato-perrin-column (A column of grains) {lean="none: a law of statistical physics that is taken over here"}
Let $N$ be the number of grains at the height $y$ above a level that has $N_0$ of them. Then
$$ \ln\frac{N}{N_0} = -\frac{N_\mathrm{A} V \Delta\rho\, g}{RT}\,y. $$ {#eq:ato-perrin-column}
Here $V$ is the volume of a grain and $\Delta\rho$ the density of the grain less that of the water. The letter $g$ is the pull of the Earth on each kilogram, 9.81 m/s². $T$ is the temperature in kelvin, and $R$ is the gas constant, $\const[4]{R}$, which @sec:one-law-for-all-gases explains.

*It holds* for grains that are all alike, do not stick and are far enough from each other, after enough time.
:::

We take this law from physics and do not derive it. Check it against the picture. A heavier grain, with more $V\Delta\rho$, gives a faster fall. A higher $T$ gives a slower one. The right side is a straight line in $y$, and it goes through zero at $y = 0$, where $N = N_0$.

::: example ex:ato-perrin ($N_\mathrm{A}$ from the slope)
The fit of @fig:ato-perrin-log-line has the slope $-0.0236$ for each micrometre, or \qty{2.36e4}{m^{-1}} in size. The water had 20 °C. What is $N_\mathrm{A}$?

Solve @eq:ato-perrin-column for it. The size of the slope is $N_\mathrm{A} V \Delta\rho\, g/(RT)$, and with $V\Delta\rho = \qty{8.25e-18}{kg}$
$$ N_\mathrm{A} = \frac{\qty{2.36e4}{m^{-1}} \times \const[4]{R} \times \qty{293}{K}}{\qty{8.25e-18}{kg} \times \qty{9.81}{m/s^2}} = \qty{7.1e23}{mol^{-1}}. $$

It is the same number as by way of the air, and it has to be, because the air obeys the same law.
:::

The value of today is $6.022\times10^{23}$. Perrin's four numbers give one that is 18 percent too high. Is that bad? Think of what could be wrong. The radius enters with its third power, because the volume is $\frac{4}{3}\pi r^3$. If each grain were only 5.7 percent larger than he thought, the result would drop by the whole 18 percent. That is an error of 0.012 µm, forty times less than a wave of green light. He had several ways to measure a radius, and they agreed. Still, this is the likely weak spot. The data lab at the end of the chapter lets you try it.

Rather than ask why it is off by a sixth, ask how surprising it is that it is not off by a factor of a thousand.

## Thirteen ways

"All right," says the friend. "You assumed that a grain is a large molecule. You put a story in, and a number came out. A wrong story also gives a number."

She is right again, and Perrin knew it. One count could be luck. So he collected others. The first, from the way a gas flows, was older than his own work. Grains gave four: how they thin out, how far they get, how they turn, how they spread. Light that molecules scatter gives two: the blue of the sky, and the clouding of a liquid near its critical point. The glow of a hot body gives one, and so does the charge on droplets in a gas. Radioactive matter gives four, for example by the helium that it makes. The table on page 289 of his book has thirteen numbers [@perrin1913], and @fig:ato-perrin-table puts them on one line.

::: figure fig:ato-perrin-table {fig=p1-01-perrin-table width=1}
The thirteen values of 1913 for the number of molecules in one mole [@perrin1913]. Perrin put a question mark behind the blue of the sky. The dashed line is the value of today.
:::

They lie between 6.0 and 7.5, in units of $10^{23}$. Suppose that there were no molecules. Then nothing would tie the colour of the sky to the dance of a resin in water, and the thirteen numbers would have no reason to be alike. They could differ by any power of ten. Perrin wrote that one is "seized with admiration" before the miracle of such an agreement [@perrin1913] (our translation). He called the reality of molecules nearly certain after that, and not more than nearly.

This is what it means to believe in a thing that you do not see. You find many ropes that lead to it from different sides, and they all end at the same place.

::: remark rem:ato-furnace (The man at the furnace)
Perrin has a fine picture for how strong the tie is. Take two of the thirteen laws and remove the number of molecules from them. What stays is a link between two things that can be seen: the yellow light from the mouth of a furnace, and the speed at which grains spread in water. So the person who watches the furnace could find a mistake in the notes of the person at the microscope, and neither of them needs to say the word *molecule* [@perrin1913].
:::

::: check chk:perrin-counts
1. Grains halve in 29.3 µm. What share is left at a height of 88 µm?
2. Another sort of grain has twice the radius, the same resin and the same water. What is its half height?
3. Helium is about seven times as light as air. If the Earth had an atmosphere of pure helium, how high would you climb to halve it?
4. Why does Perrin have to wait an hour before he counts?
5. A friend says: "You cannot see a molecule, so it is only a belief." Give an answer with two of the thirteen ways.
:::
