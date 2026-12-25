---
title: A push and a voltage
---

Back to the click. We leave the single molecule and take a crystal. The question is the same as before: may an arrow be there?

## What a push does {#sec:fbd-push}

Put a crystal between two metal plates and press. If the push parts plus from minus, one plate becomes positive and the other negative. There is a voltage between them. This is **piezoelectricity**, from the Greek word for pressing. The brothers Curie found it in 1880 [@wikipediaquartzclock2026].

So a push would have to make an arrow in the crystal. At rest there may be none. We need the moves of the crystal and the moves of the push together. Now look at the push. It is *two* forces, equal and opposite, one from each side. Turn it by the inversion: the force from above comes from below, and the force from below comes from above. It is the same push.

::: proposition prop:fbd-voltage (No voltage with a centre) {lean="none: follows in two sentences from prop:fbd-neumann and the picture of two forces"}
A push on a crystal whose list holds the inversion makes no voltage.
:::

The reason takes two sentences. The inversion leaves the crystal unchanged and the push unchanged, so it must leave the arrow unchanged. But it turns each arrow around, so the arrow is zero.

How strong was the push in this argument? We never asked. This is why the hammer does not help.

## Two flat crystals {#sec:fbd-lattices}

You can see the reason in a flat model. We make two sheets of charges, and we press each of them from above and from below.

The first sheet is a chess board. Plus and minus lie on a net of squares. Each plus has four minus neighbours: up, down, left and right. When we press, the neighbours above and below come nearer, and both by the same amount. Whatever the upper one does to the arrow, the lower one takes back. There is a centre on each charge, and it is still there under the push.

::: figure fig:fbd-squares {fig=f7-03-squares-of-charge-pushed width=1 interactive=squares-of-charge-pushed}
A sheet of squares at rest and under a push. The four small arrows from a plus to its neighbours add up to zero in both pictures.
:::

The second sheet is a honeycomb. Each plus has only three minus neighbours, at 120° from each other. At rest the three small arrows add up to zero. Now press from above. The honeycomb becomes flat and wide. One of the three arrows still points straight up. The other two lie flatter than before, and they no longer balance it.

::: figure fig:fbd-triangles {fig=f7-03-triangles-of-charge-pushed width=1 interactive=triangles-of-charge-pushed}
A honeycomb of plus and minus at rest and under a push. At rest the three arrows from a plus add up to zero. Under the push a sum is left, and it is the same at each plus.
:::

Let us count. Take the length of one small arrow as 1. The lower two make an angle of 60° with the line straight down. The sum along the line of the push is
$$ p = 1 - 2\cos 60° = 0. $$
Under the push let this angle grow by 10°. The bonds keep their length, and
$$ p = 1 - 2\cos 70° = 1 - \qty{0.684}{} = \qty{0.316}{}. $$
So almost a third of an arrow is left at each plus. Each plus in the sheet gives the same, and all of them add up. In a real crystal the angle changes by much less than 10°, but there are many layers of charges.

Turn the honeycomb by 180° in the plane. Plus and minus change their places. A half turn is to a flat sheet what the inversion is to a crystal. The honeycomb does not have it, and the chess board does.

## Quartz and salt {#sec:fbd-quartz}

Rock salt has a centre at each ion. Each sodium ion has six chloride ions around it, and they lie in three opposite pairs. So does each chloride ion. The list of salt has 48 moves, the inversion is one of them, and @prop:fbd-voltage says no.

::: figure fig:fbd-salt {fig=f7-03-salt-with-a-centre width=1 interactive=salt-with-a-centre}
A piece of rock salt, and the same piece after the inversion at the ion in the middle. Three pairs of neighbours are marked. Each ion lands on an ion of the same kind.
:::

Quartz is $\ce{SiO2}$. Each silicon atom sits between four oxygen atoms, and each oxygen atom joins two silicon atoms. Going along the main axis, the tetrahedra climb in a spiral. After a third of a turn comes the next step of the stair.

A spiral has a hand, so quartz has no mirror and no centre. Its class is $\mathrm{D_3}$: one threefold axis and three half turns across, six moves in all. Here a small difference to molecules appears. A turn by 120° of the spiral brings the crystal onto itself only together with a shift along the axis, by one step of the stair. For the sum of charges in a large piece such a shift, smaller than a nanometre, makes no difference. So for all questions of this section we forget the shifts. The list of moves that is left is called the *crystal class*.

::: figure fig:fbd-quartz {fig=f7-03-quartz-without-a-centre width=1 interactive=quartz-without-a-centre}
Quartz, seen along its main axis and from the side. The numbers count the height of the silicon atoms in steps of the stair. After three steps the pattern begins again. The right picture shows what the inversion makes of the left one: the spiral climbs the other way round.
:::

Quartz itself comes in two forms, with a left and with a right spiral. In nature both are found.

::: example ex:fbd-quartz-numbers (How many numbers does quartz need?)
*Given.* The class $\mathrm{D_3}$. Its main axis stands upright, and one of its half turns has the axis $x$.

*Find.* Which arrow may a push along the main axis make, and which one a push along $x$?

