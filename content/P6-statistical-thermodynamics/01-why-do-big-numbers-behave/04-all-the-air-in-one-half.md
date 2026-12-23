---
title: All the air in one half
---

You sit in a room. Can all the air go to the other half? F1 has counted this for you (@sec:cha-half-empty). Each molecule is in your half with the chance ½, so $N$ of them are all gone with the chance $(\tfrac12)^N$. We ask for something that you can feel: how long would you have to wait?

::: example ex:thr-hundred-atoms (Waiting for an empty half)
Let 100 atoms fly in a box, and look at them ten thousand million times each second. All 100 are in the left half in one of $2^{100} = 1.27\times10^{30}$ looks. So you wait
$$ \frac{1.27\times10^{30}}{10^{10}\ \mathrm{1/s}} = \qty{1.27e20}{s}, $$
which is about 4 million million years. If you are content with either half, the wait is half as long.

*Look back.* Is this number of looks fair? An atom of argon at 25 °C has a mean speed of about 400 m/s. It needs a quarter of a thousandth of a second for 10 cm. So in a real box the picture changes much more slowly, and the true wait is longer.
:::

::: figure fig:thr-waiting-time {fig=p6-01-waiting-time width=1}
The mean time until all atoms are in the left half, with ten thousand million looks each second. Each new atom doubles it.
:::

Follow the line in @fig:thr-waiting-time. With 30 atoms you wait a tenth of a second. With 40 you wait two minutes, with 50 a day and a half, and with 60 almost four years. Somewhere on this line, between a wait that you can sit through and one that nobody will ever see, the word "never" is born. No law forbids the empty half. There are too few ways to it.

## Twice the room, three times the room {#sec:thr-more-room}

Now turn the question round. A gas stands in one part of a vessel, and you take the wall away. How many more ways does it have?

Cut the room into small cells of one size, so small that there are far more cells than atoms. An atom can be in any cell. If the volume grows from $V_1$ to $V_2$, the number of cells grows by $V_2/V_1$. This is the factor for *one* atom. For $N$ atoms that do not know of each other the factors multiply.

::: figure fig:thr-expansion-by-count {fig=p6-01-expansion-by-count width=1}
One, two and three atoms get twice the room. Each atom has two places for each one that it had before, so the ways grow by 2, 4 and 8.
:::

