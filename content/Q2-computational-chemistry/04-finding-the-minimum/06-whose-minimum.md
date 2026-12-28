---
title: Whose minimum?
---

Now you can walk, stop and test. At the end you hold a structure with real wavenumbers. Is it *the* structure of the molecule? It has two owners, and none of them is the molecule. One is the person who chose the start, and the other is the method.

## The valley of the start {#sec:min-valley-of-the-start}

A walk downhill never climbs a hill on purpose. So it ends in a valley near its start, and it cannot know that a lower one lies behind the next pass.

::: law law:min-near (The end belongs to the start) {lean="none: a rule of experience about walks, with exceptions in the text"}
A walk downhill ends in a valley near its start. The low energy of the end says nothing about valleys that the walk has not seen.
:::

::: figure fig:min-five-starts {fig=q2-04-five-starts-three-valleys width=1 interactive=five-starts-three-valleys}
Five starts on the test surface and their ends, for the walk that learns. On a screen you choose the start and see where it leads.
:::

::: example ex:min-basins (Colour the map)
*Let the walk that learns begin at 2475 places of a grid over the test surface. How many end in the lowest valley?*

*Guess* a share before you read on.

*Count.* 1240 walks end in the left valley, which is the lowest, 777 in the middle one, and 458 in the right one.

*As shares.* That is 50, 31 and 19 percent. If you throw a dart at the map, you find the lowest valley every second time.

*Look at the borders* (@fig:min-basins). They run roughly along the ridges, but they belong to the walk too. The place (0.50, 0.50) lies near a border. The walk that learns goes from there to the right valley, and the walk with the fixed factor ends in the middle one. A long first step can cross a ridge. So another rule or another program gives a map with other borders. The valleys are the same in all of them.
:::

::: figure fig:min-basins {fig=q2-04-basins-as-colours width=1}
2475 starts, coloured by the valley in which the learned walk ends.
:::

For ethanol this is no toy. Its $\ce{O-H}$ group can point away from the chain or to the side, and each shape has its own valley (@sec:min-names). A program that starts in one of them stays there and reports a perfect minimum. It does not say, "By the way, there is another one."

::: misconception mis:min-the-structure (The program found the structure of the molecule)
It sounds right, because the program printed a structure, with a message that all is well. But it found *a* minimum, near the start that a person had typed. With five starts you get three answers on the test surface (@sec:min-valley-of-the-start). The honest sentence is: "This is the minimum of the method, reached from this start." We found no study that counts how often students believe the other sentence. We expect it from everybody who has used one start only.
:::

::: figure fig:min-error-structure {fig=q2-04-error-found-the-structure width=1}
Two people, one molecule, two starts. Each has "the structure".
:::

How do you find the lowest valley then? By many starts, chosen with a plan. This is a craft of its own, and Chapter 7 is about nothing else.

## The minimum of a method {#sec:min-of-a-method}

The second owner is the method. Each method has its own land. The hills stand at the same places, roughly, and the lowest points are shifted by a little. So there is no "minimum of water". There is the minimum of HF/def2-TZVP and the minimum of B3LYP/def2-TZVP, and there is a real molecule that has been measured.

How far apart are they? We computed eight bonds with both methods. Guess before you look: is a computed bond too long or too short, and by one, ten or a hundred picometres?

| Bond in | Measured | HF | Error | B3LYP | Error |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\ce{H2}$ | 74.14 | 73.5 | −0.6 | 74.4 | +0.2 |
| $\ce{N2}$ | 109.77 | 106.6 | −3.2 | 109.1 | −0.7 |
| $\ce{O2}$ | 120.75 | 115.2 | −5.6 | 120.4 | −0.3 |
| $\ce{CO}$ | 112.83 | 110.3 | −2.5 | 112.5 | −0.3 |
| $\ce{HCl}$ | 127.46 | 126.6 | −0.9 | 128.2 | +0.7 |
| $\ce{CO2}$ | 116.2 | 113.5 | −2.7 | 116.0 | −0.2 |
| $\ce{CH4}$ | 108.7 | 108.3 | −0.4 | 108.9 | +0.2 |
| $\ce{H2O}$ | 95.8 | 94.2 | −1.6 | 96.3 | +0.5 |

All numbers are in pm. Both methods are used with def2-TZVP, and the error is computed minus measured.

