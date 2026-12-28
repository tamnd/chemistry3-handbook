---
title: Problems
---

All chains, links and gaps without a source are models made up for this page. Take $\beta$ as negative, two seats for each level, and 1 eV for each particle as 96.485 kJ/mol. For light, the wavelength in nanometres is 1240 divided by the energy in eV.

## First steps

::: exercise exr:rtb-ring-of-eight {level=1 kind=computation}
1. Write all levels of a ring of eight equal atoms, in units of $\beta$ from $\alpha$.
2. Check that their sum is zero.
3. Each atom brings one electron. Which levels are full, which are half full, and what is the gain for each atom?
4. Compare the gain with the ring of six and with the endless chain. Which rule from Q1 do you see?
:::

::: exercise exr:rtb-four-waves {level=1 kind=context views=true}
Here are four orbitals of a ring of eight atoms. The numbers are the sizes and signs at the atoms 1 to 8, and atom 8 is next to atom 1.

| Orbital | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| a | 1 | −0.71 | 0 | 0.71 | −1 | 0.71 | 0 | −0.71 |
| b | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| c | 1 | 0 | −1 | 0 | 1 | 0 | −1 | 0 |
| d | 1 | 0.71 | 0 | −0.71 | −1 | −0.71 | 0 | 0.71 |

1. Draw each orbital as a row of circles, large for 1, small for 0.71, in two colours for the signs.
2. Put the four in order from the lowest to the highest, only by looking at the links.
3. Test your order. At atom 1, add up the two neighbours. Which energy does each orbital have?
4. By which angle does each wave turn from one atom to the next? Give $k$ in units of $\pi/a$, and mark the four points on a sketch of the band.
:::

::: exercise exr:rtb-width-from-link {level=1 kind=computation}
A model chain has $\alpha = -5.0$ eV and $\beta = -1.5$ eV. Its atoms are 250 pm apart, and the chain is 1.0 mm long.

1. How wide is the band? Where are its bottom and its top?
2. Give the width in kJ/mol. Compare it with a strong single bond of about 400 kJ/mol. Why is this comparison not fair?
3. How many levels are in the band, and what is the mean step between two of them?
4. The chain is cut in half. What happens to each of your three answers?
:::

::: exercise exr:rtb-count-the-levels {level=1 kind=estimation}
A copper wire has a length of 1 m and a cross-section of 1 mm², so its volume is 1 cm³. The cell of copper is a cube with an edge of 361.5 pm and has four atoms [@swanson1953a].

1. Guess first: how many levels does the band have that is made of one s orbital on each atom? Write down a power of ten.
2. Compute it.
3. The band is some 10 eV wide (a round number). What is the mean step?
4. You count one level each second, day and night. How many years do you need?
:::

## Two ideas at once

::: exercise exr:rtb-three-atoms {level=2 kind=derivation}
Three equal atoms can stand in a row or in a triangle. All links that exist have the same $\beta$.

1. The levels of the triangle are $\alpha + 2\beta$ once and $\alpha - \beta$ twice. Get them from the circle.
2. For the row, try the orbital $(1, x, 1)$. Write the condition for an atom at the end and for the atom in the middle, and find $x$ and $E$. Which third orbital is missing, and which energy does it have?
3. Fill in two, three and four electrons. For each number say whether the row or the triangle gains more.
4. The ion H₃⁺ has two electrons. Which shape do you expect?
:::

::: exercise exr:rtb-link-from-a-needle {level=2 kind=data}
In the experiment of @sec:rtb-fixed-lines a single place for an electron has its level at about 3.4 eV. In long rows of such places the lowest level stops at a fixed value [@girovsky2017].

| Distance of two places / pm | Lowest level of a long row / eV |
| ---: | ---: |
| 1065 | 3.35 |
| 710 | 3.18 |
| 502 | 3.10 |

1. The model of this chapter says where the lowest level of a long chain is. Use it to get $|\beta|$ for each distance.
2. How wide would each band be?
3. The value 3.4 eV is good to about 0.05 eV. Which of your three links can you trust, and which one says hardly more than "small"?
4. For the distance of 710 pm the lowest level stops moving after about five places. What does the formula of the open chain give for five places? Is the difference from the endless chain large enough to see, if a level can be read to about 0.05 eV?
:::

::: exercise exr:rtb-three-chains {level=2 kind=computation views=true}
::: figure fig:rtb-problem-chains {fig=m2-07-problem-three-chains width=1}
Pieces of three chains without end. The numbers are the links $|\beta|$ in eV. Each atom brings one electron.
:::

1. Which chain has no gap?
2. Compute the gap of the two others.
3. How far is it from the lowest to the highest level in each chain? What do you notice?
4. Sketch the three bands side by side, on one scale, with the filled part dark.
5. Your friend turns chain c by one atom, so that it begins with 1.1. Does the gap change?
:::

::: exercise exr:rtb-quarter-filled {level=2 kind=derivation}
A chain has only one electron for *two* atoms.

1. Up to which $k$ is the band filled? Up to which energy?
2. Use @der:rtb-gain to get the gain for each atom, and then for each electron.
3. Test it with rings. Compute the gain for each atom in a ring of 8 with four electrons and in a ring of 12 with six electrons.
4. With one electron for each atom the gain for each *electron* is $1.27\beta$. Here it is larger. Why?
:::