::: law law:thr-expansion (More room, more ways) {lean="none: it follows from the count of cells and the assumption that atoms do not feel each other"}
An ideal gas with $n$ moles goes from the volume $V_1$ to $V_2$, and its temperature is the same at the end. Then
$$ \frac{W_2}{W_1} = \left(\frac{V_2}{V_1}\right)^{N}, \qquad \Delta S = nR\ln\frac{V_2}{V_1}. $$ {#eq:thr-expansion}
:::

The second equation follows from the first. Take $k$ times the logarithm, and use $Nk = nR$. The size of the cells is gone, because it divided out. And the gas kept its temperature, so its energy is the same and the motion of the atoms has as many ways as before. Only the places count.

::: example ex:thr-double-the-room (One mole gets more room)
For one mole and twice the room
$$ R\ln2 = \qty{5.76}{J/(K mol)}, $$
as in P2 (@ex:why-two-flasks). For three times the room it is $R\ln3 = \qty{9.13}{J/(K mol)}$. And for half as much again it is $R\ln1.5 = \qty{3.37}{J/(K mol)}$.
:::

In P3 you got the same formula without a single atom. You let the gas push a piston very slowly, you added up the heat, and you divided by the temperature (@eq:one-gas-entropy). @fig:thr-same-as-in-p3 puts the two roads side by side. They share no step. One road used a thermometer, the other one used cells and a coin. That they end at the same number is the first reason to believe in this volume.

::: figure fig:thr-same-as-in-p3 {fig=p6-01-same-as-in-p3 width=1}
One mole of an ideal gas gets twice the room. Left: the entropy from heat and temperature, as in P3. Right: the entropy from the number of ways.
:::

## A wall that slides {#sec:thr-wall-that-slides}

So far we took walls away. Let us now leave one in, and let it move.

A long tube is closed at both ends. A wall that slides without friction cuts it into two parts. There are 30 atoms on the left and 10 on the right, all at one temperature. Where will the wall stand?

From P3 you expect: where the pressures are equal. But we want no pressure here. We only want to count. Let the tube have the length $L$ and the wall stand at $x$. The left atoms have a room in proportion to $x$, and the right atoms one in proportion to $L-x$. So
$$ W(x) \propto x^{30}\,(L-x)^{10}. $$ {#eq:thr-wall}

If the wall is far to the left, the 30 atoms have hardly any room, and the first factor is tiny. If it is far to the right, the second one is. The largest product lies between them.

::: derivation der:thr-equal-pressure (Equal pressure is a count) {lean="none: a maximum of a product, done with one derivative"}
1. Let $N_1$ atoms be on the left and $N_2$ on the right. The logarithm of the ways is
$$ \ln W = N_1\ln x + N_2\ln(L-x) + \text{constant}. $$
2. At the largest value the slope is zero:
$$ \frac{N_1}{x} - \frac{N_2}{L-x} = 0. $$
3. So $N_1/x = N_2/(L-x)$. Both sides have the same number of atoms in each centimetre of tube, and in each cubic centimetre.
4. For an ideal gas at one temperature this is what "the same pressure" means.
:::

::: figure fig:thr-wall-that-slides {fig=p6-01-wall-that-slides width=1 interactive=wall-that-slides}
A tube with 30 atoms on the left of a sliding wall and 10 on the right. Curve: the number of ways for each place of the wall, compared with the best place. In the moving figure you choose the atoms.
:::

With 30 and 10 atoms the wall stands at three quarters of the tube, as @fig:thr-wall-that-slides shows. But it does not stand still. With 40 atoms the hill is wide, and the wall wanders by a few parts in a hundred to each side. Put 400 or 4000 atoms in the moving figure and the hill gets narrow. The wall of a real gas pump has $10^{22}$ atoms on each side. It stands.

No atom knew the pressure on the other side, and nothing "wanted" to be equal. The wall was pushed at random from both sides, and it ended where most ways are.

Two gases that touch a wall need the same slope of $\ln W$ with the volume. So this slope must have to do with the pressure. P3 tells how. At a constant temperature the pressure is minus the slope of $A = U - TS$ with the volume (@eq:gib-slopes). The energy $U$ of an ideal gas does not change with the volume. What stays is $T$ times the slope of $S$:
$$ p = T\left(\frac{\partial S}{\partial V}\right)_T = kT\,\frac{\partial\ln W}{\partial V} = \frac{NkT}{V}. $$ {#eq:thr-gas-law}

Read the end of the line again: it is $pV = NkT$, the gas law. We put in that each atom has room in proportion to $V$. We never said how hard an atom hits the wall. You have known this law since school, and here it is a statement about counting places.

::: check chk:thr-three-parts
A gas stands in the first of three equal parts of a vessel, as in @fig:thr-check-three-parts. Somebody takes away both walls. By which factor do the ways of two atoms grow? By how much does the entropy of one mole grow? And what if only the first wall is taken away?
:::

::: figure fig:thr-check-three-parts {fig=p6-01-check-three-parts width=1}
A vessel with three equal parts. The gas is in the first one.
:::

::: answer chk:thr-three-parts
Each atom gets three places for one, so two atoms have $3^2 = 9$ times as many ways. One mole gains $R\ln3 = 9.13$ J/(K mol). With only the first wall gone it gains $R\ln2 = 5.76$ J/(K mol). When the second wall goes later, the room grows by half as much again, and $R\ln\tfrac32 = 3.37$ is added. The sum is 9.13 again. The entropy does not remember in how many steps you did it.
:::
