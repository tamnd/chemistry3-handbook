---
title: Five ideas that go wrong
---

A trap in this chapter hides behind a correct calculation. The determinant is right, the two numbers are right, and then somebody says what they *mean*. The five boxes below are such sentences. They are mistakes that the chapter invites, and not a list from a study. Read the first lines of each box and give your answer before you go on.

::: misconception mis:eig-line-per-bond (Not one line for each bond)
"Carbon dioxide has two bonds, so a table lists two wavenumbers for stretching, one for each bond."

The count of two is right, and the reason is wrong. In the motion at 2,349 cm⁻¹ both bonds swing at once, and in the motion at 1,333 they do so too. A wavenumber belongs to a *motion of the whole molecule*. You see it in the infrared spectrum as well. It has only one line for stretching, at 2,349, because light cannot drive the symmetric stretch (@sec:eig-infrared). With a line for each bond, two equal bonds would give the same line twice. Try the sentence on the 667. @fig:eig-each-bond has that motion too. No bond gets longer there, and all three atoms take part. What tables call "the stretch of the C=O bond" is a motion where most of the swing sits in one bond. This works when the neighbours swing at other wavenumbers, because then the coupling does little (@sec:eig-unequal). Two equal bonds at one atom never work like this (@sec:eig-co2).
:::

::: figure fig:eig-each-bond {fig=f1-09-each-bond-its-tone width=1}
The idea and the molecule. Left: each bond with its own tone. Right: the motions that the molecule has, with the number that belongs to each.
:::

::: misconception mis:eig-equal-shares (The lower level does not belong to both alike)
"A bond is shared, so the two electrons in the lower level are at both atoms equally often."

That is true for two hydrogen atoms, where the partners are equal. If one orbital is lower, the lower mixture is mostly made of it (@sec:eig-unequal). With a gap of three couplings the shares are 92 and 8 percent, as in @fig:eig-shares-both. The other atom gets its share back in the upper level, but there the electrons are missing. So a shared pair can sit mostly at one atom, and this is what a polar bond is.
:::

::: figure fig:eig-shares-both {fig=f1-09-shares-both-levels width=1}
The shares in both levels for a gap of three couplings. Each column has 100 percent, and each row too. But only the lower level is filled.
:::

::: misconception mis:eig-diagonal (The eigenvalues do not stand on the diagonal)
"The matrix has the rows (4, 1) and (1, 3), so the eigenvalues are 4 and 3."

This works for the chain A → B → C, and there you may have got used to it. It works because all numbers above the diagonal are zero. If the numbers on both sides are different from zero, the eigenvalues move. With a coupling the upper one goes up and the lower one goes down (@sec:eig-levels). The sum is 7 both times, so a check with the sum does not find this mistake. The product finds it: the determinant is 11 and not 12. The eigenvalues are 4.62 and 2.38.
:::

::: misconception mis:eig-fast-rules (The fast step does not rule the end)
"The first step has the largest rate constant, so it decides how long the reaction takes."

It decides how the reaction *begins*. The part with the largest number dies first, and after that you do not see it any more. What is left at the end is the part whose eigenvalue is nearest to zero (@sec:eig-fast-dies). When many people go through a wide door and then a narrow one, the narrow one tells how long you wait.
:::

::: misconception mis:eig-trick (An eigenvalue is more than a trick for examinations)
"You take λ away from the diagonal, set the determinant to zero, and solve. What the two numbers are good for, nobody knows."

The recipe is the shortest part of the subject. Say what the arrow is, and you know what the number is. If the arrow is a mixture of sugars, the number is the part that is left after a quarter of an hour. If it is a motion, the number is the square of a frequency. If it is a sum of two orbitals, it is an energy. The question is the same each time: which arrow keeps its direction? You can ask it with a pencil and no recipe (@sec:eig-stay). When you have an answer, put it back into the matrix (@fig:eig-check-by-hand). That takes ten seconds, and it is a better test than any recipe.
:::
