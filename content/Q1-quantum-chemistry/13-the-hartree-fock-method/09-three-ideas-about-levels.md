---
title: Three ideas about levels
---

Each of these ideas is right for some system that you met earlier. This is why they feel right here. We looked for a study about how often learners have them. We found a paper of 2016 on a list of such ideas in quantum chemistry, but we have not read it, so we give no numbers.

::: misconception mis:scf-electrons-see-points (The method knows where the other electron is)
*"The program computes the push between the electrons, so it knows when two of them come close."* It computes the push between *clouds*. The number is an average over all places of both electrons, each on its own (@sec:scf-push-of-a-cloud). In @fig:scf-electrons-see-points the picture on the left is never computed. With equal spins the determinant does keep two electrons apart. With opposite spins it does nothing: if one electron of $\ce{H2}$ is at the left proton, the chance of finding the other one at the left is just the same as before.
:::

::: figure fig:scf-electrons-see-points {fig=q1-13-error-electrons-see-points width=1}
Left: what people imagine, a push between two points at one moment. Right: what the method computes, the push between two clouds. The number at the right is the same wherever electron 2 happens to be.
:::

::: misconception mis:scf-levels-add-up (The energy is the sum of the levels)
*"Two electrons on −0.918 give −1.836."* In the Hückel model of Chapter 12 this was the rule, because no push stood in the formulas. Here each level has the push of all other electrons in it, and the sum has each push twice (@sec:scf-levels-do-not-add-up, @fig:scf-levels-add-up). Test it with helium: −1.836 against −2.862 $E_\mathrm{h}$. One line repairs it, @eq:scf-half-sum. The same mistake is in the sentence "this molecule is more stable because its highest level is lower". The levels say what an electron costs. The energy says how stable the molecule is.
:::

::: figure fig:scf-levels-add-up {fig=q1-13-error-levels-add-up width=1}
The two bills for helium. Left, the wrong one: two levels, and the push is on it twice. Right, the right one: each electron by itself, and the push once.
:::

::: misconception mis:scf-more-functions (More functions give the exact answer)
*"With a large enough set of functions the calculation is exact."* It comes as near as you like to a limit, and this limit is not the exact energy (@sec:scf-never). In @fig:scf-never-gives the blue points come to rest too high. More functions make the *orbitals* better. The average cloud stays what it is. If a table says "cc-pV5Z, converged to eight decimals", the eight decimals belong to the model. Ask for the method first and for the functions second.
:::
