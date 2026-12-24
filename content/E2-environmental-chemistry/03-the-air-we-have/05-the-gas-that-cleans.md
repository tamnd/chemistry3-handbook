---
title: The Gas That Cleans
---

## One hydrogen atom missing {#sec:atm-one-missing}

Something takes the methane out of the air, half a billion tonnes in a year, and there is no flame. Who does it?

It is not the oxygen. In the cold of the air an oxygen molecule and a methane molecule can meet as often as they like, and nothing comes of it. The hill between them is too high (@sec:fas-energy-profile). The work is done by a much smaller piece, a water molecule that has lost one of its two hydrogen atoms. It has the formula OH, and it is called *hydroxyl*.

Count its electrons. Oxygen brings eight and hydrogen one, so there are nine. Nine cannot all be in pairs. One is left over, and a particle with a lone electron like this is a [[radical>]] (@def:rad-radical). @fig:atm-oh-model puts it beside a molecule of water.

::: figure fig:atm-oh-model {fig=e2-03-oh-model width=1}
Left a molecule of water, right the radical OH. The dot marks the electron that has no partner. Oxygen is red and hydrogen is white. A model: the sizes are to scale, and the colours are a custom.
:::

A radical takes what is missing. When OH meets methane, it pulls a hydrogen atom away, and it is water again:

