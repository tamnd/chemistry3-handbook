---
title: Is There Time?
---

An acid constant is a promise about the end. It says how many molecules have lost the proton when everything has come to rest. It does not say when. For a bottle on a shelf this is no problem, because the bottle waits. An excited molecule does not wait.

## A proton against the clock {#sec:nap-clock}

You have the tools for this since Chapter 2. An excited acid has several ways out: it can shine, it can lose its energy as heat, and now it can lose its proton. Call the rate constant of this new way $k_\mathrm{PT}$, for proton transfer. The excited acid without the new way would have the lifetime $\tau_0$. Then the share that loses the proton is one rate constant divided by the sum (@eq:jab-shares):

$$ \Phi_\mathrm{PT} = \frac{k_\mathrm{PT}}{k_\mathrm{PT} + 1/\tau_0} = \frac{k_\mathrm{PT}\,\tau_0}{1 + k_\mathrm{PT}\,\tau_0} . $$ {#eq:nap-in-time}

The product $k_\mathrm{PT}\,\tau_0$ is a pure number. It says how often the proton would leave within one lifetime. With 1 the race ends even, one half to one half. With 10 it is ten to one.

::: figure fig:nap-clock {fig=p9-08-proton-against-the-clock width=1}
Pyranine in water after the photon. The stream of the protons is so wide that hardly anything is left for the glow of the acid. The widths are drawn for 90 ps and for a lifetime of 4 ns, which we have chosen as a usual value.
:::

::: example ex:nap-pyranine (The dye of the marker pen)
*The question.* In water the proton of an excited pyranine goes to the next water molecules within 90 ps [@sulzner2025]. Typical lifetimes of such dyes are some nanoseconds, so take $\tau_0$ = 4 ns. Which share loses the proton before the light comes?

*Guess first.* 4 ns is some forty times as long as 90 ps. So nearly all.

*Work.* $k_\mathrm{PT} = 1/(90 \times 10^{-12}\ \mathrm{s}) = 1.1 \times 10^{10}\ \mathrm{s^{-1}}$. The product with 4 ns is 44, and the share is $44/45$ = 0.98.

*Look back.* We have treated the loss as a way of no return. In truth some protons come back to their molecule before they get away, and the glow of the acid has a weak, long tail [@sulzner2025]. The estimate says "nearly all", not "98.0 %".
:::

Now take out what you wrote at the beginning. At pH 5 the dark molecules are acids, 99.4 % of them. So *the acid takes the photons*. And 98 of 100 excited acids lose the proton before they can shine. So *the base shines*. This is what people see: in water of any pH between 4 and 10 pyranine has one single band, at 510 nm, and it belongs to the base [@hurley2021]. Between 4 and 6 there is hardly any base in the glass before the light comes.

If you wrote "the acid takes the light and the base shines", you have seen what this chapter is about.

## The same acid in another liquid {#sec:nap-five-liquids}

In another laboratory pyranine was dissolved in ethanol and not in water. The excited molecule is the same kind of molecule. The light is the same. But here the glow comes at 418 nm, and it is the glow of the *acid* [@hurley2021]. Ethanol is a poorer taker of protons than water, and the proton does not get away in time.

How large can the difference be? Chemists have made relatives of pyranine that are much stronger. One of them, which the literature calls B, has p$K_\mathrm{a}^*$ = −3.9. In light it is about as eager as a strong mineral acid. For B the rate constants are known in five liquids [@sulzner2025].

| Liquid | $k_\mathrm{PT}$, s⁻¹ | mean time for the loss | share in time, for 4 ns |
| --- | --- | --- | --- |
| water | 3 × 10¹¹ | 3.3 ps | 0.999 |
| methanol | 8 × 10⁹ | 125 ps | 0.97 |
| ethanol | 5 × 10⁹ | 200 ps | 0.95 |
| DMSO | 1.25 × 10⁹ | 800 ps | 0.83 |
| acetone | 0.25 × 10⁹ | 4 ns | 0.50 |

The first two columns with numbers are the published values. The last one is our computation with one lifetime for all five liquids, and in truth each liquid has its own.

::: figure fig:nap-too-late {fig=p9-08-right-but-too-late width=1}
The share that loses its proton in time, against the rate constant, for a lifetime of 4 ns. The dots stand at the measured rate constants of the photoacid B in five liquids. The curve is @eq:nap-in-time.
:::

In water one lifetime is long enough for a thousand losses. In acetone it is long enough for one. A weaker photoacid in the same acetone would have to lose this race, however good its square of energies looks.

::: misconception mis:nap-can-does (What can happen by energy does happen)
*Why people think so.* With substances on a shelf one can often wait, and then the energies decide.

*What is wrong* (@sec:nap-five-liquids). The square says where the proton would be in the end. The lifetime says when the end is. A reaction that is right by energy and comes too late does not take place.

*A test.* The same excited pyranine shines as a base in water and as an acid in alcohol. If only the energy of the molecule itself counted, a poorer liquid could not turn its colour back.
:::

## Two questions, in this order {#sec:nap-two-questions}

From here on you have a routine for every reaction of an excited molecule. Ask first: *can it, by energy?* The square answers this. Ask second: *is there time?* The product of a rate constant and a lifetime answers this. Two times yes means that it will be seen.

The second question has three handles. You can make the step quicker, with a better partner. You can bring the partner nearer or take more of it. Or you can take a molecule that lives longer. The third handle is the reason why chemists love a salt that you will meet in the fifth section.

And what becomes of the proton? When the light has come out, the molecule is a dark base in water of pH 5, and this is not its favourite form. It takes a proton back. A flash can thus throw many protons into water at once and let them return, and biochemists use pyranine to make such a jump of the pH and to watch what the protons do [@hurley2021].

::: check chk:nap-enough-time
In @fig:nap-check-time the curve is drawn for an excited acid with a lifetime of 10 ns. P, Q and R are three liquids.

1. In which liquid is the race even? Read $k_\mathrm{PT}$ there and compare it with the lifetime.
2. In liquid R the step is a hundred times quicker than in Q. How large is the share?
3. Somebody finds a second molecule with the same three rate constants and a lifetime of 1 ns. What are its three shares?
:::

::: figure fig:nap-check-time {fig=p9-08-check-enough-time width=1}
For @chk:nap-enough-time. An invented acid with a lifetime of 10 ns.
:::