::: figure fig:min-lengths {fig=q2-04-lengths-against-measured width=1}
Computed minus measured length for eight bonds, with Hartree-Fock and with the hybrid functional B3LYP, both with def2-TZVP. Computed here. The measured lengths are from two tables of NIST [@huberherzberg2026; @nistgeometry2022].
:::

Look at the size first. No error is larger than 6 pm. The bonds themselves are 74 to 127 pm long, so even the old method hits a bond to within 5 percent. Now look at the sign. The errors of Hartree-Fock all have the same one, and their mean is −2.2 pm. The errors of B3LYP go both ways. Their mean is 0.0 pm, and their mean size is 0.4 pm.

The mean of 0.0 does not say that B3LYP is right. Look at who is on which side. The four bonds with a hydrogen atom are all too long, by 0.4 pm in the mean. The four without one are all too short, by 0.4 pm in the mean. Two groups with opposite signs hide each other in one number. Chapter 12 comes back to this.

Hartree-Fock makes bonds too *short*, all eight of them. Q1 has seen the same with another set of functions (@sec:scf-molecules). There is a reason (@fig:min-too-short). When you pull two atoms apart, one determinant cannot let the two electrons go, one to each atom. So the energy rises too steeply on the outer side. A wall that is too steep on one side pushes the lowest point to the other side.

::: figure fig:min-too-short {fig=q2-04-why-too-short width=1}
The hydrogen molecule by one determinant and by the exact answer within the same set of functions. The curves are drawn from their own lowest point. The curve of the single determinant rises faster on the right, and its lowest point lies farther to the left.
:::

::: example ex:min-ninth-bond (Use the mean error)
Ammonia, $\ce{NH3}$, is not in the table. Hartree-Fock with def2-TZVP gives 99.9 pm for its N-H bond. What do you expect for the real molecule?

*Step 1, all eight bonds.* The mean error is −2.2 pm, so you take it away again: $99.9 + 2.2 = \qty{102.1}{pm}$.

*Step 2, only bonds of the same kind.* The four bonds with a hydrogen atom have the errors −0.6, −0.9, −0.4 and −1.6. Their mean is −0.9 pm, and that gives $99.9 + 0.9 = \qty{100.8}{pm}$.

*Now look.* The measured length is 101.2 pm [@nistgeometry2022]. Without a correction the miss is 1.3 pm. With the mean of all it is 0.9 pm, and with the mean of the same kind 0.4 pm. An error that is always of one sign can be taken away in part, and the more alike the molecules are, the better it works.

*The same with B3LYP.* The run gives 101.4 pm, which is 0.2 pm too long. The four bonds with hydrogen are 0.4 pm too long in the mean, so the correction gives 101.0 pm. That is no better than before. Where an error is as small as its own spread, a mean error is of no use.
:::

## Which length was measured? {#sec:min-measured-length}

One trap is left, and it sits on the other side, in the measurement. You compare a computed length with "the" measured length of a bond. But the nuclei of the real molecule never stand still. Even at 0 K they swing.

::: figure fig:min-length-name {fig=q2-04-measured-length-has-a-name width=1}
The energy curve of a bond with its lowest vibration. The lowest point and the mean over the swing are two lengths.
:::

The outer side of the valley is softer than the inner side. So the nuclei spend more time a little outside, and the mean length is larger than the length at the lowest point. For carbon monoxide the lowest point is at 112.83 pm, and a length made from the lowest swinging state is 113.09 pm (@sec:rgd-which-length). An optimization gives the lowest point, so compare it with the first number, which tables call $R_\mathrm{e}$.

The difference is 0.3 pm here, and up to 1 or 2 pm for bonds to hydrogen. Next to an error of 2.2 pm by Hartree-Fock you may forget it. Next to a method that is good to 0.5 pm you may not.

::: check chk:min-whose
1. Two friends optimize butane with the same method. One gets an energy that is 3 kJ/mol higher. Both have a list without a minus. Who made a mistake?
2. What does the sentence "The computed $\ce{C-C}$ bond is 152.7 pm long" lack?
3. Why is a computed length from an optimization *shorter* than a mean over the swing, even if the method is perfect?
4. Look at @fig:min-basins. Name a start near a border and say what you would do before you trust its end.
:::
