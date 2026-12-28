---
title: Problems
---

Take 1 pm³ for each cell as $6.022\times 10^{-7}$ cm³ for a mole of cells. All places are parts of the edges. Where a crystal is invented, the problem says so.

## A line or two

::: exercise exr:rpt-five-crystals {level=1 kind=data views=true}
Five invented crystals, with all that is known of their symmetry and their cell:

| Crystal | Axes and planes | Cell |
| ---------- | ------------------------------------ | ------------------------------ |
| A | only an inversion | $a=b=c$, three angles of 90° |
| B | one $6_3$ | $a=b$, $\gamma=120°$ |
| C | $2_1$ along each of three edges | $a=b$, three angles of 90° |
| D | four axes of order 3, no axis of order 4 | $a=b=c$, three angles of 90° |
| E | one $2_1$ with a glide across it | $\beta = 90.0°$ |

- *(a)* Name the system of each crystal.
- *(b)* For which of them would the look of the cell have led you wrong?
- *(c)* Draw the net of the floor of B, and mark an axis of order 6 on it.
:::

::: exercise exr:rpt-four-copies {level=1 kind=computation}
The group $P2_12_12_1$ is common for molecules with one hand. Its four moves are
$$ (x,y,z), \quad (\tfrac12-x,\,-y,\,z+\tfrac12), \quad (-x,\,y+\tfrac12,\,\tfrac12-z), \quad (x+\tfrac12,\,\tfrac12-y,\,-z) . $$

- *(a)* An atom sits at $(0.10, 0.20, 0.30)$. Compute the other three places, all between 0 and 1.
- *(b)* Do the second move and then the third. Which one do you get, up to a step of the lattice?
- *(c)* A molecule of 13 atoms sits at a general place. How many atoms has the cell?
:::

::: exercise exr:rpt-four-one {level=1 kind=derivation}
An axis $4_1$ runs along $c$ through the origin. Its move is $(x,y,z)\to(-y,\,x,\,z+\tfrac14)$.

- *(a)* Follow the atom at $(0.3, 0.1, 0)$ for four moves.
- *(b)* After two moves the crystal has done a move of its own. Which axis is that?
- *(c)* Write down the move of $4_3$ and show that it is the mirror image: change the sign of $x$ before and after a move of $4_1$.
:::

::: exercise exr:rpt-warm-rutile {level=1 kind=computation}
At 300 °C the edges of rutile are $a = 460.3$ and $c = 296.6$ pm, and the oxygen has $x = 0.3045$ [@cod9004142]. At 25 °C the density was 4.249 g/cm³.

- *(a)* Compute the volume of the cell and the density at 300 °C. The molar mass is 79.87 g/mol.
- *(b)* By how many percent has the volume grown?
- *(c)* Compute the distance $x\sqrt2\,a$ from titanium to its two far oxygen atoms. How much has it changed? What does this tell you about where the crystal has grown?
:::

## With more thought

::: exercise exr:rpt-smaller-box {level=2 kind=derivation}
A tetragonal cell has $a = 600$ and $c = 500$ pm and the letter F: points at the corners and in the middle of all six faces.

- *(a)* How many lattice points has it?
- *(b)* Find a smaller tetragonal cell with the letter I. Give its edges, and check the volume for each point.
- *(c)* An orthorhombic cell with the letter F has $a = 600$, $b = 700$ and $c = 500$ pm. Why does the same trick not give a smaller orthorhombic cell?
- *(d)* What happens in (b) if $c$ is $600/\sqrt 2 = 424$ pm? Is the crystal then cubic?
:::

::: exercise exr:rpt-hidden-glide {level=2 kind=derivation views=true}
Look at the pattern in @fig:rpt-problem-hidden-glide.

- *(a)* Draw the smallest rectangle that repeats.
- *(b)* Find all upright mirror lines, if there are any.
- *(c)* Find a glide line. How long is its push, in parts of the repeat?
- *(d)* Your neighbour says that the pattern has a mirror, "you only have to shift it a little". Answer him.
:::

::: figure fig:rpt-problem-hidden-glide {fig=m2-02-problem-hidden-glide width=1}
A pattern for the problem. The small sign is not symmetric itself.
:::

::: exercise exr:rpt-one-hand-only {level=2 kind=derivation}
A sample holds only one of the two hands of a molecule.

- *(a)* The moves of $P2_1/c$ are $(x,y,z)$, $(-x,\,y+\tfrac12,\,\tfrac12-z)$, $(-x,-y,-z)$ and $(x,\,\tfrac12-y,\,z+\tfrac12)$. Which of them would make the other hand?
- *(b)* How can one see this from the signs in a move, without a drawing? Count the minus signs.
- *(c)* Which part of the entries in the database is therefore closed to this sample, at least? Use $P2_1/c$ with 30 percent, $P\bar 1$ with 23 percent and $C2/c$ with 8 percent.
- *(d)* A colleague finds $P2_1/c$ for a crystal from this sample. Name two explanations.
:::

::: exercise exr:rpt-two-rows {level=2 kind=data}
The table has the number of space groups in each system, and how many of them have only steps, turns and screws. The second row was counted by us from the list of the groups.

