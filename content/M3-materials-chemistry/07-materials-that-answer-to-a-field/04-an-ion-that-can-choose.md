---
title: An ion that can choose
---

All solids so far came back. The field went away, the charges stopped leaning, and nothing was left. Barium titanate can do something else. Its titanium ion does not wait for a field. It leans by itself, and it has two sides to choose from. Give it a push, and it changes sides. Take the push away, and it stays.

## Fourteen picometres {#sec:fie-shifted}

::: figure fig:fie-shifted-ion {fig=m3-07-shifted-ion-three-views width=1 interactive=shifted-ion-three-views}
The cell of barium titanate at room temperature from three sides, drawn from a crystal record [@cod2100858]. In the moving figure you turn it. The shift of titanium is drawn four times too large.
:::

You know this cell from @sec:pvk-held-open. Eight barium ions hold a frame that is a little too wide for titanium. Below about 120 °C the titanium ion leaves the middle and goes toward one of its six oxide ions. In the record that we use, it moves by 14 pm (@ex:pvk-shift). All cells around do the same in the same direction, and so the solid has a polarization without any field.

::: example ex:fie-polarization (From a shift to a polarization)
*The question.* How large is the polarization, if a titanium ion with the charge +4 moves by 14 pm in each cell?

*The moment of a cell.* $4 \times 1.602 \times 10^{-19} \times 14 \times 10^{-12} = 9.0 \times 10^{-30}$ C m.

*The volume of a cell.* Its edges are 400, 400 and 402 pm, so it has $6.43 \times 10^{-29}$ m³.

*The polarization.* $P = 9.0 \times 10^{-30}/6.43 \times 10^{-29} = 0.14$ C/m².

*Compare.* Crystals gave between 0.15 and 0.26 C/m² [@wikipediabariumtitanate2026]. We are at or below the low end.

*What is missing?* We moved one ion and left out that the oxide ions go the other way. The full count in @exr:pvk-charge-on-the-face gives 0.16. And no ion here is a small ball with a whole charge. Titanium and oxygen share electrons. When titanium comes nearer to one oxide ion, a part of the shared electrons moves too, and it moves the other way. A minus charge that goes down counts like a plus charge that goes up. To reach 0.26 with a shift of 14 pm, you would have to give titanium a charge of about 7.5. No ion has this charge. The number only tells how much charge moved in all.
:::

Is 0.2 C/m² much? In @sec:fie-what-plates-notice polyethylene leaned with $1.1 \times 10^{-5}$ C/m² in a field of 1 MV/m. Barium titanate leans ten thousand times more, and with no field at all.

## Two valleys {#sec:fie-two-bottoms}

::: figure fig:fie-two-valleys {fig=m3-07-two-valleys width=1}
Energy against the place of the titanium ion, from the model with two terms in @der:pvk-two-bottoms. Left, the cool crystal, at rest and in a field. Right, the warm crystal.
:::

Up and down are equally good for titanium. So its energy has two valleys, with a hill in the middle where the ion would sit in a perfect cube (@der:pvk-two-bottoms). A field tips the whole picture. One valley gets deeper, the other one shallower. When the field is strong enough, the shallow one is gone, and the ion rolls to the other side. This is a switch.

But now compute the push. In a field of 1 MV/m, one cell with its moment of about $1.7 \times 10^{-29}$ C m gains $1.7 \times 10^{-23}$ J when it points along the field. The warmth of a room brings $k_\mathrm{B}T = 4.1 \times 10^{-21}$ J to each place, about 250 times as much. A cell on its own would flicker up and down and would not care about our field at all. *So how can a crystal keep a direction for years?*

Because no cell is on its own. The plus end of one cell pulls the minus end of the next. Where one titanium ion sits high, it costs its neighbours less energy to sit high too. A field does not talk to one cell. It talks to thousands that hold each other, and for them together it is strong. You can play this with paper in @lab:fie-ions-that-choose: each square listens to its neighbours, and blocks of one direction grow from a random start.

## Blocks {#sec:fie-blocks}

