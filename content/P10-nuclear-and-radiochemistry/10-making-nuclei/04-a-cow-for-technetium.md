---
title: A Cow for Technetium
---

Hospitals say that they milk the box, and they call it a cow. The word is better than it looks. A cow is not a store of milk. She *makes* it, and in the evening there is new milk.

## One stays and one leaves {#sec:mkn-one-stays}

In the grey box sits a column of small grains of alumina, an oxide of aluminium. On the grains sits molybdenum-99. It has a half-life of 65.9 hours, and it turns into technetium by itself [@iaealivechart2026]:
$$ {}^{99}_{42}\mathrm{Mo} \to {}^{99\mathrm{m}}_{43}\mathrm{Tc} + \mathrm{e^-} + \bar\nu . $$ {#eq:mkn-molybdenum}
The mass number stays, and one proton more is there. Of 100 decays about 88 lead to this state of technetium, which the small m marks [@lnhb]. The others go past it.

Now think as a chemist. The molybdenum is not there as a metal. It is a molybdate ion, $\mathrm{MoO_4^{2-}}$: one metal, four oxygens, two charges. Its 76 electrons are held by 74 protons. Then a neutron in the nucleus becomes a proton, and the beta particle flies off, far away from the ion. The four oxygens are still there, and so are the 76 electrons. But now there are 75 protons. The ion has the charge $1-$:
$$ \mathrm{MoO_4^{2-}} \to \mathrm{TcO_4^{-}} + \mathrm{e^-} + \bar\nu . $$ {#eq:mkn-pertechnetate}
It is called pertechnetate, and it is a cousin of the violet permanganate.

The surface of the grains carries positive places. They hold an ion with two charges much better than an ion with one. So the mother stays, and the daughter has no strong hold on the alumina [@eanm2019]. A liquid that runs past takes the daughter along (@fig:mkn-charge). One decay in the nucleus has changed one charge, and one charge decides who leaves.

::: figure fig:mkn-charge {fig=p10-10-charge-holds-and-lets-go width=1 interactive=charge-holds-and-lets-go}
Two ions on a surface. The one with two charges is held. After its decay it has one charge, and it leaves with the stream. On the website you can go through it step by step. Schematic.
:::

::: definition def:mkn-generator (Radionuclide generator) {lean="none: a definition"}
A **radionuclide generator** holds a mother nuclide with a long half-life. Its daughter has a short one, and chemistry can take the daughter out again and again.
:::

Two things are needed for it. The daughter must be *another element*, or no chemistry could part the two. And the mother must live longer than the daughter, so that there is time for the road to the hospital. @fig:mkn-generator shows the idea as one picture, and @fig:mkn-three-views shows the same thing three times: what you see, what the ions do, and what the numbers do.

::: figure fig:mkn-generator {fig=p10-10-generator-cut-open width=1}
The principle of a generator. The mother is held on the column, the liquid brings the daughter out. Thick lead stands around it, because both send out gamma rays. A sketch of the idea, not to scale. Such a box is used by trained people in a hospital.
:::

::: figure fig:mkn-three-views {fig=p10-10-three-views-a-generator width=1}
One box, three views. Left the column. In the middle two ions on the surface of a grain. Right the activities of mother and daughter after a wash.
:::

::: remark rem:mkn-found (A box that you did not look for)
Sometimes a source is lost and lies among scrap metal. Anyone who finds a package or a metal box with the radiation sign does not touch it, goes away and calls the police or the authorities. That is the advice of the International Atomic Energy Agency [@iaeasealedsources2013].
:::

## How much is in the box? {#sec:mkn-in-the-box}

At eight o'clock a wash takes out all the technetium. What is there $t$ hours later?

Chapter 3 has done the work (@der:clk-daughter). A daughter that starts at zero follows @eq:clk-daughter. We only add that a share $f$ of the decays leads to it:
$$ \mathcal{A}_2(t) = f\,\mathcal{A}_1(0)\,\frac{\lambda_2}{\lambda_2 - \lambda_1}\left(\mathrm{e}^{-\lambda_1 t} - \mathrm{e}^{-\lambda_2 t}\right) . $$ {#eq:mkn-daughter}
Here 1 is the molybdenum and 2 the technetium-99m. With the half-lives 65.924 h and 6.0072 h we have $\lambda_1$ = 0.010514 and $\lambda_2$ = 0.115386 per hour, and $f$ = 0.876.

The first exponential is the mother that fades. The second one is the start, which is soon forgotten. The number in front is $0.876 \times 1.1003 = 0.9638$. So a day or two after a wash the daughter has 96 percent of the activity of its mother, and it falls with *her* half-life of 66 hours and not with its own of six.

When is there most? When as much comes as goes.

::: derivation der:mkn-top (The hour of the most) {lean="none: a maximum of two exponentials, found in F1"}
**What we want.** The time at which $\mathcal{A}_2$ is largest.

**Step 1. The slope is zero.** From @eq:mkn-daughter the slope is zero when
$$ \lambda_2\,\mathrm{e}^{-\lambda_2 t} = \lambda_1\,\mathrm{e}^{-\lambda_1 t} . $$

**Step 2. Bring the exponentials together.** Divide by $\lambda_1$ and by $\mathrm{e}^{-\lambda_2 t}$:
$$ \frac{\lambda_2}{\lambda_1} = \mathrm{e}^{(\lambda_2 - \lambda_1)t} . $$

**Step 3. Take the logarithm.**
$$ t_\mathrm{max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1} . $$ {#eq:mkn-top}

**What we took for granted.** The wash has left no technetium behind.

**Check.** The share $f$ and the amount of molybdenum have gone out. So the hour is the same for a full box and for an old one.
:::

::: example ex:mkn-twenty-three-hours (The top comes in time for breakfast)
*The question.* When is the top, and what is there after 6, 12, 24 and 48 hours?

*Guess first.* You wrote a guess at the start of the chapter. Take it out.

*Work.* The ratio of the constants is $0.115386/0.010514$ = 10.974, with the logarithm 2.3956. The difference is 0.104872 per hour. So
$$ t_\mathrm{max} = \frac{\qty{2.3956}{}}{\qty{0.104872}{}\ \mathrm{h^{-1}}} = \qty{22.8}{}\ \mathrm{h} . $$
With @eq:mkn-daughter the activity, as a share of the activity of the molybdenum at eight o'clock, is

| Hours after the wash | 3 | 6 | 12 | 22.8 | 24 | 48 | 72 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Molybdenum-99 | 0.97 | 0.94 | 0.88 | 0.79 | 0.78 | 0.60 | 0.47 |
| Technetium-99m | 0.25 | 0.42 | 0.61 | 0.69 | 0.69 | 0.58 | 0.45 |

*Look back.* The top is flat. Between 20 and 26 hours almost nothing changes, and a day has 24. Nobody planned this. It is a gift of two half-lives.
:::

::: figure fig:mkn-top {fig=p10-10-top-after-a-day width=1}
Mother and daughter after a wash. The top is at 22.8 h, and there the daughter has 87.6 percent of the activity that the mother has at the same moment. A model with @eq:mkn-daughter.
:::

A published guide for hospital staff says the same: the daughter is highest 23 hours after a wash, and one wash each day at a fixed time suits the box best [@eanm2019]. The label of one generator gives 95 percent of the maximum after 23 hours. F1 has looked at why this number differs a little from the model (@rem:req-label).

## Why Tuesday is not empty {#sec:mkn-why-tuesday}

Now the opening question can be answered. On Monday the wash took the technetium. It did not take the molybdenum. In the next 24 hours 22 percent of the molybdenum decayed, and most of these nuclei became technetium-99m. Many of those have decayed as well. What is left on Tuesday is 0.69 of what the molybdenum had on Monday at eight.

Each day is like the day before, with one difference. The mother has only 77.7 percent of what she had. So each morning gives 77.7 percent of the morning before (@fig:mkn-cow).

::: figure fig:mkn-cow {fig=p10-10-cow-of-each-morning width=1 interactive=cow-of-each-morning}
A week with a wash each morning at eight, from Monday to Saturday. The daughter falls to zero at each wash and climbs back. Its tops follow the mother down. On the website you can move the time between two washes. A model.
:::

::: example ex:mkn-friday (What is a week worth?)
*The question.* The molybdenum has the activity 1 on Monday at eight. What does the wash give on Tuesday and on Friday, and what has the mother left after a week?

*Guess first.* Is the box dead on Friday?

*Work.* Tuesday gives 0.688. Friday comes three days later, and each day brings the factor 0.777:
$$ \qty{0.688}{} \times \qty{0.777}{}^3 = \qty{0.323}{} . $$
After 168 hours the mother has $\mathrm{e}^{-0.010514 \times 168}$ = 0.171, or 17 percent.

*Look back.* On Friday the box still gives almost half of what it gave on Tuesday. After a week it is weak and not empty. It will never be empty on a certain day. It only becomes too weak for its work.
:::

And what about the weekend? If nobody washes from Friday to Monday, the technetium does not pile up. On Monday there is 0.165. With a wash on Saturday and on Sunday it would be 0.151. Three days of waiting bring hardly more than one.

::: misconception mis:mkn-a-store (A generator is a store of technetium)
*Why people think so.* It is a box, it is delivered, and something is taken out of it. This is how a bottle works.

*What is wrong* (@sec:mkn-why-tuesday). A store loses what you take, and it keeps what you leave. The generator does neither. What you take comes back within a day. What you leave decays (@fig:mkn-error-store).

*A test.* Ask what happens if nobody comes. A store is still full after a week. The generator has 17 percent of its mother, washed or not.
:::

::: figure fig:mkn-error-store {fig=p10-10-error-box-as-a-store width=1}
The wrong picture is crossed out: a pile that shrinks with each wash. The right one is a spring that becomes weaker by itself.
:::

::: check chk:mkn-when-to-milk
A hospital has work in the morning and work in the evening. @fig:mkn-check-milk shows two plans for one day: one wash after 24 hours, or a wash after 12 hours and another one after 24 hours.

1. Which plan brings more technetium-99m in all?
2. Which plan has more at eight o'clock in the morning?
3. Does the second plan wear out the molybdenum faster?
:::

::: figure fig:mkn-check-milk {fig=p10-10-check-when-to-milk width=1}
For @chk:mkn-when-to-milk. The filled dots mark the washes. A model with @eq:mkn-daughter.
:::

## Excited for six hours {#sec:mkn-excited}

What does the small m mean? Look at @fig:mkn-excited. When molybdenum-99 decays, the new nucleus is not at rest. Like an electron shell, a nucleus has steps of energy, and it comes down by sending out gamma rays. Most nuclei do so within about a billionth of a millisecond [@wikipedianuclearisomer2026]. Technetium-99 has one step, 143 keV above the ground, on which it stays for hours.

::: definition def:mkn-isomer (Nuclear isomer) {lean="none: a definition"}
A **nuclear isomer** is a nucleus that stays in an excited state for a time that can be measured. It has the same protons and the same neutrons as the ground state, and more energy. The letter m behind the mass number marks it.
:::

::: figure fig:mkn-excited {fig=p10-10-excited-for-six-hours width=1}
From molybdenum-99 to ruthenium-99. The beta decays lead mostly to the step at 142.7 keV. It lives for six hours. Then come a tiny step of 2.2 keV and one of 140.5 keV, the gamma ray that doctors use. The half-life of the ground state is 211,000 years. Values from [@iaealivechart2026].
:::

Why does it wait? A nucleus has a spin. On the high step it is 1/2, on the small step below it is 7/2, and in the ground state it is 9/2. A gamma ray must carry off the difference, and a large difference is hard to carry off. A tiny step in energy makes it harder still. So the way down is almost closed, and "almost" means six hours here. The chemist knows such a thing from light. A molecule that must turn a spin on its way down glows for seconds, and one that need not is dark in a billionth of a second.

*The word "isomer" was borrowed from chemistry.* Two chemical isomers have the same atoms in another order. Two nuclear isomers have the same particles in another state. Do not take the likeness too far. The two forms of technetium-99 have the *same* chemistry, for a shell of electrons does not notice what the nucleus does inside.

This has a consequence. A column cannot part technetium-99m from technetium-99. Of the technetium atoms that came into being since the last wash, 28 percent are still in the excited state after 24 hours, and 8 percent after 72 hours. The rest is technetium-99. It comes along with the liquid, and it takes the same places in each reaction. For an examination it matters little how strong it shines, for it hardly does. It matters how many places it takes.
