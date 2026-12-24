---
title: Grains That Will Not Sink
---

## Eight centimetres in a day {#sec:tap-eight}

A pebble falls through a glass of water in a moment. Grind the pebble to dust, stir it in, and the water stays cloudy for days. It is the same rock with the same density. What changed is the size.

Two things pull at a grain in water. Its weight, less the weight of the water that it pushes aside, pulls it down. This goes with its volume, so with the third power of the diameter $d$. The friction of the water holds it back, and for a small and slow ball it goes only with the first power of $d$. The two balance almost at once, and from then on the grain sinks with a steady speed. George Stokes found the friction in 1851 [@wikipediastokeslaw2026]. We take it as given, and P4 uses it for another purpose, for molecules that meet (@eq:cro-stokes-einstein).

::: law law:tap-stokes (How fast a small ball sinks) {evidence="measured in many liquids, and derived by Stokes" lean="none: physics of a liquid"}
A ball with the diameter $d$, which is heavier than the water by $\Delta\varrho$ in each cubic metre, sinks with the speed
$$ v = \frac{\Delta\varrho\; g\; d^{2}}{18\,\eta}. $$ {#eq:tap-stokes}
Here $g = 9.81\ \mathrm{m/s^2}$, and $\eta$ is the viscosity of the water, $1.0\times 10^{-3}$ Pa s at 20 °C. The law holds for a ball that sinks slowly, so that the water closes behind it without a whirl.
:::

::: example ex:tap-clay (A grain of clay and a floc)
How long does a grain of 1 µm need for the 3 m to the ground of a settling tank? Take a density of 2650 kg/m³ for the rock and 1000 kg/m³ for the water.

A guess first: a day is long, so an hour or two.

The sum: $\Delta\varrho = 1650$ kg/m³, and
$$ v = \frac{1650 \times 9.81 \times (1.0\times 10^{-6})^2}{18 \times 1.0\times 10^{-3}} = 9.0\times 10^{-7}\ \mathrm{m/s}. $$
This is 7.8 cm in a day. For 3 m the grain needs 39 days.

Now a floc. It is a loose heap of many grains with water in all its gaps, so it is hardly heavier than water. Take 10 kg/m³ more, and a diameter of 0.5 mm:
$$ v = \frac{10 \times 9.81 \times (5.0\times 10^{-4})^2}{18 \times 1.0\times 10^{-3}} = 1.4\times 10^{-3}\ \mathrm{m/s}. $$
It falls 3 m in 37 minutes.

*What this means:* the works of our invented town has 3.6 hours. The floc is down in time, and the grain is still at the top. The floc is 1500 times faster, although it is a hundred and sixty times "lighter in water". Size wins, because it counts twice.
:::

::: figure fig:tap-speed-against-size {fig=e2-09-speed-against-size width=1}
The speed of sinking against the diameter, both in powers of ten. The upper line is rock, the lower one a loose floc. The dashed line is the speed that brings a grain down by 3 m in 3.6 hours. Computed with @eq:tap-stokes, and drawn only as far as the law holds.
:::

Look at the slope of the lines in @fig:tap-speed-against-size. Ten times the size gives a hundred times the speed. And look at the left end. A grain of 0.1 µm sinks less than one millimetre in a day. The pushes of the water molecules move it about just as far (@exr:tap-ten-microns). Such a grain will not settle in a year. A solid that stays up in a liquid like this, in grains too small to see, has the name *colloid*.

## Why do they not stick together? {#sec:tap-why-not}

The answer to small grains is large grains. In a glass of muddy water thousands of grains meet each second. Two that touch could hold on to each other, because between all matter there is a weak pull when it comes close enough. Why do they not?

They have a charge, and in river water it is mostly the same one: clay and brown matter are negative [@wikipediacoagulation2026]. Two negative grains push each other away before they are near enough for the weak pull (@fig:tap-grains-push-apart). The positive ions of the water gather around each grain like a cloud. From far away the grain looks neutral. But when two grains come close, their clouds meet first, and they push.

::: figure fig:tap-grains-push-apart {fig=e2-09-grains-push-apart width=1}
Left: two grains with a negative surface, each with a cloud of positive ions. The clouds meet, and the grains part. Right: the energy of two grains against their distance. They would have to climb a hill before they fall into the hole. A drawing, not to scale.
:::

So the works must take the hill away. There are two ways. More ions of any salt make the cloud thinner, and the grains come nearer to each other before they push. Some of the mud of a river grows to flocs where it meets the salt of the sea [@wikipediaturbiditymaximum2026]. But that is far too much salt for a drink. The better way is an ion with a high charge that sits down on the grain and cancels its charge. Then little is enough.

::: figure fig:tap-salt-makes-them-meet {fig=e2-09-salt-makes-them-meet width=1 interactive=floc-grows}
The same grains, before the salt and after it. With positive ions of high charge on their skin they do not push any more, and where they touch they stay. The moving figure adds one meeting after the other. A drawing.
:::

The salts that do this in a works are those of aluminium and iron. Their ions have the charge 3+. And they do a second thing. In water that is about neutral, aluminium and iron form solid hydroxides (@law:sto-ksp):
$$ \ce{Al^3+ + 3 HCO3- -> Al(OH)3 + 3 CO2}. $$ {#eq:tap-alum}
The hydroxide is a white jelly. It grows between the grains, wraps them up and takes them along. The hydrogencarbonate on the left side is in nearly every river. You can read off the price from the equation: the salt eats a part of it, so the water gets a little more acid, and a works must watch its pH. For aluminium the jelly forms best between pH 5.5 and 7.7 [@wikipediawaterpurification2026].

::: definition def:tap-flocculation (Flocculation) {lean="none: a definition"}
**Flocculation** is the growth of small grains in a liquid to loose flakes that are large enough to settle or to be filtered. Before it, a salt must take away the charge that keeps the grains apart. This first step is often given a name of its own, *coagulation*.
:::

::: figure fig:tap-three-views {fig=e2-09-three-views-floc width=1}
Three views of one glass. Left, what you see: brown water, and an hour later clear water over mud. In the middle, what the grains do. Right, what the symbols say.
:::

*Why slowly?* In a works the salt is stirred in fast, so that it is everywhere before the jelly has formed. Then paddles turn slowly. The grains must meet, and for this they need motion. But a floc is as soft as a snowflake. If you stir hard, you tear it apart, and you have the grains back.

*How much salt?* Too little does nothing. Too much is no help either: the grains get so many positive ions that they push each other away again, now with the opposite sign. And no table gives the right amount, because each river is different, and it is different after each rain. So people in the works do what you will do in @lab:tap-milky-glass. They set up a row of jars with the same water, put a different amount of salt into each one, stir them all, and look which one gets clear [@wikipediacoagulation2026].

## Sand is no sieve {#sec:tap-sand}

After the settling some fine flocs are left. The water now goes through a bed of sand, between 0.6 and 1.2 m deep, with grains of 0.5 to 1 mm [@wikipediarapidsand2026]. Look at a grain of 0.5 mm. If three round grains touch each other, the gap between them lets a ball through that has 15 percent of their size. This is 0.08 mm, or 80 µm. A germ is about 1 µm long. It fits through eighty times over.

So the sand cannot be a sieve. And it works all the same. *Why?*

::: figure fig:tap-sand {fig=e2-09-sand-from-inside width=1}
Inside a bed of sand. The gaps are large and the way is long. The water must turn at each grain, and what is in it touches the sand again and again. What has lost its charge sticks. A drawing: a real germ is much smaller than here.
:::

The way is long. In a metre of sand the water passes some two thousand layers of grains and turns at each one. A floc or a germ touches the sand many times. If it can stick, it needs to do so only once. The charge decides again. The sand is negative as well, so a grain that kept its charge is pushed off and comes out below. If the salt fails, the sand fails. The two steps are one.

After some hours the bed is full. Then water is sent through it from below, so fast that the sand floats, and the mud goes off with the wash. Many works do this several times a day [@wikipediarapidsand2026]. T1 follows this water in the balance of a whole works.

::: check chk:tap-sink
@fig:tap-check-sink shows three grains, A, B and C, and how long each one needs for 3 m.

1. Which grain needs about a week? Which one is down within the time of our invented tank?
2. Two grains of the same rock have 2 µm and 6 µm. How many times faster is the larger one?
3. Cold water is thicker than warm water. At 5 °C the viscosity is about 1.5 times that at 20 °C. In which season does a works need larger flocs, or more time?
4. Why does a bed of sand hold germs that are eighty times smaller than its gaps?
:::

::: figure fig:tap-check-sink {fig=e2-09-check-sink width=1}
For @chk:tap-sink. The time for 3 m against the diameter of a grain of rock, with three grains. Computed with @eq:tap-stokes.
:::
