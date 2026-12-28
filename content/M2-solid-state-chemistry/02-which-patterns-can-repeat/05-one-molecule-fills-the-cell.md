---
title: One molecule fills the cell
---

We come back to the first question. The record of sugar lists 45 atoms, and the cell has 90. You now know the sentence that makes the rest. Let us do by hand what the computer does.

## The part that you must be told {#sec:rpt-asymmetric-unit}

::: definition def:rpt-asymmetric-unit (Asymmetric unit) {lean="none: a definition of a word"}
The **asymmetric unit** of a crystal is a smallest part from which the moves of the space group make the whole crystal. No move of the group brings one point inside it to another point inside it. A list of atoms in a record is the content of one [[asymmetric-unit]].
:::

So a record has three parts: the cell, the symbol, and the asymmetric unit. The rest is work for a machine. If somebody sends you the list and forgets the symbol, you cannot build the crystal. The symbol is not a decoration of the record. It is half of the information, or for salt nearly all of it.

::: figure fig:rpt-one-molecule-two-places {fig=m2-02-one-molecule-two-places width=1 interactive=one-molecule-two-places}
The cell of sucrose at 293 K [@cod3500015], without the hydrogen atoms. The dark molecule is in the list. The light one was made from it by the $2_1$ axis through the middle of the cell. This axis does the same as the one through the origin, only the copy lands in another cell.
:::

::: example ex:rpt-sucrose (From 45 atoms to 90, with a check)
*The question.* The cell of sucrose has $a = 778.9$, $b = 874.3$, $c = 1088.3$ pm and $\beta = 102.76°$, in the group $P2_1$ [@cod3500015]. How many atoms are in it, and what is the density?

*The moves.* $P2_1$ has two in each cell: do nothing, and @eq:rpt-two-one. Each of the 45 atoms sits beside the axis, and so each has two copies: 90 atoms. That is two molecules.

*One atom by hand.* The first oxygen of the list sits at $(0.632, 0.349, 0.623)$. The screw brings it to $(-0.632, 0.849, -0.623)$, and with a step of the lattice to $(0.368, 0.849, 0.377)$.

*The volume.* $V = a\,b\,c\,\sin\beta = 722.8\times 10^6$ pm³.

*The mass.* One molecule has 342.30 g/mol, two have 684.6. So
$$ \varrho = \frac{2\times \qty{342.30}{}\ \mathrm{g/mol}}{\qty{722.8e6}{}\times \qty{6.022e-7}{}\ \mathrm{cm^3/mol}} = \qty{1.573}{}\ \mathrm{g/cm^3} . $$

*Look back.* Had we forgotten the second molecule, we would have 0.79 g/cm³, and sugar would float on water. Drop a grain into a glass, and you see that it sinks. So the check is worth its minute.
:::

A record prints a density too. Do not be too proud when yours agrees with it. The authors computed theirs from the same cell and the same list. The two numbers test your counting, and they do not test the crystal. For that you need a density which somebody got with a balance.

## A point on an axis {#sec:rpt-special}

In sugar each line of the list gave as many atoms as there are moves. It is not always so.

Take a turn of order 2 and put a ball beside the axis. The turn makes a second ball. Now move the first ball slowly towards the axis. The second one comes nearer from the other side. When the ball sits *on* the axis, the two have become one (@fig:rpt-special-and-general).

::: figure fig:rpt-special-and-general {fig=m2-02-special-and-general width=1}
A cross with mirrors, seen from above: eight moves. A ball at a general place has eight copies. On a mirror it has four, and on the axis one. Copies times moves that hold it is always eight.
:::

A place that no move holds fast, except "do nothing", is called a *general* place. A place on an axis, on a mirror or at a centre of inversion is a *special* one. A screw and a glide hold no point at all, because of their push. So they never make a special place.

