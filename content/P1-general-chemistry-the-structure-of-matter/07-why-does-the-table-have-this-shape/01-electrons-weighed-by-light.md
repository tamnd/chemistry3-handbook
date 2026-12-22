---
title: Electrons Weighed by Light
---

<!-- chb:allow W006 the depth of a level is an energy in eV -->
A ball lies at the bottom of a well, and you cannot see how deep the well is. But you can shoot the ball out with a spring whose energy you know, and you can measure how fast it still is when it comes over the edge. A fast ball had a short way. A slow one came from far below. The difference between what the spring gave and what is left at the edge is the price of the way up. @fig:per-ball-in-a-well has two such wells.

::: figure fig:per-ball-in-a-well {fig=p1-07-ball-in-a-well width=1}
The same spring in two wells. The two bars are equally tall, because the spring gives the same energy each time. The deep well takes most of it, and the ball comes out slowly. Only the bars are to scale.
:::

That is the whole idea of this section, and @fig:per-pes-setup has the parts of the instrument. The well is an atom, the ball is one of its electrons, and the spring is a photon.

::: figure fig:per-pes-setup {fig=p1-07-pes-setup width=1}
Light of one energy meets a thin gas and frees electrons. The two curved plates are charged and bend the path of an electron. Only an electron with the right speed gets round to the counter. A pump keeps the inside nearly empty, so that nothing gets in the way. Not to scale.
:::

A lamp sends light into a gas, and all photons of the lamp have the same energy. A photon does its work in one piece, as you know from Chapter 5: one atom takes in the whole photon, and one electron leaves. The electron flies between two charged plates that bend its path. If it is slow, it hits the inner plate. If it is fast, it hits the outer one. Only one speed gets through. Change the charge on the plates little by little, count the electrons that arrive, and you learn how many electrons came out with which speed.

## The rest tells the depth {#sec:per-the-rest-tells}

Let $E_\mathrm{photon}$ be the energy of one photon and $E_\mathrm{k}$ the kinetic energy of the free electron. The energy that is missing was needed to get the electron out.

