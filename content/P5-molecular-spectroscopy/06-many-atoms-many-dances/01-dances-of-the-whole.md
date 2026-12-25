---
title: Dances of the Whole
---

Two people hold hands and jump. If one of them jumps higher, the other one feels it. After a while they find a way in which both jump in the same beat. There is a second way: one is up when the other is down. Everything else that they do is a mixture of the two and does not last.

## A motion that keeps its form {#sec:nmd-keeps-its-form}

Atoms in a molecule hold hands all the time. Think of a molecule that has got a push somewhere. Now it trembles in a way that nobody can describe. But this wild motion is a sum of a few simple ones. In a simple one all atoms go through their places of rest at the same moment, and all of them need the same time for one swing. In F1 this was called a *normal mode* (@def:eig-mode). In this volume we also say a *dance*.

What makes a dance special? It keeps its form. Water in the dance at 1595 cm⁻¹ opens and closes its angle, and the bonds have almost nothing to do. If nothing disturbs the molecule, it will still do only this after a million swings. A single bond that you have pulled out does not keep its form. Soon the other bond moves, too.

You can see the sum in @fig:nmd-by-hand. One H atom of water is pulled away from its place, and then it is left to itself. The swing of this bond grows weak, nearly stops and comes back, although nothing touches the molecule. That looks strange. But the curve is the sum of three regular curves, one for each dance, and the two large ones have nearly the same beat. The bend has nearly no part in it, because the atom was pulled along its bond.

::: figure fig:nmd-by-hand {fig=p5-06-normal-modes-by-hand width=1 interactive=normal-modes-by-hand}
One H atom of water was pulled out along its bond. Top: how far this bond is stretched in the first 340 fs. The three lower curves are the parts of the three dances. All is computed from the springs of @sec:nmd-three-springs. In the moving picture you choose how both H atoms are pulled, and you see how the three dances share the energy.
:::

This is why the light knows the dances and not the bonds. A wave with one frequency pushes in one beat. A motion that has *one* beat can answer it. A bond has two beats mixed together, so it is no partner for this wave.

@fig:nmd-dances has the dances of two molecules. The arrows show where each atom goes. In the next half of the swing all arrows turn round. The oxygen in water moves, too, but it is heavy, so it moves so little that its arrow would hide behind the ball. The figure leaves that arrow out.

::: figure fig:nmd-dances {fig=p5-06-dances-of-water-and-co2 width=1 interactive=dances-of-water-and-co2}
The three dances of water and the four of carbon dioxide, computed from the masses and the springs of @sec:nmd-tables and @sec:nmd-three-springs. The arrows are too long: ten times for water, thirty times for the stretching of carbon dioxide and fifteen times for its bend. The places in cm⁻¹ are measured [@nistwatervib2026] [@nistco2vib2026]. In the moving picture you choose a dance, move the molecule through its swing and turn it.
:::

The names in the tables come from these pictures. In $\nu_1$ of water both bonds get longer together, "in step". In $\nu_2$ the angle opens and closes. In $\nu_3$ one bond gets longer while the other gets shorter, "against each other". The numbers 1, 2 and 3 are only names, and a table does not sort them by energy.

::: remark rem:nmd-enlarged (How large is the motion?)
In the lowest state the O-H bond of water changes its length by about 7 pm to each side, and it is 96 pm long. So a true drawing would show almost nothing. All drawings of this chapter say how many times the motion was enlarged.
:::

## Count before you look {#sec:nmd-count}

How many dances are there? F7 has given the answer and its proof (@der:wig-three-n-minus-six). We recall it in one line, because you will need it every day.

::: figure fig:nmd-nine {fig=p5-06-nine-arrows-for-three-atoms width=1}
Three atoms have nine arrows. Three of them carry the whole molecule away, three turn it, and three are dances.
:::

::: law law:nmd-count (The number of the dances) {lean="none: recalled from F7, where the proof stands"}
A molecule with $N$ atoms has
$$ 3N - 6 \ \text{dances, or}\ 3N - 5\ \text{when all atoms lie on one line.} $$ {#eq:nmd-count}
Each dance is counted once. When two dances have the same frequency because of the shape, the table prints one number for them, but they are two.

*Evidence:* the derivation in F7, and the measured spectra of thousands of small gases.
:::

::: example ex:nmd-count-five (Five molecules)
| Molecule | Atoms | On one line? | Dances |
| --- | ---: | --- | ---: |
| water, $\ce{H2O}$ | 3 | no | 3 |
| carbon dioxide, $\ce{CO2}$ | 3 | yes | 4 |
| ammonia, $\ce{NH3}$ | 4 | no | 6 |
| methane, $\ce{CH4}$ | 5 | no | 9 |
| benzene, $\ce{C6H6}$ | 12 | no | 30 |

*Look back.* Benzene has 12 bonds and 30 dances. Even the count tells you that a dance is no property of a bond.
:::

Why has carbon dioxide one more than water, with the same number of atoms? A straight molecule can turn in two ways only. Turning about its own line moves none of the atoms (@fig:nmd-straight). The number that is not needed for turning is left for one more dance. The bend of carbon dioxide can go up and down, or to you and away from you. These are two dances with one frequency, 667 cm⁻¹.

::: figure fig:nmd-straight {fig=p5-06-straight-molecule-has-one-more width=1}
Left: a turn of carbon dioxide about its own line. No atom goes anywhere. Right: the bend, seen in two directions. They are two dances.
:::

## Which of them can the light see? {#sec:nmd-seen}

Not every dance gives an infrared line. You know the reason from Chapter 2: the dipole must change on the way. F7 can say this for each molecule without a sum (@prop:see-raman stands beside it for the other kind of light). For our two molecules you only need to look at the pictures.

*Water.* It has a dipole that points along the middle line. The dance in step and the bend make it longer and shorter, and the third dance tilts it. All three change the dipole, so all three give a line. They are not equally strong. The bend has the strength 62.5 km/mol, the dance against each other 41.7, and the dance in step only 2.9 [@cccbdbfundamentals2022].

*Carbon dioxide.* At rest it has no dipole. In step, both oxygen atoms go out together. The two halves stay equal, and there is still no dipole. This dance is dark in infrared light. Against each other, the left half and the right half differ, and a dipole goes to and fro. This is the strong line at 2349 cm⁻¹. The bend pushes the carbon out of the line, and a small dipole stands across the molecule. This is the line at 667 cm⁻¹, which keeps the Earth warm (Chapter 13).

A dance that is dark for infrared light is still there. It takes its share of the heat, and another kind of light can see it (Chapter 7).

::: figure fig:nmd-check-count {fig=p5-06-check-count width=1}
For the check: five molecules and five counts. One of the counts is wrong.
:::

::: check chk:nmd-count (Check yourself)
1. Which count in @fig:nmd-check-count is wrong, and what is the right one?
2. Ethyne, $\ce{HCCH}$, has four atoms on one line. How many dances does it have? And how many has formaldehyde, $\ce{H2CO}$?
3. A student says: "The line at 3657 is the left O-H, and the line at 3756 is the right O-H." Which experiment with a mirror, on paper, shows that this cannot be?
:::
