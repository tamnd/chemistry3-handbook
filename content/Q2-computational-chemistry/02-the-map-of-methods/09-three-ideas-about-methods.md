---
title: Three ideas that lead you astray
---

Each of these three ideas has something right in it. We found no study that counted how many learners have them, so take them as easy slips.

::: misconception mis:lev-higher-better (The higher level gives the better answer)
You pay more, so you get more. On the whole this is true, and for one single number it can fail (@sec:lev-map). A result has two errors, one from the method and one from the set. If they have opposite signs, they cancel in part, and a step to a better set takes this gift away. The number gets worse, and the calculation has become better (@fig:lev-higher).
:::

::: figure fig:lev-higher {fig=q2-02-error-higher-is-better width=1}
Two errors as two arrows, for a case from @fig:lev-map: MP2 and the energy of making water. In the set cc-pVTZ they point in opposite directions and nearly cancel. In aug-cc-pVQZ almost only the error of the method is left. We took this set as the end of the road.
:::

The famous case is B3LYP/6-31G*. Chemists have used this pair for decades. Kruse, Goerigk and Grimme showed why its numbers often look good: two errors help each other out. It lacks the far pull, which would hold molecules together, and its small set makes them stick too well [@kruse2012]. When the two do not match, it fails, and Bursch and others report failures also for easy cases [@bursch2022].

**What should you do instead?** Ask for the reason of a good number. If a better set makes the result worse, the first result was luck.

::: misconception mis:lev-functional-orbital (A functional is a kind of orbital)
B3LYP and 6-31G* stand side by side in a name, and so they look like two things of one kind. The set says out of which functions the orbitals are made. The functional is a rule that turns the density into an energy (@def:lev-functional). You can use one functional with a hundred sets, and one set with a hundred functionals. They are two directions of the map (@sec:lev-two-savings).
:::

**What should you do instead?** Put a finger on the slash. Left of it stands how the electrons feel each other, and right of it what the orbitals are made of.

::: misconception mis:lev-dft-exact (The theory is exact, so my functional is)
The proof says that an exact functional exists (@sec:lev-density). It says nothing about B3LYP. Each functional with a name is a guess, and no proof stands behind its numbers.
:::

**What should you do instead?** Read "by DFT" as "by one of some hundred guesses", and ask which one.

## Mixing is no saving {#sec:lev-mixing}

One more slip belongs here, because it costs more than the other three. The large molecule is too expensive in the good set. So somebody computes the small ones in the good set, the large one in a small set, and subtracts.

::: figure fig:lev-mixing {fig=q2-02-mixing-is-no-saving width=1}
One reaction, $\ce{C2H4 + H2O -> C2H5OH}$, by B3LYP in two ways. Above, all three molecules in the set cc-pVTZ. Below, ethanol in the smaller set 6-31G*. From the energies in CCCBDB [@cccbdbenergy2022].
:::

With cc-pVTZ for all three molecules B3LYP gives −60 kJ/mol, and the reference is −59. With ethanol in 6-31G* it gives +129 kJ/mol. A reaction that gives energy away has become one that takes it up. The number is off by 189 kJ/mol, and nothing in the printout warns you. Even the small set for all three molecules would have been better: −98 kJ/mol.

The size of this nonsense is the size of the error of the set for a *total* energy, and nothing on the other side cancels it. This is why @law:lev-same-for-both has no exception.