| | tricl. | monocl. | orthorh. | tetrag. | trig. | hexag. | cubic |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| all | 2 | 13 | 59 | 68 | 25 | 27 | 36 |
| only turns and screws | 1 | 3 | 9 | 16 | 11 | 12 | 13 |

- *(a)* Add up both rows. Do you find the numbers of the text?
- *(b)* In which system is the share of the second row largest, and in which is it smallest?
- *(c)* The systems with pairs of mirror images are the tetragonal (3 pairs), the trigonal (3), the hexagonal (4) and the cubic (1). Why is no pair orthorhombic?
- *(d)* From these numbers compute 219.
:::

::: exercise exr:rpt-half-filled {level=2 kind=data}
An invented record of an oxide of a metal M says: $Fm\bar 3m$ with 192 moves, $a = 430.0$ pm, M at a place with 48 holders, filled to 0.94, and O at a place with 48 holders, filled to 1.

- *(a)* How many M and O atoms has the cell? Write the formula.
- *(b)* The density from the record is 5.72 g/cm³. Find the molar mass of M. Which metal can it be?
- *(c)* A friend reads "0.94" and says that each atom of the metal has lost six percent of its mass. What do you tell him?
- *(d)* The oxygen is $\mathrm{O^{2-}}$. What must be true for the charge of the metal, on average?
:::

::: exercise exr:rpt-check-a-sentence {level=2 kind=context}
A page for schools says: "Salt is cubic because its cell has equal edges."

- *(a)* What is wrong with "because"?
- *(b)* Write a better sentence of at most twenty words.
- *(c)* A pupil asks how one can *see* on salt that the better sentence is true, without X-rays. What can you show, and what can you not show?
:::

## Hard nuts

::: exercise exr:rpt-twice-a-glide {level=3 kind=derivation}
Write a move as a matrix $W$ and a push $\mathbf w$: it sends $\mathbf r$ to $W\mathbf r+\mathbf w$.

- *(a)* Write $W$ and $\mathbf w$ for the $c$ glide $(x,\,\tfrac12-y,\,z+\tfrac12)$.
- *(b)* Show that two moves $(W,\mathbf w)$, one after the other, give $(W^2,\ W\mathbf w+\mathbf w)$.
- *(c)* Do this for the glide in (a). What happens to the $\tfrac12$ in the second place, and what to the one in the third?
- *(d)* Split any $\mathbf w$ of a mirror into a part in the plane and a part across it. Which part can one remove by another origin, and which part is the glide?
:::

::: exercise exr:rpt-missing-word {level=3 kind=data}
Somebody spilled coffee on a record. You can still read "$P2_1/$" and the four places of one atom in the cell:
$$ (\qty{0.10}{}\text{, }\qty{0.20}{}\text{, }\qty{0.30}{}), \quad (\qty{0.40}{}\text{, }\qty{0.70}{}\text{, }\qty{0.20}{}), \quad (\qty{0.90}{}\text{, }\qty{0.80}{}\text{, }\qty{0.70}{}), \quad (\qty{0.60}{}\text{, }\qty{0.30}{}\text{, }\qty{0.80}{}) . $$

- *(a)* Which move leads from the first place to the third?
- *(b)* Which leads from the first to the second? Where does this axis stand?
- *(c)* Which move makes the fourth from the first? What is the letter under the coffee?
- *(d)* Would you put this crystal into another drawer than one with $P2_1/c$?
:::

::: exercise exr:rpt-protein {level=3 kind=estimation}
A crystal of lysozyme, a protein from the white of an egg, has the group $P4_32_12$ with 8 moves and a tetragonal cell with $a = 7.854$ and $c = 3.777$ nm [@pdb193l]. One mole of the protein has 14.3 kg. A protein without water has a density of about 1.35 g/cm³, and crystals of proteins hold much water: take one half of the volume.

- *(a)* Estimate how many molecules the cell holds.
- *(b)* Your number is not a whole one. Which numbers does the group allow, if the asymmetric unit holds one molecule, two, or more? Which one do you take?
- *(c)* With this number, how large is the share of water in truth?
- *(d)* Why can the molecule not sit on one of the axes of order 2 here? What would have to be true for it?
:::

::: exercise exr:rpt-five-sentences {level=3 kind=context}
A friend who likes football asks why no crystal has a turn of order 5, when a football is full of pentagons.

- *(a)* Answer in five sentences, without a formula and without the word "lattice".
- *(b)* Read your sentences again. Which one would a careful friend attack? Repair it.
:::

::: exercise exr:rpt-three-records {level=3 kind=data}
Three records of rutile, all with $P4_2/mnm$, Ti at $(0,0,0)$ and O at $(x,x,0)$. One of them we have spoiled on purpose.

| Record | $a$, pm | $c$, pm | $x$ |
| --- | -----: | -----: | -----: |
| 1 | 459.3 | 295.9 | 0.3051 |
| 2 | 460.3 | 296.6 | 0.3045 |
| 3 | 459.3 | 295.9 | 0.3501 |

- *(a)* Compute the density of all three. Can you find the bad one with it?
- *(b)* Compute the two distances from Ti to O: $x\sqrt2\,a$, and $\sqrt{2(\tfrac12-x)^2a^2+c^2/4}$.
- *(c)* Which record is spoiled, and what did we do?
- *(d)* What do you learn for the checking of records?
:::
