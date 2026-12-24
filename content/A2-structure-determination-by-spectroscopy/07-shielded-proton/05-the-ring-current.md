---
title: The Ring Current
---

## Seven, and no oxygen in sight {#sec:shi-round-the-ring}

Something in the map does not fit. The hydrogens of benzene stand at 7.36 ppm [@fulmer2010]. That is far to the left of every $\ce{CH2}$ beside an oxygen atom. Yet benzene has nothing in it but carbon and hydrogen. Who pulls the electrons away?

You could answer: "The carbon atoms of a C=C pull harder than those of a chain." This is true, and it is a part of the answer. So take a molecule with the same kind of carbon and no closed ring of electrons. The hydrogens on the C=C of cyclohexene stand at 5.6 ppm [@wikipediaaromaticringcurrent2026]. From 5.6 to 7.36 a piece of 1.8 ppm is still missing.

P1 drew benzene with two pictures and said that neither of them is right (@sec:lew-two-drawings). Six electrons belong to no pair of atoms. They belong to the whole ring, and they can move all the way round. What does a magnet do with electrons that can run in a circle?

## A large circle {#sec:shi-large-circle}

It is the same story as in @sec:shi-cloud, only the circle is larger. The electrons get a motion round the direction of the field. They make a current that runs round the whole ring, and this current makes a field.

::: definition def:shi-ring-current (Ring current) {lean="none: a name for a motion"}
The electrons that belong to a whole ring move round it when a magnetic field goes through the ring. This motion is the **ring current**. Its own field points against the big field in the middle of the ring, above the ring and below it. Outside, in the plane of the ring, it points the same way as the big field.
:::

The last sentence is the important one. The lines of a magnetic field are closed. What goes down through the middle has to come up again on the outside.

::: figure fig:shi-ring-field {fig=a2-07-ring-with-field-lines width=1}
Benzene seen from the edge. The field of the magnet goes up. The field of the ring current goes down through the middle and comes back up on the outside, and that is where the hydrogens sit. There the two fields add up.
:::

So a hydrogen on the outside of the ring feels *more* than the big field gives. It answers at a higher frequency, and it stands further to the left. Nobody has pulled electrons away from it. It only sits at a place where another current helps the magnet.

Is the effect large enough? You can estimate it. Take the six electrons as a current in a circle as wide as the ring, and let the ring point in all directions, one after the other, as it does in a liquid. Then a hydrogen on the outside should move by about 1.8 ppm if you count the ring as a tiny magnet in the centre, and by 1.5 ppm if you put the current into two circles just above and below the atoms. The missing piece was 1.8 ppm. The model is rough, and the size is right.

::: figure fig:shi-ring-in-space {fig=a2-07-ring-in-space width=1 interactive=ring-current-turn}
Benzene in space, with some field lines of the ring current. The six hydrogens sit where the lines come back up. Two marks sit above and below the middle, where a proton would be shielded. On the screen you can turn the ring.
:::

## A ring with an inside {#sec:shi-inside}

If this is right, a proton *inside* a ring must go the other way. It has to stand far to the right. In benzene there is no room inside. A test needs a larger ring.

There is one. [18]Annulene is a flat ring of eighteen carbon atoms with eighteen electrons that belong to the whole ring. Twelve hydrogens stand outside. Six stand inside, and all eighteen are bound to the same kind of carbon atom. What do you expect? Write down two numbers before you look.

::: figure fig:shi-inside-and-outside {fig=a2-07-inside-and-outside width=1}
[18]Annulene at −60 °C, in deuterated oxolane (THF). The twelve hydrogens on the outside stand at 9.25 ppm. The six on the inside stand at −2.9 ppm, to the right of zero [@wikipediacyclooctadecanonaene2026].
:::

The inner ones stand at −2.9 ppm. That is on the "wrong" side of the reference, a place where no table has a land for a C-H. No story about pulling neighbours can explain 12 ppm between two hydrogens on the same kind of carbon. The ring current explains both, with one idea.

::: example ex:shi-annulene (Where does the hot ring answer?)
At 120 °C the same sample shows *one* signal, at 5.45 ppm. What happened to the two?

In the hot sample the ring twists quickly, and each hydrogen is now inside, now outside. The instrument is slow against this, so it sees the mean. All eighteen take part:
$$ \delta = \frac{12 \times \qty{9.25}{} + 6 \times (\qty{-2.9}{})}{18} = \frac{\qty{111.0}{} - \qty{17.4}{}}{18} = \qty{5.20}{}\ \text{ppm} . $$

The measured line is at 5.45, a quarter of a ppm away. The two places themselves move a little with the temperature, and we have used the numbers of the cold sample. The size is right, and one more thing is worth a look: the simple mean of the two numbers, 3.2, does not fit at all. Twelve hydrogens weigh more than six.
:::

## A ring with groups on it {#sec:shi-pushes}

Now you have the ring at 7.36. What does a group on the ring do? Some groups pull electrons out of it, and others push electrons into it. O1 has the reason (@sec:whe-share-and-pull). On the map this is what you see:

::: figure fig:shi-pushes {fig=a2-07-ring-pushes-and-pulls width=1}
4-Hydroxybenzaldehyde. The two hydrogens beside the CHO stand to the left of benzene, and the two beside the OH stand to the right of it. Shifts of record 582 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 500 MHz, in DMSO [@bmrb2026]; benzene in DMSO from the tables of Fulmer and others [@fulmer2010].
:::

- A C=O on the ring *pulls*. The hydrogens beside it move to the left. In this molecule they stand at 7.76 ppm.
- An OH or an $\ce{OCH3}$ *pushes*, although oxygen is so electronegative. It has a lone pair, and it shares this pair with the ring. The hydrogens beside it move to the right, here to 6.93 ppm.
- The hydrogens one place further away hardly notice either of them.

So the electronegativity is not the last word. In a chain oxygen can only pull, along the single bonds. On a ring it can also give. For the protons of the ring the giving wins.

::: check chk:shi-ring
@fig:shi-check-ring has vanillin with letters at its hydrogens.

1. Which hydrogen *on the ring* do you expect furthest to the right, and why?
2. Two hydrogens of the ring stand beside the carbon atom with the CHO. Which side of 7.36 do you expect for them?
3. Where do you expect the CHO and the $\ce{OCH3}$?

Write your numbers down. @sec:shi-other-room has the measured ones.
:::

::: figure fig:shi-check-ring {fig=a2-07-check-ring width=1}
Vanillin with letters at its hydrogens.
:::
