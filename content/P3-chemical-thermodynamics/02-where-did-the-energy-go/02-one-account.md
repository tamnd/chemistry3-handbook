---
title: One account
---

The water in the two cups has something that both ways have raised by the same amount. We call it the internal energy, and we treat it like the money in an account. An account has a balance, and payments come in and go out. After a payment has arrived, nobody can point at a coin in the balance and say: this one came by cheque.

## The first law {#sec:acc-first-law}

::: definition def:acc-internal-energy (Internal energy) {lean="none: a definition, with nothing to prove"}
The **internal energy** $U$ of a system is all the energy that is inside its border: the motion of its particles, their pull and push on each other, and the energy inside each particle. It does not include the motion of the whole system through the room or its height above the floor. The unit is the joule.
:::

::: law law:acc-first-law (First law of thermodynamics) {lean="none: a law of nature; no logic can show that nature must obey it"}
The internal energy is a state function. In a closed system it changes only by what crosses the border, as heat $q$ or as work $w$:
$$ \Delta U = q + w. $$ {#eq:acc-first-law}
Here $q$ is positive when heat enters the system, and $w$ is positive when work is done on it.
:::

P2 used this equation for a cup of tea (@eq:hea-first-law). Now read it with fresh eyes, because it says two things. The second sentence is the account: nothing gets lost, and nothing comes from nowhere. The first sentence is the discovery of Joule. The balance belongs to the state. You may bring the water from 20 °C to 21 °C with a paddle, with a hot plate, or with half of each, and the sum $q + w$ is 1045 J each time (@fig:acc-two-doors). For a gas you have already seen it in numbers, in @ex:zer-two-ways-one-state: 748 J on both ways.

::: figure fig:acc-two-doors {fig=p3-02-one-stock-two-doors width=0.98}
A room with one stock and two doors. What is inside has no name of a door on it.
:::

What is the difference between the two doors? Heat goes through because of a difference in temperature. The particles at the border push each other without any order, and energy goes from the hotter side to the colder one. Work goes through when something is pushed in one direction: a piston, a paddle, a wire full of electrons. If you could look at the border with eyes that see single atoms, you would see disorder at one door and order at the other. Behind the door this difference is gone.

This law was not found by logic, and it could have been false. It rests on experience. In more than 170 years nobody has found an account of energy that did not close. Whenever one seemed open, somebody had forgotten a door.

::: remark rem:acc-only-changes (Only changes have numbers)
How much internal energy does a glass of water have? Nobody asks this, and no table answers it. The first law speaks only of changes, and so a zero may be put anywhere. Tables use this freedom, and in Chapter 3 you choose the zero yourself.
:::

## Signs for ten events {#sec:acc-ten-events}

A payment has a sign. In this book the sign looks from inside the system: what comes in is positive, and what goes out is negative. Heat and work follow the same rule. Old books of engineering count the work that a machine *gives* as positive and write $\Delta U = q - w$. The physics is the same. When you open another book, look for this line first.

The recipe has three steps. Draw the border. Look for each thing that crosses it. Write the signs. The table does it for ten events.

| The system | What happens | $q$ | $w$ | $\Delta U$ |
| -------------------------- | ---------------------------------- | ------ | ------ | ------ |
| water on a hot plate | it gets warmer | + | 0 | + |
| water in the pot of Joule | the paddle turns | 0 | + | + |
| a cup of tea | it cools on the table | − | 0 | − |
| gas behind a locked piston | a hot bath warms it | + | 0 | + |
| gas in a pump | it is pushed together fast | 0 | + | + |
| gas behind a piston | it grows fast and pushes the piston | 0 | − | − |
| an ice cube in a drink | it melts | + | $\approx 0$ | + |
| the battery of a torch | the lamp shines | − | − | − |
| a person on the stairs | the person climbs | − | − | − |
| a fridge that runs, with its motor | it keeps the milk cold | − | + | 0 |

Look at the last row. The fridge takes electric work out of the wall and gives heat to the kitchen, one joule for one joule. Its own balance does not change over an hour. It is a shop and not a savings bank.

The table has a trap in its first two rows. The plate brings *heat*, and nobody pushes. In the second row the water can get as warm, and $q$ is zero. So "it gets warmer" never tells you the door. Only the border does.

## Three accounts {#sec:acc-three-accounts}

**A battery.** In a torch the battery pushes electrons through the lamp. This is work, for the push has one direction. A new AA cell that gives 100 mA lasts for about 25 hours [@energizer2018]. With a mean voltage of 1.2 V the electric work is
$$ w = -\qty{1.2}{V} \times \qty{0.100}{A} \times \qty{90{,}000}{s} = \qty{-10{,}800}{J}. $$
The cell also gets a little warm. Suppose that 1.2 kJ leave it as heat. Then $\Delta U = -10.8 - 1.2 = \qty{-12.0}{kJ}$, as in @fig:acc-battery. The chemistry in the cell pays for both.

::: figure fig:acc-battery {fig=p3-02-battery-account width=0.96}
The account of an AA cell in a torch over 25 hours. The work is estimated from a graph of the maker, and the 1.2 kJ of heat are a guess.
:::

**A person.** Somebody of 60 kg climbs one floor, 3.0 m. To lift the body takes $60 \times 9.81 \times 3.0 = \qty{1.77}{kJ}$. But muscles are not perfect, and we assume that a quarter of what they use goes into the lifting. Then the account of the body loses 7.1 kJ, and 5.3 kJ of it leave as heat. That is why you open your jacket on the fourth floor (@fig:acc-body). A person also breathes and eats, so the system is open. For one minute on the stairs we may forget that. For a day we may not.

::: figure fig:acc-body {fig=p3-02-body-account width=0.96}
One floor for a person of 60 kg. The height is counted as work on the surroundings. That a quarter goes into lifting is an assumption.
:::

**A fan.** A fan runs in a closed room in summer. Does it cool the room? Draw two borders (@fig:acc-fan). Around the fan: electric work comes in, and moving air and a warm motor take it out again. Around the whole room: only the electric work crosses, and nothing leaves. So the air of the room gets *warmer*, by all the electric energy that the fan takes. The fan is good for people, because moving air takes heat from the skin faster. It is no good for an empty room.

::: figure fig:acc-fan {fig=p3-02-same-event-two-borders width=1}
One event and two borders. A fan of 40 W takes 144 kJ in one hour. The account of the fan is balanced after a short while, and the account of the room is not.
:::

Most quarrels about energy end when both sides draw their border.

## How large is a joule? {#sec:acc-how-large}

The same unit now measures sugar, batteries, hot water and climbing. That is the gift of Joule to everybody who compares. @fig:acc-one-spoon has some amounts of energy on one scale.

::: figure fig:acc-one-spoon {fig=p3-02-energy-of-one-spoon width=0.98}
Five amounts of energy on a logarithmic scale. Each step to the right is a factor of ten. The sugar is burnt or eaten [@nistsucrose2026], and the cell is the one of @fig:acc-battery.
:::

A spoon of sugar, 4 g, gives 66 kJ when it reacts with oxygen. This would lift a person of 60 kg by 112 m if all of it became work, and by 28 m if a quarter does. A book that you lift onto a shelf costs ten joules. A small spoon of hot water, 5 g, that cools by 40 °C gives eighty times as much. Chemistry and warmth are large sums, and lifting is a small one. So it is no wonder that people needed until the 1840s to see that all three can be counted in one unit.

::: check chk:one-account
1. A gas takes in 500 J of heat and pushes its piston with 200 J of work. Find $q$, $w$ and $\Delta U$.
2. A second gas has $\Delta U = \qty{+300}{J}$ as well. May you conclude that it took in 500 J of heat?
3. Which door was used in each row of the table below, and with which sign?
4. A thermos bottle with cold tea is shaken hard for a while. Give the signs of $q$, $w$ and $\Delta U$.
5. "The fridge makes cold." Rewrite this sentence so that the account is right.
6. A phone is charged, and it gets warm. Which signs do $w$ and $q$ have for the phone, and which of the two is larger?
:::

| For question 3: the system | What happens |
| ---------------------------- | ---------------------------------------- |
| a nail | somebody hits it with a hammer, and it gets warm |
| a frozen pea | it thaws in the hand |
| air in a balloon | the balloon lies in the sun and grows |
| sugar and oxygen in a closed steel vessel of a laboratory, with water around it | the sugar burns, and the water gets warm |

The account is open, and all payments have a sign. Up to now the work was done by paddles and wires. In chemistry it is most often done by a gas that grows or shrinks. How much is that?
