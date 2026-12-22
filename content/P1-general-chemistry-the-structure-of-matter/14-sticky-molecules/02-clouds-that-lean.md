---
title: Clouds that lean
---

Of every 100 particles in the air of your room, about one is an atom of argon. It is a loner. Its shell is full, it makes no bonds, and its cloud of electrons is round, so it has no dipole. It is hard to think of a thing with less to hold on to.

Cool argon to 87 K, and it becomes a liquid. Its atoms hold each other. There must be a pull that needs no bond, no charge and no dipole. Every atom and every molecule must have it.

## A shallow valley

<!-- chb:allow W006 the depth of a valley is a number in kJ/mol -->
In @sec:bon-where-the-pull you followed two hydrogen atoms that come closer. The energy went down into a valley, 458 kJ/mol deep. Two atoms of argon have a valley too. @fig:sti-shallow-valley shows both.

::: figure fig:sti-shallow-valley {fig=p1-14-shallow-valley width=1}
Left: the energy of two atoms against the distance of their nuclei, for hydrogen and for argon on one scale. Right: the curve of argon, with the scale of the energy stretched 200 times. The curve of argon is the model of @eq:sti-well.
:::

On the scale of a chemical bond the curve of argon looks flat, but for the wall. Stretch the scale 200 times, and the valley appears. The most careful calculations put its lowest point at 376 pm and 1.19 kJ/mol below zero [@patkowski2010]. Compare that with a bond. The two atoms stay five times as far apart as those in $\ce{H2}$, and it takes nearly 400 times less energy to part them.

At room temperature $RT$ is 2.48 kJ/mol. This is more than the whole depth of the valley. So two argon atoms that meet in the air fall in, get a kick, and are out again. At 87 K, the boiling point, $RT$ is only 0.73 kJ/mol. Now the valley can hold them.

