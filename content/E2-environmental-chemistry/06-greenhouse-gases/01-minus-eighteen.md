---
title: Minus Eighteen
---

## A disc catches, a ball sends {#sec:ghg-bare}

Nothing touches the earth. Around it is empty space, and through empty space no heat can flow as it flows from a stove into a pot. There is one way in and one way out, and that is light.

The light in comes from the sun. Satellites measure it above the air: through each square metre that faces the sun go 1361 W [@nasaearth2024]. That is a hot plate of the kitchen on each square metre. The number is called the *solar constant*, and we write it $S_0$.

But the earth is no plate that faces the sun. It is a ball that turns. Look at the shadow that it would throw on a wall behind it: a round disc. As much light as fits through this disc, and no more, falls on the earth. And this light is spread over the skin of a whole ball. A ball has four times the area of its disc, $4\pi R^2$ against $\pi R^2$. So the mean over day and night, poles and tropics, is a quarter, 340 W for each square metre of ground (@fig:ghg-quarter).

::: figure fig:ghg-quarter {fig=e2-06-quarter-of-the-sun width=1}
The earth catches the light of a disc and sends its own light from a whole ball. The ball has four times the area. The three numbers are watts for each square metre: what comes through the disc, what this is over the ball, and what is left when 29 percent goes back. A drawing, not to scale.
:::

Not all of it is kept. Clouds, snow, sand and the air throw a part straight back, as you see on each photo of the earth from space. This part is called the *albedo*, and we write it $a$. For the earth it was measured as 0.294 [@nasaearth2024]. So the earth takes in

$$ \frac{S_0(1 - a)}{4} = \frac{1361 \times \qty{0.706}{}}{4} = 240\ \mathrm{W/m^2}. $$

Now the way out. Each warm body sends light. You see it when iron glows red. You do not see it when the body is as warm as you are, because this light is infrared. A body that is black for this light sends the watts $\sigma T^4$ from each square metre. Here $T$ is its temperature in kelvin, and $\sigma$ is $5.67\times 10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}$. This is the law of Stefan and Boltzmann. Note the fourth power. A little warmer means much more light: 1 percent more in $T$ gives 4 percent more in watts.

::: law law:ghg-balance (The balance of a planet) {evidence=lab:ghg-ice-and-forcing lean="none: conservation of energy, stated for a planet that neither warms nor cools"}
When a planet neither warms nor cools, it sends out as much as it takes in:
$$ \frac{S_0(1 - a)}{4} = \sigma T^4 . $$ {#eq:ghg-balance}
$S_0$ is the light of the sun through a square metre that faces it, and $a$ is the share that is thrown back. $T$ is the temperature of the *light that leaves the planet*.
:::

This is the store of Chapter 1 once more (@law:wdg-store). The store is the heat of the earth. When more comes in than goes out, the earth gets warmer. Then it sends more, until both are equal again. Such a planet is a *steady* store. It stays, because as much comes as goes. It is not true that nothing happens, and it is no equilibrium.

::: example ex:ghg-bare-ball (How cold is a bare ball?)
What temperature does @eq:ghg-balance give for the earth? And how much does the ground send, at its measured mean of 288 K?

A guess first. The sun warms us, so perhaps a cool spring day, 10 °C?

The sum. The earth takes in 240 W/m². So
$$ T = \left(\frac{\qty{240.2}{}}{\qty{5.67e-8}{}}\right)^{1/4} = 255\ \mathrm{K}, $$
or −18 °C. The ground at 288 K sends $5.67\times 10^{-8} \times 288^4 = 390$ W/m².

*What this means:* a bare ball in our place is as cold as a freezer. The mean of the real ground is +15 °C, which is 33 degrees more. And the ground sends 150 W/m² more than the earth takes in. The earth is not cooling, so these 150 watts cannot leave.
:::

::: figure fig:ghg-two-temperatures {fig=e2-06-two-temperatures width=1}
Two temperatures of the same planet. A black ball that sends out what the earth takes in has 255 K. The mean at the ground was measured as 288 K. The first is calculated from two measured numbers, the solar constant and the albedo [@nasaearth2024].
:::

Two honest remarks. First, the bare ball of this sum still has our clouds, because we took 0.294. An earth without air would have no clouds and would be darker. With an albedo of 0.15, a number that we made up, it would take in 289 W/m² and have 267 K. That is still below the freezing point. Second, the mean over a whole earth hides much. A ball that does not turn, with one hot and one cold side, has another mean. The 33 degrees are a good round number for the size of the effect, and no law.

## What a gas can do that glass does not {#sec:ghg-name}

Where are the 150 watts? The light of the ground does not go straight out to space. Gases in the air take much of it. They warm the air around them, and the air sends light of its own, up and *down*. So the ground gets light from the sun and light from the air, and with both together it is warmer than with one.

::: definition def:ghg-greenhouse-effect (Greenhouse effect) {lean="none: a name for something that is measured"}
The **greenhouse effect** is this: some gases of the air let the light of the sun in, take a part of the infrared light that the ground sends, and send infrared light back down. The ground is warmer than it would be without them. Its size is the light that the ground sends minus the light that leaves the planet, for the earth about 150 W/m².
:::

A gas that takes infrared light is called a *greenhouse gas*. The name is old and not a good one. A glasshouse is warm for another reason. The sun warms the ground in it, the ground warms the air, and this warm air cannot rise and blow away, because a roof is there. Open a window, and the warmth is gone, although the glass still takes the infrared light. The air over the earth has no roof. It rises and mixes all day (@fig:ghg-glasshouse). What it holds back is light.

::: figure fig:ghg-glasshouse {fig=e2-06-glasshouse-is-another-thing width=1}
Two ways to stay warm. Left, a glasshouse: warm air rises, and the roof keeps it in. Right, the earth: the air rises freely, and gases take some of the infrared light and send a part of it back. A drawing, not to scale.
:::

How warm can this make a planet? Take the simplest case. One layer of gas lies over the ground. It lets all the light of the sun through, and it takes *all* of the infrared light. It is as warm on top as below, so it sends half up and half down. The half that goes up must be the 240 watts, or the planet would not be in balance. Then the ground gets 240 from the sun and 240 from the layer. It must send 480 W/m², and for this it needs 303 K. That is too warm for the earth, because our air does not take all of the infrared light, and because it also carries heat up by wind and rain. A problem at the end asks you to go through this step by step (@exr:ghg-one-layer).

So the effect is large, and it is good for us that it is there. Without it the sea would freeze. The question of this chapter is not whether the earth has a greenhouse effect. It is what happens to it when one of its gases gets more.

::: check chk:ghg-balance
@fig:ghg-check-balance shows two planets at the same distance from the same sun. A throws back 30 percent of the light, and B 60 percent. Neither has a gas that takes infrared light.

1. Which one is colder at the ground?
2. B takes in 4/7 of what A takes in. Is its temperature also 4/7 of the one of A? Compute both.
3. B gets a greenhouse gas, and its white ground stays as it is. After some time it is in balance again. What has changed at the ground, and what has changed in the watts that leave the planet?
:::

::: figure fig:ghg-check-balance {fig=e2-06-check-balance width=1}
For @chk:ghg-balance. Two planets in the same light, one dark and one bright. The numbers are invented.
:::