*Along the main axis.* The threefold turn leaves this push unchanged, so the arrow must lie on the main axis. A half turn across turns the arrow upside down. It leaves the push unchanged, because it only exchanges the two forces. So the arrow is zero.

*Along $x$.* The half turn about $x$ leaves the push unchanged. The arrow must lie on the axis $x$. The other moves of the class change the push, and they say nothing about this case. So an arrow along $x$ is allowed, and its size is one number that somebody must measure.

*Result.* You must cut the crystal the right way. A plate that is pressed along the main axis gives nothing. A plate that is pressed along $x$ gives a voltage.

*Check.* The measured number for the push along $x$ is 2.31 pC/N [@aktas2021]. A push of $\qty{1}{N}$ brings $\qty{2.31}{pC}$ to the plates. A program with all six moves and all kinds of pushes finds that two numbers are enough for quartz. The second one belongs to a push that slides one layer over the next, and its size is 0.727 pC/N.
:::

## Thirty-two boxes {#sec:fbd-classes}

A crystal repeats itself in space, and this leaves only axes of the orders 1, 2, 3, 4 and 6. @sec:wlp-turned-step shows why. With this condition there are not endlessly many boxes, but 32. We count them with a program (`data/F7/crystal-classes`).

::: figure fig:fbd-thirty-two {fig=f7-03-thirty-two-boxes width=1}
The 32 crystal classes with the names of Chapter 2. Four marks: a centre, only turns, a direction at rest, a voltage from a push.
:::

::: example ex:fbd-count-of-classes (Four numbers to count)
*Given.* The table of @fig:fbd-thirty-two.

*Find.* In how many classes may a push make a voltage?

*Centre.* 11 classes hold the inversion. They are out. $32 - 11 = 21$ are left.

*One more is out.* This is the class $\mathrm{O}$, with all 24 turns of the cube and nothing else. It has no centre. Still its many axes forbid each arrow. Press along an edge of the cube: the quarter turns about this edge want the arrow on it, and a half turn across turns it around. Pushes that slide layers fare no better, as the program shows.

*Result.* $21 - 1 = 20$ classes allow a voltage.

*Check.* Count in a second way. 11 of the 32 classes have only turns, 11 have a centre, and 10 have mirrors or $S_4$ but no centre. $11 + 11 + 10 = 32$. The 20 are the last ten and the first eleven without $\mathrm{O}$: $10 + 10 = 20$.
:::

::: figure fig:fbd-bars {fig=f7-03-voltage-needs-no-centre width=0.95}
How many of the 32 classes have which property. The three smaller bars are parts of the bar "no centre".
:::

Ten of the 20 can do more. Their boxes are those of @der:fbd-dipole-groups, so such a crystal may have an arrow at rest, without a push. Tourmaline is one of them, with the class $\mathrm{C_{3v}}$ [@handbookelbaite]. You do not notice the arrow, because dust and charges from the air cover it. But warm the crystal, and the arrow changes a little. For a moment charge shows at its two ends. This is called *pyroelectricity*. The Greek word means fire.

::: figure fig:fbd-will-it-click {fig=f7-03-check-will-it-click width=1}
For the check: four crystals and their classes. Each body is drawn so that it has the moves of its class [@handbookfluorite; @handbooksphalerite; @handbookzincite; @handbookepsomite].
:::

## A lighter and a watch {#sec:fbd-watch}

What sits in the lighter of a stove? In the igniter of a grill that was studied for a paper it was no quartz, but a small piece of a ceramic of lead, zirconium, titanium and oxygen, called PZT [@jaenicke2020]. In such a material the arrows can be set in one direction when it is made. Then it answers to a push much more strongly. One sort of PZT gives 466 pC/N, about 200 times as much as quartz [@aktas2021]. A spring is loaded by your thumb, and at the click a small hammer hits the rod. The voltage rises to about 5000 volts, and a spark jumps through the air.

**Do not open a lighter.** It holds gas under pressure or a spring under load, and the ceramic contains lead. The photograph shows all that you need.

The effect works in the other direction too. Put a voltage on the plates, and the crystal becomes a little longer or shorter. It is the same number: 2.31 pC/N is also 2.31 pm/V. One volt changes the thickness of a quartz plate by 2.31 pm. This is between one and two hundredths of the length of a bond.

That is enough for a watch. In a quartz watch sits a fork of quartz with two arms, a few millimetres long. A voltage bends the arms, and they swing back, like a tuning fork. Each swing makes a voltage again, which tells the watch that one swing is over. The fork is cut so that it swings 32 768 times in a second. This is $2^{15}$. A small circuit halves the number fifteen times, and what is left is one beat per second [@wikipediaquartzclock2026].

::: figure fig:fbd-watch {fig=f7-03-watch-with-a-fork width=1}
The way from the fork to the hand of the watch. Only drawn: a watch holds a button battery, which is dangerous when a child swallows it, so leave it closed.
:::

::: check chk:will-it-click
1. In @fig:fbd-will-it-click, which crystals can give a voltage from a push?
2. Which of them may have an arrow at rest?
3. A salesman offers a lighter with a crystal of salt "and an extra strong spring". What do you say?
4. Why may you forget the shifts of the spiral in quartz, but not in a single short molecule with the form of a spiral?
:::
