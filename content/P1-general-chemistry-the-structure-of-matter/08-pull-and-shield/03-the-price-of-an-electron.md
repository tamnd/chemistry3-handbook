---
title: The price of an electron
---

The sizes of atoms rest on an agreement. The next number does not. Take a single atom in a thin gas, let light fall on it, and measure how much energy it takes until the loosest electron is free. No rule has to say where anything ends. This is why the country at the start of the chapter was built from these numbers and not from radii.

You have used the number since the first page. The **ionization energy** $E_\mathrm{i}$ is the energy that it takes to pull the loosest electron out of a single atom in a gas. For sodium the change is
$$ \ce{Na(g) -> Na+(g) + e-}, \qquad E_\mathrm{i} = \qty{5.139}{eV}. $$
For a mole of atoms, multiply by Avogadro's number. One electronvolt for each atom is 96.485 kJ/mol, so sodium has 495.8 kJ/mol. The number is positive for every atom. No atom lets an electron go for nothing.

@fig:pul-ionization-saw has the first twenty elements. This is the back part of the country, seen from the side.

::: figure fig:pul-ionization-saw {fig=p1-08-ionization-saw width=1}
The first ionization energies from hydrogen to calcium [@kramida2024]. In each long row the climb is broken twice.
:::

::: law law:pul-trends (Size and price in the table) {lean="none: an empirical law with exceptions" evidence=lab:pul-saw}
Along a row, from left to right, atoms of the main groups get smaller, and their first ionization energy rises. Down a column they get larger, and the energy falls. There are exceptions to both, and they have reasons.
:::

Both halves follow from what is left of the pull. Along a row $Z_\mathrm{eff}$ grows by about 0.65 at each step, so the electron sits closer and is held better. Down a column $Z_\mathrm{eff}$ stays nearly the same, and the electron begins farther out. At the start of a new row the price falls all the way from a peak to a valley, from 21.6 eV in neon to 5.1 eV in sodium.

Now for the steps down. A rule with exceptions is a weak rule, unless you can say where the exceptions must be.

## Boron: a room higher up {#sec:pul-boron}

Boron has one proton more than beryllium, but its electron costs 1.0 eV *less*. Did the pull get weaker? You can check that, because light can also take an electron out of the 2s pair. In beryllium this costs 9.3 eV. In boron it costs 12.9 eV [@kramida2024]. So the pull did grow, and the old electrons feel it.

But the new electron is not with them. The room 2s is full, and the fifth electron has to go to 2p. @sec:pul-penetration explains why 2p lies higher: an electron in 2p hardly ever gets inside the inner shell, and the 2s pair hides a part of the nucleus from it too. The rise from 2s to 2p costs more than the extra proton brings. @fig:pul-dip-boron shows both effects at once.

::: figure fig:pul-dip-boron {fig=p1-08-dip-boron width=0.85}
The outer electrons of beryllium and boron. The heights are to scale. The blue electron is the one that leaves.
:::

A row farther down it happens again. From magnesium to aluminium the 3s pair sinks from 7.6 to 10.6 eV, and the new electron in 3p costs only 6.0 eV.

## Oxygen: a room with a guest {#sec:pul-oxygen}

The second step needs another reason, since nitrogen and oxygen both lose an electron from 2p. Count the rooms. 2p has three, and @sec:per-one-each shows that three electrons take one each. The fourth electron of oxygen must move in with another. Two electrons in one room are close together, and their push makes it cheaper to take one of them away. The fourth electron also has the opposite spin. So it does not get the help that @sec:per-one-each describes, where electrons with equal spins keep out of each other's way.

Is this only a story told afterwards? If it is true, it says more than "oxygen is low". Fluorine and neon have pairs in 2p as well. So all three should be too low, and not oxygen by itself. @fig:pul-dip-oxygen puts it to the test. From boron to nitrogen the price climbs by 3.1 eV at each step. Draw this line on, and look where the next three fall.

::: figure fig:pul-dip-oxygen {fig=p1-08-dip-oxygen width=1}
Left: the three rooms of 2p, drawn as boxes. Right: the first ionization energies from boron to neon. The dashed line goes on with the steps from boron to nitrogen.
:::

Oxygen lies 4.0 eV below the line, fluorine 3.3 eV and neon 2.3 eV. The row has two climbs, one for the three electrons without a partner and one for the three with a partner. The second starts lower.

::: misconception mis:pul-half-full (A half-filled shell is specially stable)
*"Nitrogen holds its electron so well because its 2p shell is half full, and half-full shells are stable."* About one in five of the 979 students in Singapore gave this reason for phosphorus and sulfur [@taber2007], and you may meet it in books too.

Look at @fig:pul-dip-oxygen again. If nitrogen were a special case, it would stand above its neighbours on *both* sides. It hardly stands above the line on its left. Draw this line through boron and carbon, and it foretells 14.2 eV for nitrogen. The measured price is 14.5 eV, only 0.3 eV more. On the other side, oxygen lies 4.0 eV *below* its line. So the third electron gains almost nothing extra, and the fourth one loses a lot. The change comes one step later, when the fourth finds no empty room. "Half full" tells you *where* the step will be. The reason for it is the push in a shared room, and @sec:pul-oxygen has the numbers.
:::

::: example ex:pul-dips (Two steps in one row, and two foretold)
In the units of most tables the four values of the second row are 899.5 kJ/mol for Be, 800.6 for B, 1402.3 for N and 1313.9 for O. The steps down are
$$ \qty{899.5}{} - \qty{800.6}{} = \qty{98.9}{kJ/mol} \quad\text{and}\quad \qty{1402.3}{} - \qty{1313.9}{} = \qty{88.4}{kJ/mol}. $$