$$ \ce{CH4 + ^{.}OH -> ^{.}CH3 + H2O}. $$ {#eq:atm-oh-methane}

The bond that forms in the water is stronger than the bond that breaks in the methane, so the step runs downhill, and the hill before it is low. Now the lone electron sits on the carbon (@fig:atm-oh-takes). The rest of the methane, $\ce{CH3}$, is itself a radical. Oxygen joins it at once, and after some more steps it is carbon monoxide and at last carbon dioxide. The sum of all the steps is the equation of the flame. Only the flame is missing.

::: figure fig:atm-oh-takes {fig=e2-03-oh-takes-a-hydrogen width=1}
OH and methane meet. The half arrows follow single electrons: one from OH and one from the C−H bond make the new bond, and the other electron of the C−H bond stays on the carbon. A mechanism, drawn flat.
:::

It does the same with nearly every molecule that has a hydrogen atom to give: with the vapours of petrol and of forests, with ammonia, and with the vapour of most solvents. To carbon monoxide, which has no hydrogen, it gives its oxygen. After this most of them dissolve better, and the rain takes them. That is why it is often called the cleaner of the air.

*Is it a good molecule?* No, and it is not a bad one. It turns sulfur dioxide into acid, and in the light over a city it helps to make smog. Chapter 5 is about that. It takes hydrogen, from everybody.

## Made of light and water {#sec:atm-oh-source}

Where does OH come from? It is a tub again, so look for the tap. The tap has two steps [@naik2013].

1. Ultraviolet light hits a molecule of ozone and breaks off an oxygen atom that has extra energy: $\ce{O3 ->[\text{light}] O^* + O2}$.
2. If this atom meets a molecule of water before it has lost its extra energy, two radicals come out: $\ce{O^* + H2O -> 2 ^{.}OH}$.

So it needs sun, a little ozone and moist air. That is why there is most of it in the warm and wet air of the tropics, and hardly any at night. F5 follows it through a day with a program (@sec:mny-air-day).

The drain is wide open, because OH reacts with so much. In less than a second it is gone [@stevenson2020]. Often it comes back after a detour: with carbon monoxide it becomes $\ce{HO2}$, and nitrogen monoxide turns that into OH again. E5 has the whole wheel.

How much is there? Sixteen models of the air that were compared for the year 2000 give a mean of $11.1\times 10^5$ in each cubic centimetre, with a scatter of $1.6\times 10^5$ between the models [@naik2013]. That is a million of them in a sugar cube of air. It sounds like many. But the same cube at the ground has $2.5\times 10^{19}$ molecules of air. For one OH there are about twenty trillion others, $2\times 10^{13}$ (@fig:atm-so-few).

::: figure fig:atm-so-few {fig=e2-03-so-few width=1}
How rare is one in twenty trillion? Each of the first steps is a thousand times as many molecules, and the last one is twenty times as many. In a cube with an edge of 100 molecules you find 9300 of argon and about two of methane. To find one OH you need twenty million such cubes. Computed.
:::

## Why so little is enough {#sec:atm-so-little}

Add up all the OH in the lower 12 km of the air, with one million in each cubic centimetre. It is about ten million moles, less than 200 tonnes. Five loaded lorries could carry it. And these 200 tonnes take away half a billion tonnes of methane in a year. How can that be?

You know the answer from the tub. A store tells you nothing about a flow. The 200 tonnes are what is there at one moment. They are used up in less than a second, and they are made again in less than a second. In a year the same small store is filled and emptied more than thirty million times.

The loss of another gas X is a reaction of second order. Its rate is $k[\mathrm{OH}][\mathrm{X}]$, and $k$ is a rate constant that is measured in the laboratory. The amount of OH stays about the same from year to year, so $k[\mathrm{OH}]$ is one fixed number. It is the share of X that leaves in each second. With the rule $\tau = 1/k$ of Chapter 1 (@eq:wdg-tau-k) you get

$$ \tau = \frac{1}{k\,[\mathrm{OH}]}. $$ {#eq:atm-lifetime}

Look at what is *not* in it. The amount of X is not there. A molecule of ammonia does not wait for its turn in a line. It is hit by an OH after some time, whether there are many others or few.

::: example ex:atm-ammonia (How long does ammonia last?)
Ammonia comes from stables and fields. Its rate constant with OH is $1.6\times 10^{-13}$ cm³ per molecule and second at 25 °C [@atkinson2004]. Take a round $10^6$ radicals in 1 cm³. How long would it last if OH were its only end?

A guess first: methane lasts about nine years. Ammonia reacts 25 times as fast, so it must be some months.

The sum: $k[\mathrm{OH}] = 1.6\times 10^{-13} \times 10^6 = 1.6\times 10^{-7}$ per second. Its inverse is $6.3\times 10^{6}$ s, and that is 72 days.

*What this means:* With OH as the only way out it would take ten weeks. But ammonia dissolves in rain and in the wet soil, and that takes days (@sec:mvl-cloud). The rates add up, and the fastest one wins. For ammonia OH is the slow way out. For methane it is nearly the only one.
:::

## A clock for each gas {#sec:atm-clock}

With one number from the laboratory you can now say how long a gas lasts, before anybody has measured it in the air. @fig:atm-lifetimes does it for seven gases.

::: figure fig:atm-lifetimes {fig=e2-03-lifetimes-against-oh width=1}
How long a gas lasts if OH is its only end, against its rate constant at 25 °C. Both scales go by powers of ten. The dots stand at rate constants that were measured and judged [@atkinson2004; @atkinson2006], and their height is computed for $10^6$ radicals in 1 cm³. The open ring is the time for methane from sixteen models that know how cold each place is [@naik2013].
:::

Look at the two marks for methane. The line gives 5 years. The models give 9.7 years, with a scatter of 1.5 between them. Why? The line takes the rate constant at 25 °C, and most of the air is far colder. In the cold this reaction is slower (@law:fas-arrhenius). For methane that makes a factor of two. So use @eq:atm-lifetime for the power of ten, and leave the second digit to the models.

*A time is also a distance.* Formaldehyde lasts for about a day, so you find it near its source. Carbon monoxide lasts for two months, so the smoke of a great fire goes round the earth. Methane is everywhere.

*And who escapes?* The gases that have nothing to give. Carbon dioxide has all the oxygen that it can take. A CFC has no hydrogen atom at all, and that is what made it so safe in a kitchen. OH passes it by, and rain does not take it. So it stays until it gets above the tropopause, into the hard light. What it does there is the story of the next chapter.

::: check chk:atm-clock
1. Which of these can lose a hydrogen atom to OH: methane, $\ce{CCl3F}$, ethanol, nitrogen?
2. A new solvent has $k = 1\times 10^{-12}$ cm³ per molecule and second. How many days does it last? How far does a wind of 5 m/s carry it in this time?
3. A second one is a hundred times slower. Its maker says: "It is less reactive, so it is safer for the air." What do you ask?
:::
