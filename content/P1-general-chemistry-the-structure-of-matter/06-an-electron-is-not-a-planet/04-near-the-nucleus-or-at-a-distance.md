---
title: Near the nucleus or at a distance?
---

The cloud is thickest at the nucleus. So the electron is most often close to the nucleus. Is that right? Count the dots before you say yes.

## Dots in a shell {#sec:orb-dots-in-a-shell}

Think of the people who live in a round city. The houses stand close together in the centre, and farther out there are gardens. Where do most people live, at the centre? The square kilometre around the town hall is the most crowded one. But there is only one such square kilometre. The ring at 5 km from the town hall has many more, and with them more people.

An atom is a city in three dimensions. Cut the room around the nucleus into shells of the same thickness, like an onion. @fig:orb-shells-of-an-onion shows how fast they grow. The room of a thin shell is its surface times its thickness, and the surface of a ball is $4\pi r^2$. At twice the distance there is four times the room.

::: figure fig:orb-shells-of-an-onion {fig=p1-06-shells-of-an-onion width=0.85}
Five shells of the same thickness. The little ball in the middle has the room 1, and the fifth shell has 61 times as much.
:::

So two things pull against each other. The density falls on the way out, and the room grows. The number of dots in a shell is the one times the other. The table works it out for shells that are 1 pm thick, and for 10,000 dots of the lowest level of hydrogen.

| Distance, pm | Density, $10^{-6}$ per $\text{pm}^3$ | Room of the shell, $\text{pm}^3$ | Dots of 10,000 |
|---:|---:|---:|---:|
| 5 | 1.78 | 314 | 5.6 |
| 20 | 1.01 | 5030 | 51 |
| 53 | 0.291 | 35,200 | 102 |
| 100 | 0.0491 | 126,000 | 62 |
| 200 | 0.00112 | 503,000 | 5.6 |

Compare the first row with the last. At 5 pm the cloud is sixteen hundred times as thick as at 200 pm. The shell there is sixteen hundred times as small. So both shells get the same number of dots. Between them the number climbs to a highest point, and @fig:orb-density-times-shell shows where. It lies at $a_0$, which is 53 pm.

::: figure fig:orb-density-times-shell {fig=p1-06-density-times-shell width=1}
The density times the room of the shell gives the dots in the shell. The first curve is highest at the nucleus, the third at 53 pm, and both belong to the same cloud.
:::

Now you have two true sentences, and they do not fight. *The densest place is the nucleus.* *The most common distance is 53 pm.* The first compares pieces of room of the same size. The second compares shells, and these are not of the same size. When you hear that an electron is "mostly" somewhere, ask which of the two is meant. In the home lab of this chapter you will make both graphs with a pen and a sheet of paper.

The third graph has a name. It is the [radial distribution]{.idx} of the orbital, and we will draw it for others too. At the nucleus itself it is zero. This does not mean that the electron is never there. It means that a shell of no size has no room.

## How many dots are inside? {#sec:orb-how-many-inside}

Add up the shells from the nucleus outward, and you know how many dots lie inside a ball. For this cloud the sum can be written down in one line. Call $x = r/a_0$ the distance counted in Bohr radii. The share of the dots within this distance is
$$ 1 - \mathrm{e}^{-2x}\,(1 + 2x + 2x^2). $$ {#eq:orb-inside}

::: example ex:orb-inside (Within one, two and four Bohr radii)
For $x = 1$ the share is
$$ 1 - 5\,\mathrm{e}^{-2} = \qty{0.323}{}. $$
So only 32.3 percent of the dots lie within the radius of Bohr's circle. For $x = 2$ the bracket is $1 + 4 + 8 = 13$, and the share is
$$ 1 - 13\,\mathrm{e}^{-4} = \qty{0.762}{}. $$
For $x = 4$ it is $1 - 41\,\mathrm{e}^{-8} = 0.986$.
:::

This answers the question from the start of the chapter. You had 1000 atoms, and you guessed how many electrons are farther out than 106 pm, which is two Bohr radii. It is $1 - 0.762 = 0.238$, so about 238 of them. If you said "none", you had an orbit in mind. A planet does not leave its orbit. A cloud has no such border.

@fig:orb-chance-inside has the share for every distance.

::: figure fig:orb-chance-inside {fig=p1-06-chance-inside width=0.85}
The share of the dots within a ball around the nucleus. Half of them lie within 71 pm.
:::

The curve comes close to 100 percent and never gets there. There is always a small rest. Within 222 pm there are 99 of 100 dots, and one is farther out.

## Where does the atom end? {#sec:orb-where-does-the-atom-end}

So a cloud has no edge, and still you need to draw it. Books agree on a line. They draw the surface within which 90 percent of the dots lie. For the lowest level of hydrogen this is a ball of 141 pm (@fig:orb-boundary-surface).

::: figure fig:orb-boundary-surface {fig=p1-06-boundary-surface width=0.85}
The same cloud, drawn in two ways. **Simulated** on the left. Some brown dots seem to lie inside the circle. They are in front of the ball or behind it.
:::

Each picture hides something. The dots hide the border, since there is none. The smooth ball hides that the inside is not filled evenly, and that one dot in ten lies outside. It looks like a skin, and there is no skin. The radial graph hides the direction. When you see a smooth ball or a smooth dumbbell in a book, add in your mind: *90 percent, and thickest somewhere inside.*

And what became of Bohr's circle? @fig:orb-cloud-not-orbit puts it beside the cloud.

::: figure fig:orb-cloud-not-orbit {fig=p1-06-cloud-not-orbit width=0.85}
Bohr's orbit and the cloud, on one scale. **Simulated** on the right. The dashed circle has the radius of the orbit.
:::

Both have the energy of $-13.6$ eV, and both know the length 53 pm. In the orbit it is the only distance. In the cloud it is the most common one, and the mean is one and a half times as long, 79 pm. The orbit is flat, and the cloud is round on all sides. Bohr's number was good, and his picture was not.

::: simulation sim:orb-hydrogen-orbitals (An atom of your own) {sim=hydrogen-orbitals}
The program computes the clouds of one electron around one nucleus. For the lowest level it writes the radial graph, the share of the dots within each distance, and the places of a thousand dots.

- Throw another thousand dots with `-seed 7`. Count those that are farther out than 106 pm. How near do you come to 238, and what does `-seed 8` give?
- Give the nucleus the charge 2 with `-charge 2`. Guess first: where is the most common distance now?
- Take a nucleus that is not a point, but soft and wide, with `-soft 30`. Real nuclei are not like that. Does the cloud move in or out, and does the level go up or down?
:::

::: check chk:near-the-nucleus-or-at-a-distance
1. A friend says: "The radial graph is zero at the nucleus, so the electron is never there." What did he mix up?
2. How much more room has a shell at 150 pm than a shell of the same thickness at 50 pm?
3. Compute the share of the dots within three Bohr radii.
4. A book draws 1s as a smooth ball. Name two things that this drawing hides.
:::