There is a rule to count with. Let the cell have $N$ moves, and let $h$ of them hold the point fast. Then the point has
$$ m = \frac{N}{h} $$ {#eq:rpt-multiplicity}
copies in the cell. For a general place $h = 1$ and $m = N$.

::: derivation der:rpt-multiplicity (Copies times holders)
Take the first place $p$, and one of its copies $q$. Some move $A$ brings $p$ to $q$. Which other moves do it as well? First do a move that holds $p$ fast, and then $A$. That ends at $q$ too. There are $h$ of these.

Are there more? Let $B$ bring $p$ to $q$. Then "first $B$, then $A$ backwards" brings $p$ back to $p$, so it is one of the $h$ holders. Thus $B$ is a holder followed by $A$, and it was counted.

So each copy is reached by $h$ moves. All $N$ moves are shared out in this way among $m$ copies, and $m\,h = N$.
:::

Salt shows how strong this is. $Fm\bar 3m$ has 192 moves in the cell. An atom at $(0,0,0)$ is held by 48 of them, so it has $192/48 = 4$ copies: the corner and the three middles of the faces. The record of salt needs two lines for eight ions [@cod9003308].

A special place takes something away. On an axis the numbers are fixed: an atom at $(0,0,0)$ cannot move a little to the side, because then it would be two atoms. So a special place has no free number or only one or two. In rutile exactly one number is left for the whole crystal.

::: example ex:rpt-rutile (Two lines become six atoms)
*The question.* The record of rutile, $\mathrm{TiO_2}$, at 25 °C has $a = 459.3$ and $c = 295.9$ pm, the group $P4_2/mnm$ with 16 moves, and two lines: Ti at $(0,0,0)$ and O at $(0.3051, 0.3051, 0)$ [@cod9004141]. Build the cell.

*Titanium.* The moves bring $(0,0,0)$ to only one other place, $(\tfrac12,\tfrac12,\tfrac12)$. So there are 2 copies, and 8 moves hold each of them.

*Oxygen.* Write $x$ for 0.3051. The moves give $(x,x,0)$, $(-x,-x,0)$, $(\tfrac12+x,\tfrac12-x,\tfrac12)$ and $(\tfrac12-x,\tfrac12+x,\tfrac12)$. That is 4 copies, with 4 holders each. In numbers: $(0.305, 0.305, 0)$, $(0.695, 0.695, 0)$, $(0.805, 0.195, 0.5)$ and $(0.195, 0.805, 0.5)$.

*Sum.* 2 Ti and 4 O. That is $\mathrm{TiO_2}$ twice, so $Z_\mathrm{f} = 2$. The volume is $a^2c = 62.42\times 10^6$ pm³, and the density is $2\times 79.87/(62.42\times 0.6022) = 4.249$ g/cm³.

*What the one number does.* Two oxygen atoms on the floor lie on the diagonal at $x\sqrt2\,a = 198.2$ pm from the titanium at the corner. Four others are 194.7 pm away. If $x$ were a little smaller, the two would come nearer and the four would go away. The whole crystal has only this one screw to turn.
:::

::: figure fig:rpt-rutile-from-two-lines {fig=m2-02-rutile-from-two-lines width=1}
Rutile at 25 °C [@cod9004141]. Left: the two atoms of the list. Middle: the cell with all copies. Right: the same cell from above, with the six neighbours of the titanium in the centre. Two of the six are hidden below two others.
:::

Look what has happened. The crystal has no end, and six atoms in a cell. Three numbers and one symbol describe it: $a$, $c$, $x$ and $P4_2/mnm$. That is the prize of symmetry, and it is why the record of a simple solid is so short.

::: check chk:one-molecule-fills-the-cell
1. Aspirin has the group $P2_1/c$ with four moves, and its record lists 21 atoms, all at general places. How many atoms and how many molecules has the cell?
2. In quartz the group has 6 moves. The record lists Si, held by 2 moves, and O, held by 1. How many atoms has the cell, and how many formula units $\mathrm{SiO_2}$?
3. A molecule sits in $P2_1/c$, and the record lists only half of its atoms. What must be true for the shape of the molecule?
:::