A crystal of barium titanate comes from the oven and gets cool. Its cells choose, and in one place they choose up, in another place down or to the side. A region in which all of them point one way is called a [[ferroic-domain|domain]]. Chapter 8 tells more about domains, with magnets.

::: figure fig:fie-blocks {fig=m3-07-blocks-of-one-direction width=1}
Domains in a drawn crystal: fresh from the oven, in a strong field, and after the field is gone.
:::

The moments of the domains cancel, and the crystal as a whole seems to have none. Now a field comes. The domains that already point along it grow, and the others shrink. The wall between two of them moves through the crystal cell by cell. That is much easier than to turn a whole block at once. At the end nearly everything points one way. Take the field away, and most of it stays.

This is why a ceramic of many small grains can work at all. A ceramic of PZT comes from the oven with its grains and domains in all directions, and it does not answer to a push. Only after a strong field has set the domains does it become a part for a lighter or a beeper.

## Read the loop {#sec:fie-loop}

::: figure fig:fie-loop {fig=m3-07-loop-of-a-ferroelectric width=0.95}
Polarization against field for a ferroelectric. A drawn loop, not a measured one. The two points at zero field are what the solid remembers. The two points at zero polarization show how strong the field must be to make it forget.
:::

Raise the field, lower it, turn it round, and draw the polarization each time. You get a loop (compare @fig:pvk-loop-of-a-switch). Three places on it are worth a name.

- At zero field $P$ is not zero. This is the *remanent* polarization, the rest that stays.
- To bring $P$ to zero, you need a field the other way. This is the *coercive* field.
- At the ends the loop gets flat. All that can point along the field does. More field brings only the small lean that every solid has.

The area inside the loop is lost as heat in each round.

*Which loop is a good loop?* It depends on the job. A memory needs a large rest at zero field, so that one can tell up from down, and a coercive field that no small disturbance can reach. Such memories exist. They can be written ten billion times and more, and they keep what was written for more than ten years at 85 °C without any battery [@wikipediaferam2026]. But they are read by writing: one pushes the cell up and looks whether a pulse of charge comes. After that the old answer has to be written back. A capacitor needs nearly the opposite, a loop as thin as a line. It should give back what it took, and not heat up.

## Too warm to choose {#sec:fie-too-warm}

::: figure fig:fie-too-warm {fig=m3-07-too-warm-to-choose width=0.95}
Permittivity near the temperature of the change. Model, computed from two valleys that become one at 120 °C. The scale on the left is in units of our own.
:::

Heat a crystal with a written direction above about 120 °C. The two valleys become one, and the ion sits in the middle on average. Let it cool, and it chooses anew. What was written is gone. The temperature at which this happens is called the *Curie temperature*, after Pierre Curie, as with magnets.

Near this temperature something useful happens. The hill between the valleys is almost flat, so the ion lies loosely, and a small field moves it far. The permittivity goes up steeply on both sides of the change. For barium titanate the page gives about 7000, and more than 15 000 close to its changes [@wikipediabariumtitanate2026].

A capacitor maker would like to have this peak at room temperature. That can be done. Put another ion in the place of some of the barium, and the change moves to another temperature. With strontium one gets a solid for work at room temperature [@wikipediadielectricmaterial2026]. In a mixture the grains do not all change at the same one, so the peak becomes lower and wide. This is what you want in a phone that is carried from the snow into a warm room. How much of the height one gives up for the width is the question of @sec:fie-choose.

::: figure fig:fie-check-loop {fig=m3-07-check-read-the-loop width=0.95}
For the check questions. A drawn loop with five marked points.
:::

::: check chk:fie-an-ion-that-can-choose
1. Which of the points A to E in @fig:fie-check-loop can you find with no battery joined?
2. Somebody gives you a piece that sits at point A. What do you do to bring it to point D, and in which order does it pass the others?
3. A chip with such a memory lies on a hot plate at 150 °C. The solid in it is pure barium titanate. What do you read tomorrow?
4. Polyethylene has no loop. What does its line look like in this graph?
:::
