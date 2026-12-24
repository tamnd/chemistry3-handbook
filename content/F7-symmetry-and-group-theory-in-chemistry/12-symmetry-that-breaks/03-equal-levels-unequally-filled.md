---
title: Equal levels, unequally filled
---

Up to now a hand from outside took the moves away. Now the molecule drops them by itself. You need two things that you know, a pair of equal levels and a slope.

## One electron, two places {#sec:brk-one-electron}

A pair of equal levels holds four electrons. Put one in. It can sit in the first level or in the second one, or in a mixture. All these choices have the same energy, because the moves of the shape carry one into another.

::: figure fig:brk-two-places {fig=f7-12-one-electron-two-places width=1}
Two equal levels with one electron, with two single electrons, with three and with four. In the first and the third case there is a choice. In the second and the fourth case both levels are filled alike.
:::

Now look at the cloud and not at the level. An electron in $z^2$ has two long lobes on the $z$ axis. This cloud does not look the same from $x$. So there is an octahedron of atoms, and in it a cloud that has fewer moves than the atoms have. Will the two ligands on $z$ sit as comfortably as the four others? Nothing says that they must.

::: misconception mis:brk-symmetry-holds (Symmetry holds a molecule in its shape)
**The idea:** the octahedron is so regular that it is stable. Symmetry keeps the atoms in their places.

**What is true:** symmetry is a description. The forces come from nuclei and electrons, and symmetry only says that they are equal in all equal directions. A shape with many moves can lie in a valley or on a top (@fig:brk-error-holds, @sec:brk-top). We know of no study on this idea, so take it as an easy slip.
:::

::: figure fig:brk-error-holds {fig=f7-12-error-symmetry-holds width=1}
The wrong idea, and what symmetry says. It gives the curve the same form on both sides, and it says nothing on whether the middle is high or low.
:::

## Where a slope can be, and where not {#sec:brk-slope}

Pull the octahedron long, and measure the change with one number $q$. At $q = 0$ it is regular. For positive $q$ the two ligands on $z$ go out by two small steps, and the four others come in by one step each. So the size stays about the same and only the form changes. For negative $q$ everything is reversed, and the octahedron is flat.

The energy of an electron in one of the levels depends on $q$. Does its curve have a slope at $q = 0$? For a single level the answer comes from symmetry.

::: proposition prop:brk-flat-point (A single level starts flat) {lean="none: a sum over all moves, done in the derivation that follows"}
Let a shape have moves, and take a pattern of small shifts that is not in the first row. Then the energy of a single level has no slope along this pattern at the symmetrical shape. The same holds for the mean of a pair or of a set of three.
:::

::: derivation der:brk-no-slope (Why a single level starts flat) {lean="none: three slopes that are equal and add up to zero"}
**Three equal ways.** The octahedron can get long along $z$, along $x$ or along $y$. Call these patterns $Q_z$, $Q_x$ and $Q_y$. As numbers at the six places they are 2 for the two on the long axis and −1 for the four others.

**They add up to nothing.** At each place you add 2, −1 and −1. So doing all three patterns together is doing nothing.

**The slopes of a single level are equal.** A move carries $Q_z$ into $Q_x$. It carries a single level into itself, so it cannot change its energy. The level has the same slope along $Q_z$, $Q_x$ and $Q_y$. Call it $s$.

**Small steps add.** For small shifts the changes of the energy add up. Doing all three gives $3s$. But doing all three is doing nothing, and gives 0. So $s = 0$.

**For any pattern.** Do all $h$ moves with the pattern and add the results. If the pattern is not in the first row and has no part in it, the sum is zero (@prop:chr-mean-is-zero). The slopes are equal again, so $h\,s = 0$.

**For the mean of a pair.** A move may exchange the members, but it cannot change their mean. So the mean has the same slope along all three patterns too, and this slope is 0.
:::

*What about the first row?* The pattern in which all six ligands go out together is in the first row, and a slope is allowed there. This is no surprise. The slope pushes the six in or out until the size is right. The shape keeps all its moves.

*Now the pair.* For one member of the pair the argument stops at the third step. A move carries $z^2$ into something else, and nobody can say that the slopes are equal. Only the mean is flat. So if one member has a slope, the other one has the opposite slope. The two curves cross at the regular shape.

::: figure fig:brk-slope {fig=f7-12-slope-at-the-start width=1}
Left: a single level is flat where the shape is regular. Right: the two members of a pair have opposite slopes there, and their mean is flat. Drawn for a push that gets weaker by the same factor with each step, with $a = 0.2$. For small steps this gives @eq:brk-two-slopes.
:::

