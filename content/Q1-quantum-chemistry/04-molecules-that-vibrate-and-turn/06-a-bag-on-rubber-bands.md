---
title: A bag on rubber bands
---

**Not yet tested by a person.** We planned this lab on paper and with a small program. No person has done it for the book yet, and each time that we print here is computed.

## The question

@eq:vib-omega says how a mass on a spring swings: four times the mass, twice the time. Does a chain of rubber bands know this rule? And if the rule is good for a bag of salt, how much faster does a hydrogen atom swing on its bond?

Write your prediction before you start. The bag with 50 g needs about ______ seconds for ten swings, and the bag with 200 g needs about ______ seconds.

::: lab lab:vib-bag-on-bands (The time of a swing) {kind=home kit=kitchen,measuring,pharmacy adult=true materials="salt 200 g, rubber-band 8 pieces, safety-glasses 2 pieces, pocket-scale 1 piece"}

A small cloth bag with salt hangs on a chain of rubber bands and swings up and down. Two persons do this lab, one for the bag and one for the watch, and one of them is an adult. It takes about an hour.

::: safety {ghs=none}

Read this box to its end before the first step. The danger here is a band that snaps, so the eyes come first.

- **Safety glasses:** a band under load can snap and fly into an eye. So each person in the room wears safety glasses as long as something hangs on the bands, and each face stays to the side, never above or below the chain.
- **Latex:** the bands are of natural rubber. So this lab is not for a person with an allergy to latex, and not for a home where such a person lives.
- **Small children and pets:** a small band can choke a child. So nobody under six and no pet is in the room. Count the bands before and after.
- **The load:** at most 200 g of dry table salt in a sewn or tied bag, and nothing hard. It hangs a few centimetres above a soft cushion on a low table. No hand and no foot is below it, because it can fall.
- **The bands:** only new, wide ones without cracks. Nobody stretches them by hand, and the bag is pulled down by 2 cm and not more.
- **The scale:** a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Afterwards:** the salt has been in a bag of cloth, so nobody eats it. It goes down the sink with water. The bands go into the waste bin.
- **If something goes wrong,** call the poison centre or the emergency number of your country. When a band has hit an eye, a doctor must look at it on the same day. Write the number here before you start: ______

:::

**On the table.**

- Up to eight new, wide rubber bands, all from one packet.
- A small bag of close cloth that holds the grains, and a string to tie it. A small clean sock will do.
- 200 g of dry table salt, and a pocket scale.
- A broom, two chairs of the same height, a low table and a soft cushion.
- A watch that shows tenths of a second, a ruler, squared paper, and safety glasses for each person.

**The chain.** @fig:vib-lab-bag-on-bands shows it.

1. Put on the safety glasses. Loop four bands into a chain, one through the next. Draw the loops closed and do not stretch the bands.
2. Put the stick of the broom through the first band. Lay the broom across the backs of the two chairs and tie it there. Nobody sits on the chairs. The low table with the cushion stands between them.
3. Weigh the empty bag with its string and write this mass down. Then weigh 50 g of salt into it. Tie the bag, and tie it to the last band.
4. Let the bag down slowly until the bands carry it. It must hang about 5 cm above the cushion. Take away a band or add one, or put a book under the cushion.

::: figure fig:vib-lab-bag-on-bands {fig=q1-04-lab-bag-on-bands width=0.95}
The bag hangs a few centimetres above the cushion. Both faces are to the side of the chain, and nobody has a hand below the bag.
:::

**The readings.**

5. Hold the bag at its side with two fingers, pull it down by 2 cm, and let it go. It should swing up and down and not to the side.
6. Count "zero" at a lowest point and start the watch. Stop it at "ten". Do this three times.
7. Do the same with 100, 150 and 200 g. Before each one, bring the cushion to 5 cm below the bag again. Between two loads take the bag off the chain, and let the chain hang empty.

| Salt, g | Ten swings, s | again | again | One swing $T$, s | $T^2$, s² |
| ---: | --- | --- | --- | --- | --- |
| 50 | | | | | |
| 100 | | | | | |
| 150 | | | | | |
| 200 | | | | | |

:::

## A line that misses zero

One swing takes $T = 2\pi/\omega$. With @eq:vib-omega the square of it is
$$ T^2 = \frac{4\pi^2}{k_\mathrm{f}}\,m . $$ {#eq:vib-period}
So draw $T^2$ against the mass of the salt. @fig:vib-lab-period-plot has the line for an invented chain with 12 N/m. Its ten swings take 4.5, 6.1, 7.3 and 8.4 seconds.

::: figure fig:vib-lab-period-plot {fig=q1-04-lab-period-plot width=0.9}
What we expect, computed and not measured. The line does not go through zero, because the bag and a part of the bands swing too.
:::

*The slope* gives the force constant: $k_\mathrm{f} = 4\pi^2/\text{slope}$. Our line rises by 0.494 s² for 150 g, and this gives 12 N/m again.

*The place where the line cuts the axis* is not zero. It lies near −12 g in our model. With no salt at all there is still something that swings: the bag, the string, and a part of the chain. The upper end of the chain does not move and its lower end moves with the bag, so about a third of its mass counts. Does your line cut the axis near the mass of your bag plus one third of the chain?

**From the bag to the atom.** Compare your bag of 100 g with the H atom in $\ce{HCl}$. The spring of the bond is about 40 times as stiff as our chain. That is not much. The mass is what counts, $\qty{1.6e-27}{kg}$ in place of 0.11 kg. In our model
$$ \frac{\omega(\ce{HCl})}{\omega(\text{bag})} = \sqrt{\frac{516}{12} \times \frac{\qty{0.112}{}}{\qty{1.627e-27}{}}} = \qty{5.4e13}{} . $$
While the bag swings once, the bond swings fifty million million times. Put in your own numbers.

And the ladder? One step of the bag is $\hbar\omega = \qty{1.1e-33}{J}$. The swing of 2 cm has 2.4 mJ, and that is some $10^{30}$ steps. No instrument will ever see one of them.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The bag swings to the side, too.** Then you pulled to the side. Let it come to rest and start again.
- **It comes to rest before ten.** Rubber turns motion into heat. Count five swings, or start with a new band.
- **The first swings of 50 g are too fast to count.** Film the bag with a phone and count in the film.
- **Your points lie on a bend and not on a line.** That can be true and no mistake. Rubber is not a perfect spring. A chain that gets softer under a load swings more slowly than @eq:vib-period says. You have found an anharmonicity on a kitchen chair.

## Change one thing

- Two chains side by side carry one bag. What do you expect for the time? Compute first.
- Six bands in place of four, if there is room above the table. Does the chain get stiffer or softer, and does $T$ go up or down?
- Pull down by 1 cm in place of 2. Does the time of one swing change? For a perfect spring it does not. Never pull farther than 2 cm.