::: law law:per-photoelectron (The depth of an electron) {evidence=lab:per-core-levels lean="none: an empirical law, a balance of energy"}
A photon frees one electron from an atom that is at rest. The electron sat at the depth
$$ E_\mathrm{level} = E_\mathrm{photon} - E_\mathrm{k} $$ {#eq:per-photoelectron}
below the energy of an electron that is free and at rest. The atom becomes a positive ion.
:::

This is the conservation of energy and nothing more. The heavy ion takes a tiny part of the energy with it, and we leave it out. In this chapter the depth is a positive number. A large number means that the electron is held firmly.

::: example ex:per-helium-lamp (A lamp, an unknown gas)
A lamp with helium in it gives light of the wavelength $\lambda = \qty{58.43}{nm}$. That is far in the ultraviolet, and air swallows it. One photon of this light has the energy
$$ E_\mathrm{photon} = \frac{\const[6]{h} \times \const[6]{c}}{\lambda} = \qty{21.22}{eV}. $$
The light falls into an unknown gas of single atoms. The electrons come out with $E_\mathrm{k} = \qty{5.46}{eV}$. So they sat at the depth
$$ E_\mathrm{level} = E_\mathrm{photon} - E_\mathrm{k} = \qty{15.76}{eV}. $$
Look for this number in a table of the elements. The first electron of argon costs 15.76 eV, and no other element comes within 1 eV of it [@kramida2024]. The gas is argon. @fig:per-energy-sum has the same numbers as a picture.
:::

::: figure fig:per-energy-sum {fig=p1-07-energy-sum width=0.85}
The numbers of the example as a height, drawn to scale. The photon pays the way up to the dashed line, and what it pays too much becomes motion.
:::

You can test the law without any new theory. Take another lamp. The photon is then larger, the electrons come out faster, and the difference must be the same 15.76 eV. It is. There is also a second road to the number that has no flying electrons in it. Chapter 5 reads the energy of an atom from the lines of its light, and the lines crowd together at the energy where the electron gets free. The value 15.76 eV in the table comes from such lines. The two roads meet.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
What does an electron do that sits deeper than 21.22 eV? The photons of this lamp are too small for it. It stays, and you see nothing of it. To reach the deep electrons you need X-rays, with photons of hundreds or thousands of electronvolts. So a silent instrument does not say "there is no electron here". It says "not with this lamp".

## One peak, one peak, two peaks {#sec:per-one-peak-two-peaks}

Draw the depth to the left and the number of counted electrons upwards. The picture is a **photoelectron spectrum**. Each group of electrons with the same depth makes one peak. @fig:per-pes-hydrogen-helium starts with the two smallest atoms.

::: figure fig:per-pes-hydrogen-helium {fig=p1-07-pes-hydrogen-helium width=0.85}
Hydrogen atoms and helium atoms. The places of the peaks are measured [@kramida2024]. Their width is drawn by us, and the area stands for the number of electrons. Each long step on the axis is a factor, and not a sum: from 5 to 10 is as far as from 50 to 100.
:::

Hydrogen has one electron, and so one peak, at 13.6 eV. You know this number from Chapter 5. Helium has two electrons and also one peak. It is twice as large, and it sits at 24.6 eV. Read both facts slowly. The two electrons of helium sit at the *same* depth, and the first one costs more than the one of hydrogen, because the nucleus has two charges now. Yet twice the charge does not cost twice the energy, for 24.6 is less than two times 13.6. The two electrons push each other, and that makes it easier to take one. Chapter 8 follows this thought.

Now lithium, with three electrons. What do you expect? One large peak with three electrons, still deeper than that of helium? Say it before you look at @fig:per-pes-lithium.

::: figure fig:per-pes-lithium {fig=p1-07-pes-lithium width=0.85}
<!-- chb:allow W006 the depth of a level is an energy in eV -->
Lithium atoms, one by one in a gas. Two electrons sit deep, and the third sits close to the edge.
:::

There are two peaks. Two electrons sit at 64.4 eV, deeper than in helium. The third costs only 5.4 eV, twelve times less. It did not find a place with the other two. If there were room for it down there, it would not stay up here, since an electron that falls to a lower place gives energy away as light, and nothing holds it back.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
This is the first clue of the chapter, and it is a big one. *Two electrons fill a place, and the third has to go somewhere else.* The names stand over the peaks. They are the names of the orbitals from Chapter 6, a number and a letter: the deep pair is in 1s, and the last electron is in 2s.

It is also the first half of an answer to the three metals in the water. What water takes from lithium is the electron in 2s, the cheap one. The pair in 1s stays with the nucleus.

::: misconception mis:per-one-price (All electrons of an atom are held equally)
*"The ionization energy of lithium is 5.4 eV, so 5.4 eV is the energy that frees an electron of lithium."* The number belongs to one electron of the three, the cheapest. The two others cost 64.4 eV each, if it is the first to go, as @sec:per-one-peak-two-peaks shows. When you meet a table with one number for each element, ask which electron it speaks about. It is nearly always the one that is easiest to take.
:::

::: check chk:electrons-weighed-by-light
<!-- chb:allow W006 the depth of a level is an energy in eV -->
1. A photon of 40.8 eV frees an electron from helium, where it sat 24.6 eV deep. What kinetic energy does it have?
2. You use a lamp with photons of 21.2 eV on helium gas. What do you see?
3. In the spectrum of lithium one peak is twice as large as the other. Which one, and why?
4. A friend uses a stronger lamp of the same colour, with twice as many photons in each second. What changes in the spectrum, and what does not?
5. The depth of the 2s electron of lithium is 5.392 eV. How much is it in kJ/mol, if 1 eV for each atom is 96.485 kJ/mol?
:::