Where are the steps in the third row? The first must come when 3p begins, from magnesium to aluminium. The second must come when 3p gets its fourth electron, from phosphorus to sulfur. The measured values agree: 737.7 falls to 577.5, and 1011.8 falls to 999.6.

The last step is small, only 12 kJ/mol. The rooms of 3p are larger than those of 2p, and two electrons in one of them disturb each other less.
:::

::: simulation sim:pul-shells (The row without its spins) {sim=shells}
The program puts electrons around a nucleus and lets their clouds settle, in the pull of the protons and in the push of all the clouds. It does this for the atom and then for the ion, and the difference in energy is the price. Nothing is fitted to the measured prices, and they come out right within 5 percent. In the program, too, electrons with equal spins keep out of each other's way. You can switch this off.

- Print the first prices from hydrogen to neon with `-first 10`. Boron and oxygen each lie below the element before them. Which of these two steps must go when the spins no longer count? Decide, and then add `-spin=false`.
- Go on to argon with `-first 18`. Do you find both steps that @ex:pul-dips foretells? The one from phosphorus to sulfur is about 1 percent of the price. Can this program decide it?
- Take all the electrons of sodium, one by one, with `-take 11`. Where does the price jump? Compare with @fig:pul-eleven-electrons.
:::

## Where the steps get lost {#sec:pul-lost-steps}

Follow this thought. In still larger atoms the push in a shared room should matter less and less. In the fourth row the step from arsenic to selenium has shrunk to 0.04 eV. In the fifth row it is gone, and tellurium costs 0.4 eV *more* than antimony. Then in the sixth row a step appears again, but one place too early, from lead to bismuth. There the nucleus has more than 80 protons, the inner electrons move at a good part of the speed of light, and the simple picture of three equal rooms no longer holds.

The fall down a column has gaps too. Gallium costs 6.00 eV and aluminium 5.99 eV. You met this pair in @sec:pul-gallium, and the reason is the same: ten protons came in, badly hidden by ten electrons in 3d. Thallium lies above indium and lead above tin, after the long detour of the sixth row. In the first three rows the trends hold, with the two steps where you expect them. For heavy atoms, look the number up.

## All the electrons of one atom {#sec:pul-ladder}

Why stop after one electron? The ion $\ce{Na+}$ has ten more, and each of them has a price. @fig:pul-eleven-electrons shows all eleven, down to the bare nucleus.

::: figure fig:pul-eleven-electrons {fig=p1-08-eleven-electrons width=1}
The price of each electron of sodium, taken one after the other [@kramida2024]. Each mark on the upright axis is ten times the one below.
:::

Each electron costs more than the last, since each leaves an ion with a larger charge behind. But look at the jumps. The second electron costs 47.3 eV, more than nine times the first. After the ninth there is another jump, of nearly five times. Between the jumps the climb is gentle. So the eleven electrons fall into groups of 1, 8 and 2, counted from outside. Those are the shells. You can read them from a list of energies without knowing anything about orbitals.

The last point is a test of another kind. When ten electrons are gone, one is left with 11 protons, and nobody hides anything. Here the formula of Chapter 5 must work: $13.606 \times 11^2 = 1646$ eV. The measured value is 1649 eV. The small rest comes from the great speed of this electron, which the formula does not know.

Take the electrons away yourself in @fig:pul-peel-an-atom. Guess before each step where the price will jump.

::: figure fig:pul-peel-an-atom {fig=p1-08-peel-an-atom width=1 interactive=peel-an-atom}
Magnesium loses three electrons. The third one comes from the shell below. The numbers in the discs count the electrons, and the discs are not to scale.
:::

For magnesium the jump comes after two. Two electrons together cost 22.7 eV, and the third one 80.1 eV more. This is why you will meet $\ce{Mg^2+}$ in salts and in sea water and never $\ce{Mg^3+}$. Nothing in the ion looks forward to a full shell. The next electron is too expensive for anything in chemistry to pay.

## Where the metals are {#sec:pul-metal-corner}

One more look at the whole table. @fig:pul-metal-corner colours the main groups by the price of the first electron, and a thick line marks the border of the metals.

::: figure fig:pul-metal-corner {fig=p1-08-metal-corner width=1}
The first ionization energy in the main groups, dark for high. The thick line is the border between the metals and the rest, as most tables draw it.
:::

The metals fill the low corner. With a limit of 8 eV you would sort these 42 elements nearly right. You would lose beryllium and polonium, and you would take in germanium. That is no accident. In a metal the outer electrons do not stay with one atom, and atoms with a low price can share them most easily. A single atom is not yet a metal, though, and this number says nothing about how the atoms sit together. Chapter 9 takes up the thread.

::: check chk:the-price-of-an-electron
1. Put in the order of the first ionization energy, from low to high: $\ce{Na}$, $\ce{Ne}$, $\ce{K}$, $\ce{Cl}$.
2. Boron has more protons than beryllium. Why is its first electron cheaper?
3. A friend says: "Oxygen gives an electron away easily, because it then gets a half-filled shell." What does the figure with the two climbs say?
4. The first five prices of an element are 11.3, 24.4, 47.9, 64.5 and 392 eV. In which group does it stand?
5. Why does the simple formula fail for the first electron of sodium and work for the last one?
:::
