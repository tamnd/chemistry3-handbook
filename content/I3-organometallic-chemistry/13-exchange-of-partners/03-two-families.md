---
title: Two Families
---

If a metal carbene is what works, one only has to make one and bring it to an alkene. It sounds easy. Fischer's carbenes were there, and by themselves they did nothing with ordinary alkenes [@nobelchemistry2005background]. Schrock's first carbene, the one with tantalum from @sec:mca-schrock, did nothing either. For some years the best argument against Chauvin's idea was that no known carbene did what he said.

## Poor metals {#sec:mts-poor}

In 1980 the group of Richard Schrock found a tantalum carbene that did it. The difference was in the neighbours: this one had two groups O−R, alkoxides, with much crowd on them [@nobelchemistry2005background]. From there they went to the metals that the industry had used all the time, molybdenum and tungsten. The best of them were ready in 1990.

::: figure fig:mts-molybdenum {fig=i3-13-molybdenum-carbene width=1}
The plan of a molybdenum catalyst. Four neighbours stand at the corners of a tetrahedron. Each has a task. This is an ideal shape and not a crystal.
:::

Look at @fig:mts-molybdenum and give each neighbour its task.

- *The carbene* is the half that is exchanged. It is of Schrock's family: carbon is the negative end.
- *The nitrogen*, $\ce{=N-R}$, is called an imido group. It holds the metal with a double line and gives it its free pair as well. An oxygen atom in its place would do the same, but a bare oxygen atom lets two complexes come together and destroy each other. The nitrogen carries a large group that keeps them apart [@schrocklecture2005].
- *The two alkoxides*, O−R, pull on the electrons of the metal. They are the screw with which one tunes the speed: the more they pull, the faster the exchange, as a rough rule [@schrocklecture2005].

Count with neutral pieces: molybdenum 6, the carbene 2, the two alkoxides 1 each, the nitrogen 2 for its double line and 2 for its free pair. That is $6 + 2 + 2 + 4 = 14$. Schrock says the same number in his lecture. So this complex has room for an alkene from the start. It is ready in the bottle.

And that is its trouble, too. A metal with 14 electrons and four neighbours is ready for everything. Molybdenum in this state holds oxygen tightly. It takes it from air, from water, from alcohols and from many groups of an ordinary molecule. The work is done under a gas that does nothing [@grubbslecture2005].

## Rich metals {#sec:mts-rich}

Now go to the right in the table. Ruthenium stands in group 8. It has more d electrons, and it does not care for oxygen as much. It prefers soft partners, and an alkene is one [@grubbslecture2005].

The hint came from salts. Grubbs' group had seen that plain ruthenium salts open strained rings, even in water. But only a small part of the metal worked, and nobody knew in which form. If Chauvin was right, it had to be a carbene. After some years the student Son Binh Nguyen had one, and it could stand on the bench in air [@grubbslecture2005]. That was in 1992. Then the two phosphines were changed for larger ones that give more, and the catalyst got faster.

::: figure fig:mts-ruthenium {fig=i3-13-ruthenium-carbene width=1 interactive=ruthenium-carbene}
A ruthenium carbene with five neighbours. Two phosphines stand opposite each other, two chlorine atoms as well, and the carbene is at the top. The groups on phosphorus are left out, and the shape is ideal. In the moving picture you can turn it and take one phosphine away.
:::

You have counted this one already: 16. By the count there is an empty place, and in the picture you see where, opposite the carbene. Is that not enough for an alkene?

It is not what happens. The measurements of Grubbs' group said that one of the two phosphines has to leave before the work begins. What then works has 14 electrons and *four* neighbours [@grubbslecture2005]. From Chapter 10 you know what this must do to a flask: more free phosphine means less working metal (@law:hyg-rate-with-phosphine).

::: figure fig:mts-lose-one {fig=i3-13-must-lose-one-first width=1}
The door of the ruthenium catalyst. The complex from the bottle has 16 electrons and must lose a phosphine. What is left with 14 has two ways: the phosphine comes back, or an alkene comes.
:::

So the two families arrive at the same number. The working metal has 14 electrons in both cases. Molybdenum brings them in the bottle, and ruthenium has to throw something away first.