::: exercise exr:rtb-next-row {level=2 kind=data}
Here are metals of the row below, from the same tables as in @lab:rtb-melting-row [@robie1995]. Many metals of this row have no page there. Cadmium is poisonous [@atsdrcadmium2026], and here it is only a number.

| Metal | Outer electrons | Melting point / K |
| --- | ---: | ---: |
| Sr | 2 | 1050 |
| Zr | 4 | 2125 |
| Mo | 6 | 2890 |
| Ag | 11 | 1234.9 |
| Cd | 12 | 594.18 |

1. Draw the five points into the picture of the first row.
2. Compare each metal with the one above it in the periodic table. Where is the difference large, and in which direction?
3. The outer orbitals of the lower row reach farther. What does this do to the links and to the width, and what does it do to the gain at half filling?
4. Somebody says: "The top of this row is at molybdenum." What do you know, and what do you not know?
:::

::: exercise exr:rtb-levels-disappear {level=2 kind=context}
You read in a forum: "In a metal the orbitals overlap so much that the levels disappear and become a band."

1. What does the number of levels depend on? Does overlap change it?
2. In a chain of fixed length you make the overlap *stronger*. Do the levels move closer together or farther apart?
3. In which limit do all levels fall on one line?
4. Write a better sentence, not longer than the first one.
:::

## A long evening

::: exercise exr:rtb-density-by-slope {level=3 kind=derivation}
::: figure fig:rtb-problem-density {fig=m2-07-problem-density width=1}
The density of states of a chain with two links, for parts 5 and 6. Model.
:::

1. The waves of a long open chain have equal steps in $ka$ from 0 to $\pi$. How many levels *for each atom* lie in a small step $\mathrm{d}(ka)$?
2. Take the derivative of @eq:rtb-band and get the step in energy that belongs to $\mathrm{d}(ka)$.
3. Divide, and show that $g = \dfrac{1}{2\pi|\beta|\sin ka}$. Compute it at $\alpha$ for $\beta = -2.0$ eV.
4. Write $\sin ka$ with the help of the energy, and get @eq:rtb-crowd.
5. Now read @fig:rtb-problem-density. From its four edges find the two links.
6. The density has horns at the inner edges too, at the gap. Explain them with the curves in @fig:rtb-gap, without a formula.
:::

::: exercise exr:rtb-two-kinds {level=3 kind=derivation}
A chain has two kinds of atoms in turn, A with $\alpha_\mathrm{A}$ and B with $\alpha_\mathrm{B}$. All links are equal.

1. Take a wave with the size $u$ on the A atoms and $v$ on the B atoms, and a turn of $ka$ from one atom to the next. Explain why this gives
$$ (E - \alpha_\mathrm{A})\,u = 2\beta\cos(ka)\,v, \qquad (E - \alpha_\mathrm{B})\,v = 2\beta\cos(ka)\,u. $$
2. Multiply the two equations and solve for $E$. Measure from the mean of the two $\alpha$, and write $2\Delta$ for their difference.
3. Where on the $k$ axis is the gap, and how large is it? What does the link do to it?
4. Take $2\Delta = 3.0$ eV and $\beta = -1.0$ eV. Where do the two bands begin and end?
5. At the gap, on which atoms does the orbital of the lower band sit? And of the upper band?
6. Salt has Cl with a low $\alpha$ and Na with a high one. What does your model say about it, in one sentence?
:::

::: exercise exr:rtb-plastic {level=3 kind=estimation}
The gap of polyacetylene is about 1.7 eV [@nobelpolymers2000].

1. From which wavelength on, towards the blue, can the chain take in light? Which part of the visible light, 400 to 700 nm, is left over? What do you expect to see?
2. Read the gap with @eq:rtb-pair-gap. How different are the two links?
3. Take 2.5 eV as the mean link (a round number for this problem). Where are the edges of the two bands? By which factor is the strong link stronger?
4. Suppose the bonds were all equal. What would the model say for the colour of longer and longer chains?
5. The model leaves something out: an electron that was lifted leaves a missing electron behind, and the two attract each other. So the light sees less than the distance of the levels. Is your difference of the links then too large or too small?
:::

::: exercise exr:rtb-stretched-wire {level=3 kind=computation}
The cell of copper is a cube with an edge of 361.5 pm, with atoms at its corners and in the middle of its faces [@swanson1953a].

1. Show that the nearest neighbours are 255.6 pm apart.
2. How many nearest neighbours does an atom have?
3. A single row of such atoms is stretched by 1 percent. In the model of @fig:rtb-distance the link falls by the factor e for each 60 pm. By which factor does the width of the band change?
4. The band was 8.0 eV wide. How wide is it now? What happened to the number of levels?
5. Give a rule: a stretch of $x$ percent changes the width by about how many percent?
6. In a real wire, a stretch makes the wire thinner as well. Why does this make the change of the width smaller than in the single row?
:::

::: exercise exr:rtb-tell-a-friend {level=3 kind=context}
A friend who knows molecular orbitals and no solids finds @fig:rtb-reading in your book.

1. Explain the picture in five sentences. The words "band", "state" and "structure" are not allowed.
2. The friend says: "The curves cross, so the electrons bump into each other there." Answer.
3. The friend says: "The curves are lines, so the electrons can have every energy on them." Answer with a number for a grain of silicon with $10^{18}$ units.
4. Silicon has 14 electrons in each atom, and the four dark curves hold eight for each unit of two atoms. Where are the others, and what would their curves look like?
5. The friend asks why the gap in the picture is not the gap in the table. Answer in two sentences.
:::
