---
title: Why a battery grows old
---

The reaction of a lithium-ion cell can go back, and no part of it is used up. Yet the telephone of five years ago lasts for half a day. Volume E1 names the thief: a skin on the carbon that keeps lithium (@sec:led-skin). Now you can count what it steals, and you can say when it steals most.

## How much comes back? {#sec:pwr-comes-back}

::: definition def:pwr-return-of-charge (Return of charge) {lean="none: a definition, with nothing to prove"}
The return of charge of a cycle is the charge that comes out of a cell, divided by the charge that went in just before. Other books call it the [coulombic efficiency]{.idx}:
$$ r = \frac{Q_\text{out}}{Q_\text{in}}. $$ {#eq:pwr-return}
:::

It is a count of electrons, and it has nothing to do with volts. A cell can return 99.9 percent of its charge and still only 90 percent of its energy, because you pay more volts on the way in than you get on the way out.

The graphite of the last section returned 94.6 percent in its first cycle, and 99.3 to 99.4 percent in the next four (computed from [@flores2026]). In the first cycle most of the skin is built. The later loss looks small. But nobody uses a battery once.

::: example ex:pwr-thousand (A thousand small losses)
A cell returns the same share $r$ of its lithium in each cycle and gets no new lithium. How much is left after $n$ cycles?

*One after the other.* After the first cycle $r$ is left, after the second $r\times r$, and so $r^n$.

| $r$ | after 100 cycles | after 1000 cycles |
| --- | --- | --- |
| 0.99 | 0.37 | 0.00004 |
| 0.999 | 0.90 | 0.37 |
| 0.9999 | 0.99 | 0.90 |

*Backward.* A maker promises 80 percent after 1000 cycles. Then $r = 0.8^{1/1000} = 0.99978$. Only 22 electrons of 100,000 may go astray in each cycle.
:::

::: figure fig:pwr-power-of-a-thousand {fig=p7-13-power-of-a-thousand width=1}
What is left when the same share returns each time. Three lines for 0.99, 0.999 and 0.9999. The dashed line is a promise of 80 percent. Computed.
:::

Why did the graphite in the laboratory not die after a hundred cycles, with 99.3 percent? Its partner was a sheet of lithium metal, which has far more lithium than the graphite needs. The sheet paid each loss. A telephone has no such sheet. And one cycle in that laboratory took four days, so the skin had much time in each. Keep this in mind when somebody quotes a return of charge: ask how long a cycle took.

## The law of the skin {#sec:pwr-law-of-the-skin}

The skin lets ions through and holds electrons back (@fig:pwr-skin-on-graphite). It forms from the liquid at the charged graphite, where the potential is so low that the liquid takes electrons. Once it is there, it protects the liquid from the graphite. So it stops its own growth, nearly [@wikipediasei2026].

::: figure fig:pwr-skin-on-graphite {fig=p7-13-skin-on-graphite width=1}
The skin between graphite and liquid. Close to the carbon it holds salts such as $\ce{LiF}$ and $\ce{Li2CO3}$, and farther out there are larger molecules from the liquid. Lithium ions pass. The lithium in the skin has stopped to travel. Not to scale.
:::

*Nearly* can be put in numbers. Something must still cross the skin, an electron or a molecule of the liquid, or it would not grow at all. The thicker the skin, the longer the way. You know this pattern from the still liquid of @sec:way-one-shape: a way that grows by its own work gets longer with the square root of the time. So the lost charge should go as $\sqrt n$ when each cycle takes the same time.

Test it. A laboratory charged and emptied cells as big as a finger, again and again [@zhu2022]. One of them at 35 °C lost 198 mAh in its first hundred cycles. With a root law the second hundred should cost $198\,(\sqrt2 - 1) = 82\text{ mAh}$, the third 63 and the fourth 53. The cell lost 81, 61 and 53.

::: figure fig:pwr-ageing-curves {fig=p7-13-ageing-curves width=1}
Lost charge of three cells against the square root of the number of cycles. A straight line from the corner means the root law. The cells at 35 and 45 °C stay close to it, and the one at 25 °C bends away. One run of the 35 °C cell broke off, and we left it out. Computed from the data of Zhu and others, CC BY 4.0 [@zhu2022].
:::

Three forecasts from one number, and all three within 2 mAh. Be happy, and be careful. Up to 600 cycles all four cells at 35 °C lose a little faster than a root: the power is 0.57 to 0.61 and not 0.50. And the cells at 25 °C do not follow at all: one lost 159, 92, 101 and 158 mAh. Their loss gets *faster*. There a second thief works, the lithium metal of @sec:pwr-no-metal, and it does not stop itself (@sec:led-too-cold). A root law tells you about a skin. It is no promise for a battery.

## Fewer travellers or a longer way? {#sec:pwr-two-ways-to-age}

An old cell gives less for one of two reasons, and they look different.

- *Fewer travellers or rooms.* Some lithium is stuck, or some grains have lost their contact. Then the cell is empty sooner, even when you ask slowly.
- *A longer way.* The resistances have grown. Then the cell has its charge, and it only fails when you ask quickly.

A spectrum helps to tell them apart. A team charged and emptied small cells at 35 °C and took a spectrum again and again [@zhang2020]. @fig:pwr-spectrum-grows has one cell four times.

::: figure fig:pwr-spectrum-grows {fig=p7-13-spectrum-grows width=1}
The spectrum of one small cell in its life: number 1, 110, 219 and 327 of its list. The left end stays, and the arc grows. The numbers at the tops are frequencies. Data: Zhang and others, 2020, CC BY 4.0 [@zhang2020]; the choice of four cycles is ours.
:::

::: example ex:pwr-old-and-young (Reading an old spectrum)
The left end of the curve moves from 0.29 to 0.31 ohm. The arc grows from 0.42 to 0.98 ohm. The cell gives 90 mA. Its charge falls from 40.1 to 14.4 mAh. Is the arc the reason?

*Which part?* The liquid, the wall and the foils sit at the left end, and they have hardly changed. The borders sit in the arc, and it has more than doubled.

*How many volts?* The two ends together have grown by 0.58 ohm. At 90 mA that is $0.090\times0.58 = \qty{0.052}{V}$.

*Is it enough?* The voltage of this cell slopes. 52 mV less let it reach its lower limit somewhat sooner. But the cell lost nearly two thirds of its charge. So most of the loss is not in these ohms. *Fewer travellers or rooms* is the better guess, and the spectrum gives no proof of it. A part of the loss may only be slowness: in the same cycle 22.4 mAh went in at 45 mA, and 14.4 mAh came out at 90 mA.
:::

So the spectrum answers one question well and leaves the other one open. This is the lesson of @sec:imp-fit-is-no-photo again.

| What you see | Fewer travellers | A longer way |
| --- | --- | --- |
| charge with a tiny current | less | as before |
| charge with a large current | less | much less |
| voltage in the first second under a load | nearly as before | lower |
| arc of the spectrum | nearly as before | wider |
| warmer on a warm day? | no help | helps |

Table: Two ways to grow old. Real cells have both.

## The window {#sec:pwr-window}

A lithium-ion cell lives between two voltages, most often about 3 and 4.2 V. Its electronics cut it off outside them [@wikipedialithiumion2026]. What would happen beyond? You can now say why each border lies where it does (@fig:pwr-safe-window).

*Above.* The graphite is full, and new lithium lands on it as metal. The oxide has lost more lithium than it was made for. The parts of the cell begin to react with each other, and this gives heat. A warmer cell reacts faster, and so it can run away: the inside can stay above 500 °C, and the liquid burns [@wikipedialithiumion2026].

*Below.* The graphite is empty, and its potential climbs. An oxide of cobalt that gets more lithium than it has rooms turns into two other solids, and they do not go back [@wikipedialithiumion2026].

::: figure fig:pwr-safe-window {fig=p7-13-safe-window width=1}
The window of a lithium-ion cell with an oxide. In the middle ions commute. Above and below other reactions begin, and most of them have no way back. The borders are those of a common cell, and each maker sets his own.
:::

::: pitfall pit:pwr-window (The window is not yours to test)
The electronics in the case keep the cell in its window, and only they do. A lithium battery that is swollen, hot or damaged is not charged, pressed, pierced or opened any more [@usfabattery2026]. A swollen one that is cool lies away from everything that burns, and an adult asks the maker, the shop or the collection place how to bring it [@epabatteryfaq2026]. If it is hot, smells, hisses or smokes, everybody leaves, and somebody calls the emergency number. An old one goes to a collection place, with tape on its ends [@epabattery2026]. A swallowed button cell is an emergency at once, also without any sign [@poisoncontrolbattery2026].
:::

::: check chk:why-a-battery-grows-old
1. A cell returns 99.95 percent in each cycle. How much is left after 400 cycles?
2. A cell with the root law has lost 5 percent after 100 cycles. When has it lost 20 percent?
3. Your old telephone goes dark at 30 percent when you start a film, and lives on for an hour when you only read. Which way of ageing is that?
4. Two cells have the same count of cycles. One did them in half a year and the other one in five years. Which one do you expect to have the thicker skin?
:::