::: figure fig:mts-families {fig=i3-13-two-families-compared width=1}
The two families side by side. "Stands" and "is stopped by" are what the two inventors say in their lectures [@schrocklecture2005; @grubbslecture2005].
:::

## A faster wheel with a slower door {#sec:mts-slower-door}

Around 1999 three groups, among them that of Grubbs, put an [[n-heterocyclic-carbene]] in the place of one of the two phosphines. The new catalyst did things that the old one could not do. Everybody had the reason at hand: such a carbene gives strongly, and so it pushes the phosphine on the opposite side out. The door opens faster, hence more metal works. You can read it so in a paper of the Nobel committee of 2005 [@nobelchemistry2005background].

It was a good reason, and it was wrong. When the opening of the door was measured, it was *slower* with the new neighbour (@sec:tol-both). For one of the new catalysts it was 640 times slower. This number stands in a paper of 2015 that quotes an older measurement [@lummiss2015]. We have not opened the first paper.

::: figure fig:mts-door {fig=i3-13-better-neighbour-faster-wheel width=1}
The height of the door, that is, the free energy that it takes to lose the phosphine, for three catalysts. Two of the three values come with an uncertainty, which is drawn as a thin line. The values stand in a paper of 2018 that quotes older measurements [@jawiczuk2018]. We have not opened the first papers.
:::

How can a slower door make a better catalyst? The door is only the way to the wheel. What counts for the work is how many alkenes a metal changes *before a phosphine finds it again*. In the words of Chapter 10: how long the metal stays on the wheel, and how fast it turns there. Grubbs names two things that help the new catalyst on the wheel: the neighbour gives electrons, and it is large. So the wheel turns faster [@grubbslecture2005]. Few metal atoms are free, and each of them does much.

::: example ex:mts-door-in-seconds (From a height to a time)
*The question.* The three heights in @fig:mts-door are 83.2, 96.2 and 100.4 kJ/mol. How long does it take at 25 °C until half of the complexes have lost their phosphine once?

*The rate constant.* With the equation of Eyring, $k = \dfrac{k_\mathrm{B}T}{h}\,\mathrm{e}^{-\Delta G^\ddagger/RT}$, with $k_\mathrm{B}T/h = 6.21 \times 10^{12}\ \mathrm{s^{-1}}$ and $RT = 2.479$ kJ/mol:

$$k_1 = 6.21 \times 10^{12} \times \mathrm{e}^{-33.56} = 0.0166\ \mathrm{s^{-1}}$$

and in the same way $k_2 = 8.6 \times 10^{-5}$ and $k_3 = 1.6 \times 10^{-5}\ \mathrm{s^{-1}}$.

*The half-lives*, $\ln 2/k$: 42 seconds, 2.2 hours and 12 hours.

*Compare.* Between the first and the third the factor is about 1000. The factor 640 belongs to the same two catalysts, and that is the same within the uncertainty of 1 kcal/mol (4.2 kJ/mol) on the third value, which is a factor of 5 up or down.

*Where it stops.* The paper gives no temperature beside the three numbers, and we have put in 25 °C. A half-life of 12 hours at 25 °C is one reason why such reactions are often warmed.
:::

There is one more lesson of Chapter 10 in it. When a ruthenium catalyst works on alkenes with a $\ce{=CH2}$ end, the metal often holds a $\ce{CH2}$. This is the smallest half and the one with the least protection. The form with $\ce{=CH2}$ *and* a phosphine is what piles up in the flask. It rests beside the wheel, it is the [[off-cycle-species]] here, and it is also the place where the catalyst dies [@lummiss2015].

::: figure fig:mts-check-family {fig=i3-13-check-molybdenum-or-ruthenium width=1}
For @chk:mts-molybdenum-or-ruthenium. Four observations, and two empty columns.
:::

::: check chk:mts-molybdenum-or-ruthenium
For each observation in @fig:mts-check-family say which family it belongs to, and why.

1. The flask was open to air for a short time, and the exchange went on.
2. Free phosphine in the flask makes the exchange slower.
3. Two groups O−R on the metal, with more pull, make the exchange faster.
4. The complex from the bottle has four neighbours and 14 electrons.
:::