::: model mod:sti-well (A shallow valley between two molecules) {lean="none: a model of measured and computed energies, with no statement to prove"}
The energy of two small round molecules at the distance $r$ is described well by
$$ E(r) = \varepsilon\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^{6}\right]. $$ {#eq:sti-well}
Here $r_0$ is the distance at the lowest point and $\varepsilon$ is the depth of the valley. For argon $r_0 = \qty{376}{pm}$ and $\varepsilon = \qty{1.19}{kJ/mol}$. The first term is the wall: the clouds of two molecules that already hold all the electrons they can do not go through each other. The second term is the pull.
:::

The formula carries the name of John Lennard-Jones. Test it at one point. At $r = r_0$ both brackets are 1, so $E = \varepsilon(1 - 2) = -\varepsilon$. That is the bottom. Now go to twice the distance. The pull has the factor $2\times(1/2)^6 = 1/32$. Only 3 percent of the depth is left. So a molecule feels the neighbours that it touches, and next to nothing of the others.

This makes a bold test possible. In solid argon each atom touches 12 others, like an orange in a tight pile. That makes 12 valleys for each atom. But each valley belongs to two atoms, so we may count only six for one. To take a mole of atoms apart should cost about $6 \times \qty{1.19}{kJ/mol} = \qty{7.1}{kJ/mol}$. Boiling the liquid costs 6.5 kJ/mol [@rossini1952, p. 544]. In a liquid the pile is a little loose, and some neighbours are missing. The valley of two atoms explains the boiling of a whole pot.

::: simulation sim:sti-sticky-balls (One valley and a whole gas) {sim=sticky-balls}
The program gives argon atoms the valley of @eq:sti-well and lets them share a box. At each temperature it writes $pV/(RT)$, the number of @sec:real-gases that is 1 when the simple law is right. Beside it stands what the pushes add and what the pulls take away.

- Run it without any change. Near which temperature do pushes and pulls cancel? Then give the gas more room with `-room 2`, and less with `-room 0.1`. Does the temperature move?
- At 200 K the pulls take much more away than at 700 K, and yet the valley is the same. What has changed?
- In a thin gas the program lets them cancel at 489 K. Measured argon does it near 406 K [@webbook2026, argon, isobar at 1 bar]. Try a valley of another shape, `-depth 0.990 -bottom 381.5`. What can a formula have right at the bottom of the valley and still have wrong?
:::

## How can a neutral atom pull?

We know now how strong the pull is. We do not know where it comes from. An argon atom has 18 electrons and 18 protons, and seen from afar they cancel.

But think of the cloud as electrons that are somewhere at each moment. On average they are spread evenly around the nucleus. At one moment there may be a few more on the left side than on the right. Then the atom has a negative side and a positive side for this moment. It is a dipole, a tiny one that is gone at once and comes again in another direction.

What does the neighbour do? Look at @fig:sti-clouds-lean, and cover the right atom of each pair with a finger. The left cloud leans to the left, so its right side is bare and positive. This side pulls at the electrons of the neighbour. Now lift the finger: the cloud of the neighbour leans to the left as well. Plus faces minus, and the two atoms pull each other.

::: figure fig:sti-clouds-lean {fig=p1-14-clouds-lean width=1 interactive=clouds-lean}
Three moments of two atoms without charge. The black dot is the nucleus, and the disc is the cloud of electrons. The leans are drawn far too large. When one cloud leans, the other one leans with it, and the arrows show the pull.
:::

And if the left cloud leans to the other side? Then its negative side faces the neighbour and pushes the electrons there away. The neighbour leans to the right, and again plus faces minus. The direction of the lean does not matter. If the two clouds leaned without regard to each other, they would push as often as they pull. But the neighbour follows, and so every lean ends in a pull.

The distance enters twice. The push of a small dipole on a cloud becomes eight times weaker at twice the distance. So the neighbour leans eight times less. Then this lean must act back over the same distance, and that costs a factor of eight once more. The energy falls by $8 \times 8 = 64 = 2^6$. This is where the sixth power in @eq:sti-well comes from.

The pull between clouds that lean together is called the **dispersion force**. The careful calculation is done with quantum mechanics, and there nobody asks which cloud leaned first. The two clouds are one system, and it has a little less energy when their electrons move in step.

## More electrons, a stronger pull

A large cloud with many electrons, some of them far from the nucleus, is easy to shift. A small one that sits tight is not. So the pull should grow from the top of the periodic table to the bottom. You can see it in a school cupboard behind glass: chlorine is a gas, bromine a liquid, iodine a solid. All three are molecules of two equal atoms, without a dipole. @fig:sti-halogens-line has the numbers, with the noble gases beside them.

::: figure fig:sti-halogens-line {fig=p1-14-halogens-line width=1}
Boiling points at the pressure of the air at sea level, for particles without any dipole. Values from [@rossini1952], neon from [@webbook2026], bromine and iodine computed from the vapour pressures in [@linstrom2026].
:::

Both lines rise all the way. Helium is at the bottom, with two electrons close to the nucleus. It boils at 4.2 K, lower than any other substance of this book. Fluorine and argon both have 18 electrons, and they boil at 85 K and 87 K. That looks as if the number of electrons were the whole story.

It is not. Krypton has 36 electrons and boils at 120 K. Chlorine has only 34, and it boils at 239 K, twice as high. In chlorine the outer electrons are held less tightly, and the molecule is long. It can lay its side against a neighbour. So count electrons only to compare molecules of one kind. Within one family the rule is safe. Between families it is a first guess.

## Touching counts

Can we test the touching surface by itself, with the number of electrons kept the same? Nature has made the test for us. There are three molecules with the formula $\ce{C5H12}$.

::: example ex:sti-pentanes (Same atoms, other shape)
All three molecules of @fig:sti-three-pentanes have 5 carbon atoms, 12 hydrogen atoms and $5\times6 + 12 = 42$ electrons. None has a dipole worth the name. Their boiling points are 36.1 °C, 27.9 °C and 9.5 °C [@rossini1947, p. 132]. Which one belongs to which molecule?

The long chain can lie along another long chain, and the two touch over their whole length. The round one touches its neighbours only at a few points, as two balls do. The more surface touches, the more parts of the clouds are close enough to lean together. So the chain boils highest and the ball lowest. In a room of 20 °C the first is a liquid and the last a gas.
:::

::: figure fig:sti-three-pentanes {fig=p1-14-three-pentanes width=1}
Pentane, 2-methylbutane and 2,2-dimethylpropane, with their boiling points. From left to right the molecule becomes rounder.
:::

Make the chain longer, and both things grow, the number of electrons and the surface. You know the results from daily life. @fig:sti-chain-length goes from natural gas to petrol.

::: figure fig:sti-chain-length {fig=p1-14-chain-length width=1}
Boiling points of the straight chains from $\ce{CH4}$ to $\ce{C9H20}$ [@rossini1947, pp. 132 to 135]. Hollow points are gases at 20 °C.
:::

Each carbon atom more lifts the boiling point. But the steps shrink: 73 degrees from one carbon to two, 25 degrees from eight to nine. A tenth link adds less to a long chain than a second one to a short chain. Go on to twenty and more carbon atoms, and you have the wax of a candle. It is solid in your hand, and nothing but clouds that lean holds its molecules together.

So a weak pull can become a strong one, if it acts in many places at once. No animal shows this better than the gecko. It runs up a wall of glass and hangs from the ceiling. There is no glue on its feet. Its toes carry rows of fine hairs, and each hair splits into tips about 0.2 µm wide (@fig:sti-gecko-foot).

::: figure fig:sti-gecko-foot {fig=p1-14-gecko-foot width=1}
From the toe of a gecko to the molecules that touch the wall. A drawing after the text of [@autumn2002]. The shapes and sizes are not to scale.
:::

In 2002 a group around Kellar Autumn measured the pull of one hair [@autumn2002]. It was about 40 µN, the weight of 4 mg. They also asked what makes the pull. If a thin film of water did it, the hairs would hold better on a surface that water wets. They held as well on one that repels water. That leaves the dispersion force. A single hair holds next to nothing, but the animal has a great many of them.

Then why do two cups not stick together when you stack them? They touch at a few points only. Under a microscope each surface has hills and valleys, and where the gap is some nanometres wide next to nothing of the pull is left. The hairs of the gecko bend into the valleys.

::: model mod:sti-dispersion (Clouds that lean together) {lean="none: a model in words, tested by boiling points"}
Any two molecules pull each other, because their clouds of electrons shift together. The energy of this pull falls with the sixth power of the distance. It is larger when the molecules have more electrons, when these are held loosely, and when the molecules touch over a larger surface. The picture of a cloud that leans is an aid to thinking. The strength of the pull has to be measured or computed.
:::

This pull is always there. Whatever else acts between two molecules comes on top of it. In many substances it is the largest part, even when the molecules have a dipole. How can that be? The next section weighs one against the other.

::: check chk:clouds-that-lean
1. Which boils higher, $\ce{SiH4}$ or $\ce{CH4}$? Give a reason, and look at the numbers of electrons.
2. Two molecules of the model of @eq:sti-well stand at three times the distance $r_0$. Which part of the depth is left?
3. "The atoms of helium do not pull each other, because helium has no charge." What is wrong with this sentence, and which number shows it?
4. Butane boils at $-0.5$ °C. Its isomer $\ce{(CH3)3CH}$ has the same number of electrons. Does it boil higher or lower?
5. Why does a gecko need many thin hairs, and not one thick pad?
:::