*Do they have one?* Put numbers to it. A ligand that goes out by a small step counts $a$ less, and one that comes in by a step counts $a$ more. The two on $z$ go two steps out, so they count $1 - 2aq$ each. The four others count $1 + aq$. The strengths are
$$ z^2:\ 2(1 - 2aq) + 4\cdot\tfrac14(1 + aq) = 3 - 3aq, \qquad x^2-y^2:\ 4\cdot\tfrac34(1 + aq) = 3 + 3aq . $$ {#eq:brk-two-slopes}
The slopes are opposite, as they must be, and they are not zero, because a ligand that is farther away pushes less. The symmetry allowed the slope, and the push made it.

::: example ex:brk-square-of-e (The same from row times row)
*When does symmetry allow a slope?* The energy of an electron in the orbital $f$ changes by a sum over the whole space of $f \cdot (\text{push of the pattern}) \cdot f$. Such a sum is zero unless the product has the first row in it. So the pattern must have a row that is contained in $f$ times $f$ (@prop:apt-only-with-itself).

*Products of two members of the pair.* From $f_1 = z^2$ and $f_2 = x^2-y^2$ you can make three products: $f_1f_1$, $f_2f_2$ and $f_1f_2$. Take one move from each kind of turn.

- $E$ keeps all three: 3.
- $C_4$, $C_2'$: $f_1$ stays and $f_2$ is reversed. So $f_1f_1$ and $f_2f_2$ stay, and $f_1f_2$ is reversed: 1.
- $C_2$ about $z$ keeps both, and all three products: 3.
- $C_3$ turns the pair by 120°. The sum $f_1f_1 + f_2f_2$ stays and gives 1. The two others, $f_1f_1 - f_2f_2$ and $2f_1f_2$, turn by twice the angle and give $2\cos 240° = -1$. Together: 0.

*Take apart.* The list is 3, 0, 1, 1, 3 for $E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$. For $\mathrm{A_1}$: $(3 + 0 + 6 + 6 + 9)/24 = 1$. For $\mathrm{E}$: $(6 + 0 + 0 + 0 + 18)/24 = 1$. So the products are
$$ \mathrm{A_{1g}} + \mathrm{E_g} . $$

*Read it.* A pattern of the row $\mathrm{E_g}$ can give a slope. Has the octahedron one? Yes: $\mathrm{E_g}$ is one of its six places of vibration (@ex:wig-sf6), and the pattern long along $z$ belongs to it.
:::

The product $\mathrm{E}\times\mathrm{E}$ has a third part, $\mathrm{A_2}$ (@ex:apt-e-times-e has the same for ammonia). It is not in the list, because it needs two *different* functions in the two factors. One electron brings the same function twice.

## The theorem {#sec:brk-theorem}

Now put both together. One electron in the pair can take the level that goes down. It does not matter which of the two this is, because the shape can get long or flat. For one electron there is a slope at the regular shape, down on both sides. A shape on a slope does not stay.

::: law law:brk-jahn-teller (The theorem of Jahn and Teller) {lean="none: the text proves it for the pair in an octahedron and reports the rest"}
Take a molecule in a shape in which its electrons have two or more states of the same energy, and let the states be equal because moves of the shape carry them into each other. If the atoms do not all lie on one straight line, this shape is not the one with the lowest energy. The atoms leave it for a shape with fewer moves.
:::

For one shelf of equal levels you have such states when the shelf is *unequally filled*: with one or three electrons in a pair, and with one, two, four or five in a set of three.

This is the **Jahn-Teller theorem**. Its first paper is from 1937 [@jahnteller1937], and a lecture of today gives the old wording: all configurations that are not straight are unstable for a state with equal levels from the orbitals [@ceulemans2023].

*What is shown on this page, and what is not?* For the pair $\mathrm{e_g}$ in an octahedron the argument is complete. You have the pattern, the two opposite slopes, and the reason why they are not zero. For all other shapes you would need two things. In each box, each row with two or three members needs a pattern of shifts that is contained in its products, and the slope must not vanish by chance. Jahn and Teller went through the boxes one after the other. A general proof came later [@tscheuschner1997]. This text does not repeat either of them.

*Three limits belong to the law.*

- *Equal by shape, not by spin.* A single electron can point its spin up or down, and both have the same energy in each shape. No shift of the atoms can part them. This kind of "equal" does not count.
- *Straight molecules are an exception.* The reason follows.
- *It says that the shape leaves.* It does not say how far, and it does not say which way.

::: figure fig:brk-straight {fig=f7-12-why-not-straight-ones width=1}
A straight molecule that bends to the left and to the right. A half turn about its axis carries one into the other, and it carries each member of the pair into itself, up to a sign.
:::

Why are the straight ones different? Take a straight molecule with a pair of equal levels, for instance the two side clouds $\mathrm p_x$ and $\mathrm p_y$. Bend it to the right by $q$. Now make a half turn about the old axis. It is bent to the left by the same $q$. The half turn reversed both side clouds, and an orbital with the reversed sign is the same orbital with the same energy. So each level has the same energy at $q$ and at $-q$. Its curve is the same on both sides, and it has no slope at the middle. In an octahedron no move does this. None makes a flat octahedron from a long one.

A straight molecule may still bend, for another reason. It only has no slope at the start.

## How far, and what is won {#sec:brk-spring}

The slope pushes the atoms, and the bonds push back like springs. For small shifts a spring costs $\tfrac12kq^2$.

::: derivation der:brk-slope-and-spring (Slope and spring) {lean="none: one square is completed; F1 has the rule"}
**Set it up.** One electron in the lower of two crossing levels, with a slope of size $A$, and a spring with the constant $k$:
$$ E(q) = -Aq + \tfrac12kq^2 \qquad (q \ge 0) . $$ {#eq:brk-slope-spring}

**Find the flat place.** The slope is $-A + kq$. It is zero at
$$ q_0 = \frac{A}{k} . $$

**Put it in.** $E(q_0) = -\dfrac{A^2}{k} + \dfrac{A^2}{2k} = -\dfrac{A^2}{2k}$.

**Is it a valley?** The curve bends up everywhere, because $k$ is positive. So this is the lowest place (@sec:slo-bend).

**Read it.** The gain is never zero as long as there is a slope, however small $A$ is and however stiff the spring. This is what the theorem says. But a small slope gives a small shift and a gain that is smaller still, because $A$ comes in a square.
:::

::: figure fig:brk-spring {fig=f7-12-slope-and-spring width=1 interactive=slope-and-spring}
The energy $-A|q| + \tfrac12kq^2$ over the shape. At the regular shape the curve has a corner that points up. The lowest places lie at $q = A/k$ on both sides.
:::

::: example ex:brk-slope-and-spring (Numbers for a slope and a spring)
Let $A = 2$ and $k = 4$, in some unit of energy and with $q$ as a pure number. Then $q_0 = 2/4 = 0.5$, and the gain is $2^2/(2\cdot4) = 0.5$.

*Check it by hand.* $E(0.5) = -2\cdot0.5 + \tfrac12\cdot4\cdot0.25 = -1 + 0.5 = -0.5$. And beside it: $E(0.4) = -0.8 + 0.32 = -0.48$ and $E(0.6) = -1.2 + 0.72 = -0.48$. Both are higher.

*Half of the slope is eaten by the spring.* The electron won 1, the spring took 0.5. This half and half holds for each $A$ and each $k$.
:::

## Three ways, or a ring of ways {#sec:brk-three-ways}

The box went from 48 moves to 16, so there are three ways (@prop:brk-number-of-ways): long along $z$, along $x$ and along $y$. Nothing prefers one of them.

::: figure fig:brk-three-ways {fig=f7-12-three-ways-to-get-long width=1 interactive=three-ways-to-get-long}
One octahedron, three ways to get long. The two far ligands lie on $x$, on $y$ or on $z$. The turn by 120° carries each picture into the next one.
:::

But the row $\mathrm{E_g}$ is a pair, so there is a whole plane of shapes. To the right you draw how long the octahedron is along $z$. Upward you draw the second pattern of the pair, in which $x$ gets longer and $y$ shorter while $z$ stays. In this plane "long along $x$" and "long along $y$" lie at 120° and at 240°, for the same reason as in @eq:oct-third-leaf.

Now walk round the middle at a fixed distance. In each direction one mixture of $z^2$ and $x^2-y^2$ goes down with the same slope. So the energy depends only on the distance from the middle. It looks like a hat: a peak in the middle and a ring round it. *If this were all, the octahedron could walk round the ring at no cost.*

It is not all. Small terms that we left out lift the ring at some places and lower it at others. The three long octahedra are carried into each other, so they stay equal. In between lie the three flat ones, at 60°, 180° and 300°. They are equal among themselves too.

::: figure fig:brk-hat {fig=f7-12-hat-with-three-dips width=1 interactive=hat-with-three-dips}
The energy over the two ways to change the form. The regular octahedron is the peak in the middle. In the ring there are three dips, one for each long octahedron, and three passes, one for each flat one. The heights are a model with chosen numbers.
:::

*Dips for the long ones or for the flat ones?* The slope at the start is the same for both, and symmetry does not decide. Most crystals that were measured have the long form, and only a few the flat one [@wikipediajahnteller2026]. For the decision you need the small terms, and for these you need a computation or an experiment.

::: figure fig:brk-check-filling {fig=f7-12-check-which-filling width=0.9}
For the check: six ways to fill the two levels of an octahedron. The three lower levels are drawn as one shelf with three places, and the two upper ones as one shelf with two.
:::

::: check chk:brk-theorem
1. Look at the upper shelf only. Which of the six fillings in @fig:brk-check-filling have a slope from the pair?
2. The gain is $A^2/2k$. A second metal has half the slope and the same spring. How large is its gain, compared with the first?
3. An atom with one electron in an s orbital has two states of the same energy, spin up and spin down. Does the theorem speak about it?
4. A friend says: "By @prop:brk-flat-point an octahedron with a single level has no slope, so it is stable." What is missing?
:::
