---
title: Charges, Orbitals and Stories
---

You want to explain why methanol pulls at a neighbour, and you need one number: how much charge sits on its oxygen atom? So you ask a program. It computes the cloud of electrons once. Then it prints the five answers of @fig:chg-opening.

::: figure fig:chg-opening {fig=q2-11-opening-five-answers width=1}
Methanol and five answers to one question. All five come from the same cloud, B3LYP/def2-TZVP at the minimum of B3LYP/6-31G*. The names are the names of the rules.
:::

@@openratio@@ The machine made no mistake, and neither did you. You can repeat the run tomorrow, on another computer, and get the same five numbers. What went wrong, then?

Nothing went wrong. The question was not finished. "How much charge sits on the atom" needs a second sentence: where does the atom end? In a molecule no fence stands between two atoms. Each of the five rules builds a fence of its own, and each counts what lies on its side. This chapter shows you how the fences are built, and which numbers need no fence at all.

::: figure fig:chg-three-views {fig=q2-11-three-views-methanol width=1}
Three views of methanol. Left: a closed bottle, drawn, with its hazard labels. Middle: the molecule as balls and sticks. Right: a map of the computed cloud (B3LYP/def2-TZVP) in the plane of the heavy atoms. Neighbouring lines differ by a factor of two.
:::

@fig:chg-three-views has the three things that you should keep apart. The bottle is what you can hold. (Leave it closed, for methanol is a poison that can blind and kill [@njmethanol2016]. This volume gives no way to make or use it.) The balls are a drawing, and their borders were chosen by the person who drew them. The map is the result of the calculation. Look for a border in it.

## Goals

After this chapter you can:

- say which results of a program can be compared with a measurement, and which cannot;
- compute a dipole moment from charges, and say why it differs from the one of the cloud;
- choose a rule for the charges that fits your question;
- turn a picture of orbitals into another one of the same molecule;
- write a sentence about charges that stays true when somebody changes the program.

## Are you ready?

1. A cloud has the density $\rho$. What do you get when you add it up over all space?
2. Two charges $+q$ and $-q$ are 100 pm apart, and $q$ is one elementary charge. How large is the dipole moment?
3. What do the signs $\delta^+$ and $\delta^-$ on a drawing tell you, and what do they not tell you?
4. In a calculation you go from 6-31G* to def2-TZVP. What happens to the number of functions, and what happens to the energy?
5. What does the density matrix $\mathsf P$ have to do with the cloud?

The answers: the number of electrons (@def:orb-density for one of them). 4.803 D (@def:sha-dipole). They tell the direction of the shift, and not its size. The number of functions grows, and the energy of Hartree-Fock goes down as a rule, for more functions leave more freedom. And $\mathsf P$ says how much of each product of two functions is in the cloud (@def:scf-density-matrix).

## Predict

You take a larger set of functions. It describes the cloud better. Will the five answers of @fig:chg-opening come closer to each other? Write down yes or no, with a reason. In Section 3 you can look.
