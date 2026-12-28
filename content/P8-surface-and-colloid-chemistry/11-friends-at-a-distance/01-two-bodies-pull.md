---
title: Two Bodies Pull
---

Any two molecules pull each other a little. Their clouds of electrons swing, and the swings fall into step (@mod:sti-dispersion). The pull is weak, and it dies away so fast that two molecules at ten times the distance feel a millionth of it. Between two grains with a gap of many molecules there should be nothing left. Yet there is.

::: figure fig:dlv-look-here-first {fig=p8-11-look-here-first width=1}
The one picture to keep in mind. Two equal balls with the radius $r$ stand in water. The gap $h$ goes from surface to surface, and not from middle to middle.
:::

## Each piece with each piece {#sec:dlv-each-with-each}

A grain is not one partner but millions. Each molecule of the left grain pulls each molecule of the right one. A grain with a radius of 100 nm has some hundred million molecules, so there are about $10^{16}$ pairs. Each pair counts for next to nothing. The sum does not.

::: figure fig:dlv-pull-of-pairs {fig=p8-11-pull-of-pairs width=1}
Each piece of one ball pulls each piece of the other. The near pairs count most, but there are many more far ones, and the sum falls off far more slowly than one pair.
:::

Watch what happens to the power. Take one molecule at the distance $d$ from a thick wall. The energy of one pair is $-C/s^6$, where $s$ is the distance of the two. The wall has $n$ molecules in a cubic metre. Cut the wall into thin slices, and each slice into rings around the point that is nearest. A ring with the radius $y$ in a slice at the depth $x$ has the volume $2\pi y\,\mathrm{d}y\,\mathrm{d}x$, and all its molecules have $s^2 = x^2 + y^2$. Then
$$ E = -Cn\int_d^\infty\!\int_0^\infty \frac{2\pi y\,\mathrm{d}y}{(x^2+y^2)^3}\,\mathrm{d}x = -Cn\int_d^\infty \frac{\pi}{2x^4}\,\mathrm{d}x = -\frac{\pi C n}{6\,d^3} . $$ {#eq:dlv-molecule-wall}

The sixth power has become a third. Each direction in which you add costs one power: two go with the ring, one with the depth. If you now add up a second wall, slice by slice, one more power goes, and for each square metre you get
$$ w(h) = -\frac{A_\mathrm{H}}{12\pi h^2} . $$ {#eq:dlv-walls}
All that belongs to the stuff, $\pi^2Cn^2$, has gone into one constant $A_\mathrm{H}$ (@exr:dlv-two-plates does this step). It is an energy, and it carries the name of Hugo Hamaker, who worked it out at the Philips company in 1937 [@leite2012; @utrechtoverbeek].

And two balls? Near the narrowest place each ball is almost flat. Cut both into rings around the line of the middles. At the distance $y$ from this line the gap has grown to $H = h + y^2/r$. A ring has the area $2\pi y\,\mathrm{d}y$, and this is $\pi r\,\mathrm{d}H$. So the balls are a stack of ring walls with a gap that grows, and
$$ V(h) = \pi r\int_h^\infty w(H)\,\mathrm{d}H . $$ {#eq:dlv-rings}
This works for *any* force that is short beside the radius. We shall need it a second time.

::: law law:dlv-hamaker (Two balls pull with one over the gap) {lean="none: a law of nature; the adding up of pairs is a model"}
Two equal balls with the radius $r$ and the gap $h$ have the energy of attraction
$$ V_\mathrm{pull}(h) = -\frac{A_\mathrm{H}\,r}{12\,h} . $$ {#eq:dlv-pull}
It holds for smooth balls and for $h \ll r$. The **Hamaker constant** $A_\mathrm{H}$ depends on the stuff of the balls *and* on the liquid between them.
:::

The energy is zero far away and negative near by: they are friends at a distance. From the sixth power the sum has come down to the first (@fig:dlv-sixth-becomes-first). Between 1 nm and 10 nm the pull of two molecules falls by a million. That of two balls falls by ten.

::: figure fig:dlv-sixth-becomes-first {fig=p8-11-sixth-power-becomes-first width=1}
The pull of two molecules and of two balls, each set to 1 at a distance of 1 nm. Both axes go in steps of ten. Computed.
:::

::: example ex:dlv-pull (How strong is the pull of the model grain?)
Take balls of quartz with $r = 100$ nm in water and $A_\mathrm{H} = 1.0\times10^{-20}$ J. This is our *model grain*, and it goes through the whole chapter. How large is the pull energy at 1.0 nm and at 10 nm, and how strong is the force at 1.0 nm?

$$ V_\mathrm{pull} = -\frac{1.0\times10^{-20}\times 1.0\times10^{-7}}{12\times1.0\times10^{-9}}\ \mathrm{J} = -8.3\times10^{-20}\ \mathrm{J} . $$
One $k_\mathrm{B}T$ at 25 °C is $4.12\times10^{-21}$ J, so this is $-20\,k_\mathrm{B}T$. At 10 nm it is $-2.0\,k_\mathrm{B}T$.

The force is the slope of the energy, $A_\mathrm{H}r/(12h^2)$. At 1.0 nm it is $8.3\times10^{-11}$ N.

*Is this much?* The grain weighs $6.8\times10^{-17}$ N in water. The pull of its neighbour is a million times stronger than the pull of the whole Earth. And 20 pushes of the heat are needed at the same moment to part the two.
:::

What does this mean for the dance? A grain with a neighbour at 20 nm has gained one $k_\mathrm{B}T$. Farther out, the heat does not notice the pull. Nearer, the grain does not get away. If nothing else were there, each grain that wanders into this zone would be caught.

## The water pulls as well {#sec:dlv-water-weakens-it}

The gap is not empty. Water stands in it, and water pulls too. When a grain comes near its friend, it must push away the water that stood there and that was pulled in the same way. Only the *difference* counts. This is Archimedes once more, with a pull between molecules in place of the weight.

::: figure fig:dlv-water-weakens-it {fig=p8-11-water-weakens-it width=1}
The Hamaker constant of five stuffs, in air and in water, in units of $10^{-20}$ J, after a table in [@leite2012]. For the first four the water takes away more than three quarters of the pull. For gold the table has no value in air.
:::

Look at the last line. Gold has a large constant even in water. Its electrons are free, and they swing in another way than those of water do. So Faraday's grains of gold are the most sticky friends of all. That makes his bottle all the more of a riddle.

*How sure are such numbers?* Less than the table looks. The formula wants smooth balls, and a real surface has bumps that keep the rest of it at a distance. A review tells of balls of silica that were made smoother by heat. The smoother ones gave $2.0\times10^{-21}$ J and the rougher ones $3\times10^{-22}$ J [@trefalt2016review]. The best theory for this stuff says $1.6\times10^{-21}$ J. For balls of polystyrene theory says $13\times10^{-21}$ J and the measurement $3.5\times10^{-21}$ J. Take $A_\mathrm{H}$ as a number that you know within a factor of three or so.

::: figure fig:dlv-gecko {fig=p8-11-gecko width=1}
Many small contacts make a strong hold. A gecko has fine hairs on its toes, and each hair splits into many tips. The force on one hair is from [@autumn2002]. The two patches with the same hold are our estimate.
:::

The gecko of @fig:sti-gecko-foot lives from the same sum. One hair of its foot holds about 40 µN [@autumn2002]. How much of truly flat contact would this need? From @eq:dlv-walls the force on a square metre is $A_\mathrm{H}/(6\pi h^3)$. With $10^{-19}$ J, which is usual in air, and a gap of 0.3 nm, a square with sides of 0.45 µm is enough. The palm of a hand has room for some ten thousand million such squares. It does not stick to the wall, because it touches with its highest bumps only.

::: check chk:dlv-pull (Check yourself)
@fig:dlv-check-pull shows four pairs of balls of the same stuff in water.

1. Order them by the strength of the pull energy.
2. Pair B has balls twice as large as A, and the gap is also twice as large. What about its energy?
3. Two grains stick together in water. You take the water away and put air in its place. Do they hold better or worse, if only this pull acts?
4. A friend uses @eq:dlv-pull for two balls with $r = 100$ nm and $h = 500$ nm. What is wrong?
:::

::: figure fig:dlv-check-pull {fig=p8-11-check-pull width=1}
Four pairs for the check question. The radius and the gap stand beside each pair. The gaps are drawn too wide.
:::

So grains should clump, all of them, and at once. The mud in the river does not. Something must keep the friends apart.
