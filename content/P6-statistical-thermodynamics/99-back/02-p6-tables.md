---
title: Tables
---

These are the formulas and the numbers that come back in more than one chapter. A formula of this subject is only as good as its condition, so read the last column first.

## The size of a warm push {#sec:p6-table-kt}

| Temperature | $kT$ for one mole | as a wave number | as a voltage | with a force |
| ----------- | -----------: | -----------: | -----------: | -----------: |
| 298.15 K | 2.479 kJ/mol | 207.2 cm⁻¹ | 25.7 mV | 4.116 pN nm |
| 300 K | 2.494 kJ/mol | 208.5 cm⁻¹ | 25.85 mV | 4.142 pN nm |

Table: The same energy in four coats. A wave number is turned into a temperature by 1.4388 K for each cm⁻¹.

## Five sums {#sec:p6-table-sums}

The lowest state has the energy zero, and $x$ is the step divided by $kT$. The heat capacity is the one of a single molecule at a fixed volume.

| Case | $q$ | Mean energy | Heat capacity | Read |
| ------------------ | ------------------------ | ---------------- | --------------------- | -------- |
| one state | $1$ | $0$ | $0$ | @sec:how-many-doors-are-open |
| two states, step $\varepsilon$ | $1+\mathrm{e}^{-x}$ | $\varepsilon/(\mathrm{e}^x+1)$ | $kx^2\mathrm{e}^x/(\mathrm{e}^x+1)^2$ | @sec:the-hump |
| ladder with equal steps | $1/(1-\mathrm{e}^{-x})$ | $\varepsilon/(\mathrm{e}^x-1)$ | $kx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @sec:a-molecule-that-shakes |
| turning pair, when hot | $T/(s\,\theta_\mathrm{r})$ | $kT$ | $k$ | @sec:a-molecule-that-turns |
| box of volume $V$ | $V/\Lambda^3$ | $\tfrac32kT$ | $\tfrac32k$ | @sec:the-thermal-wavelength |

## From the sum to a measured quantity {#sec:p6-table-roads}

| Quantity | From $Q$, always | Fixed places, $Q = q^N$ | Gas, $Q = q^N/N!$ |
| ---------------- | -------------------- | -------------------- | ------------------------- |
| energy $U$ above the lowest state | $kT^2\,\partial\ln Q/\partial T$ | $NkT^2\,\partial\ln q/\partial T$ | the same |
| Helmholtz energy $A$ | $-kT\ln Q$ | $-NkT\ln q$ | $-NkT\,(\ln(q/N)+1)$ |
| entropy $S$ | $U/T + k\ln Q$ | $U/T + Nk\ln q$ | $U/T + Nk\,(\ln(q/N)+1)$ |
| pressure $p$ | $kT\,\partial\ln Q/\partial V$ | | $NkT/V$ |

The two columns on the right need molecules that do not push each other. The first one does not.

## Formulas and when they hold {#sec:p6-table-laws}

The summaries of the chapters have more formulas than this table, and the meaning of each letter.

| Formula | Number | It holds when |
| -------------------------------- | -------------- | ------------------------------ |
| $W = \frac{N!}{n_1!\,n_2!\cdots}$ | @eq:thr-ways | the things are marked |
| $\sigma = \tfrac12\sqrt N$ | @eq:thr-width | two sides with equal chances, no thing knows another |
| $\frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}$ | @eq:thr-price | small gap, large $N$ |
| $\Delta S = nR\ln\frac{V_2}{V_1}$ | @eq:thr-expansion | ideal gas, equal temperature before and after |
| $p_i \propto W_\text{store}(E-\varepsilon_i)$ | @law:bol-store | always, for one state of a thing in a closed whole |
| $\frac{1}{kT} = \frac{\partial\ln W}{\partial U}$ | @eq:bol-temperature | fixed volume, a large body |
| $p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:bol-factor | large store at rest, single states |
| $\frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}$ | @eq:bol-ratio | the same; count each state of a level |
| $T = \frac{\varepsilon_j-\varepsilon_i}{k\ln(n_i/n_j)}$ | @eq:bol-read-t | a sample that has a temperature |
| $q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:prt-q | the energy belongs to one molecule |
| $p_i = g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}/q$ | @eq:prt-share | the same, at rest |
| $U = NkT^2\,(\partial\ln q/\partial T)_V$ | @eq:prt-energy | energy counted from the lowest level |
| $S = U/T + Nk\ln q$ | @eq:prt-entropy | molecules at fixed places |
| $A = -NkT\ln q$ | @eq:prt-helmholtz | molecules at fixed places |
| $Q = q^N$ | @law:prt-product | fixed places, no push between the molecules |
| $p = NkT\,(\partial\ln q/\partial V)_T$ | @eq:prt-pressure | no push between the molecules |
| $\Lambda = h/\sqrt{2\pi mkT}$ | @eq:mon-wavelength | always, as a definition |
| $q/N = kT/(p\Lambda^3)$ | @eq:mon-states-per-atom | the gas law holds |
| $Q = q^N/N!$ | @eq:mon-no-names | $q/N$ is large, and the atoms do not feel each other |
| $S_\mathrm{m} = R\,(\ln(kT/(p\Lambda^3)) + \tfrac52)$ | @eq:mon-sackur-tetrode | the same, for single atoms with one state besides the flight |
| $U = \tfrac32NkT$ | @eq:mon-energy | the same |
| $\theta_\mathrm{r} = hc\tilde B/k$, $\theta_\mathrm{v} = hc\tilde\nu/k$ | @eq:stp-theta | always, as a definition |
| $q = q_\mathrm{tr}\,q_\mathrm{rot}\,q_\mathrm{vib}\,q_\mathrm{el}$ | @eq:stp-product | the motions do not disturb each other |
| $q_\mathrm{rot} = T/(s\,\theta_\mathrm{r})$ | @eq:stp-rot-s | atoms on a line, and $T$ is at least $10\,\theta_\mathrm{r}$ |
| $q_\mathrm{vib} = 1/(1-\mathrm{e}^{-\theta_\mathrm{v}/T})$ | @eq:stp-vib | all steps are equal |
| $C_\mathrm{vib} = Rx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @eq:stp-vib-heat | the same |
| $q_\mathrm{rot} = (\sqrt\pi/s)\sqrt{T^3/(\theta_1\theta_2\theta_3)}$ | @eq:stp-water | atoms not on a line, $T$ is much larger than each $\theta$ |
| $q = q_\mathrm{even} + 3\,q_\mathrm{odd}$ | @eq:oph-full-sum | two protons, and each molecule can reach each state |
| $p_\mathrm{para} = q_\mathrm{even}/(q_\mathrm{even} + 3\,q_\mathrm{odd})$ | @eq:oph-share | $\ce{H2}$ that had time to follow |
| $C_\mathrm{rot} = \tfrac14C_\mathrm{para} + \tfrac34C_\mathrm{ortho}$ | @eq:oph-frozen | $\ce{H2}$ from the warm, cooled faster than it can change |
| $K = \prod_i\left(\frac{q_i^\circ}{N_\mathrm{A}}\right)^{\nu_i}\mathrm{e}^{-\Delta E_0/(RT)}$ | @eq:keq-ratio | ideal gases at equilibrium, each $q$ from its own floor |
| $K = \prod_i s_i^{-\nu_i}$ | @eq:keq-hot-limit | exchange of isotopes, $kT$ large against all steps |
| $\Delta H^\circ = \Delta E_0 + \sum_i\nu_i(U_i + RT)$ | @eq:keq-vant-hoff | ideal gases |
| $x = \sqrt{K/(K + 4p/p^\circ)}$ | @eq:keq-share-split | one molecule breaks into two equal parts, and no other gas is there: $p$ is the whole pressure |
| $C_V = 3R$ | @eq:qui-dulong-petit | one mole of atoms, all shakes awake |
| $C_V = 3R\,\frac{x^2\mathrm{e}^x}{(\mathrm{e}^x-1)^2}$, $x = \theta_\mathrm{E}/T$ | @eq:qui-einstein | one step for all; good above $\theta_\mathrm{E}/4$, wrong in the cold |
| $\theta_\mathrm{D} = \frac{hv_\mathrm{s}}{k}\left(\frac{3N}{4\pi V}\right)^{1/3}$ | @eq:qui-debye-temperature | the count for sound, stopped at $3N$ |
| $C_V = 1944\,(T/\theta_\mathrm{D})^3$ J/(K mol) | @eq:qui-t-cubed | $T$ below $\theta_\mathrm{D}/12$, within 1 % of the model |
| $W \approx (3/2)^N$ | @eq:lef-pauling | four lines at each point, two in and two out; an estimate, a little too low |
| $w = (4/3)^{3/2}$ | @eq:lef-lieb | a flat square sheet without end; exact |
| $S_0 = -Nk\left[x\ln x + (1-x)\ln(1-x)\right]$ | @eq:lef-two-ends | two ways for each place, set at random |
| $S_0 = k\ln W_0$ | @eq:lef-third-law | near 0 K, with $W_0$ ways that can no longer change |
| $B = \tfrac23\pi N_\mathrm{A}d^3$ | @eq:vir-hard-balls | hard balls, no pull |
| $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ | @eq:vir-f | always, as a definition |
| $B(T) = -2\pi N_\mathrm{A}\int f(r)\,r^2\,\mathrm{d}r$ | @eq:vir-b-of-t | round molecules, $\Lambda$ short |
| $B(T) = b\,[1 - (\lambda^3-1)(\mathrm{e}^{\varepsilon/(kT)}-1)]$ | @eq:vir-square-well | a valley with straight walls |
| $B(T) = b - a/(RT)$ | @eq:vir-van-der-waals | $\varepsilon/(kT)$ is small |
| $g(r) = \mathrm{d}n/(4\pi r^2\rho\,\mathrm{d}r)$ | @eq:rdf-g | always, as a definition |
| $n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r$ | @eq:rdf-count | always; you choose $R$ |
| $S(Q)$ from $g(r)$, and back | @eq:rdf-s-of-q, @eq:rdf-back | one kind of atom, no direction is special |
| $U_\mathrm{pot} = \tfrac N2\int 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r$ | @eq:rdf-energy | the energy is a sum of pairs |
| $g(r) = \mathrm{e}^{-u(r)/(kT)}$ | @eq:rdf-thin-gas | a thin gas |
| $w(r) = -kT\ln g(r)$ | @def:rdf-mean-force | always, as a definition |
| $\sigma^2 = \langle n\rangle$ | @eq:ups-count | each thing has a small chance and does not know of the others |
| $\sigma_E^2 = kT^2C_V$ | @eq:ups-energy | the sample is at rest with a store; $C_V$ of the whole sample |
| $\langle R^2\rangle = Nb^2$ | @eq:ups-chain-size | links without a price and without a memory |
| $\langle x\rangle/(Nb) = \tanh(fb/(kT))$ | @eq:ups-chain-force | the same chain on a line; in space @eq:ups-chain-space |
| $\langle\mathrm{e}^{-w/(kT)}\rangle = \mathrm{e}^{-\Delta A/(kT)}$ | @eq:ups-jarzynski | each try begins at rest; a great number of tries |
| $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ | @eq:ups-bell | the work has the shape of a bell |
| $Q = (2\cosh K)^N + (2\sinh K)^N$ | @eq:nei-ring | a ring of $N$ squares; exact |
| $\tanh K$ | @eq:nei-tanh | neighbours in a long row; exact |
| $kT_\mathrm{c} = 2\varepsilon_\mathrm{n}/\ln(1+\sqrt2)$ | @eq:nei-critical | a flat square sheet without end; exact, cited |
| $m = \tanh(4\varepsilon_\mathrm{n}m/(kT))$ | @eq:nei-mean-field | an estimate; the change comes too high |
| $q = 1 + a\sum(n-j+1)\,s^{\,j}$ | @eq:nei-zipper | at most one wound piece, so short threads or a small $a$ |
| $\Phi = \rho\sqrt{kT/(2\pi m)}$ | @eq:top-flux | the speeds are in balance; nobody steers |
| $kT/h$ for each open state | @eq:top-kt-over-h | the state is filled as in a balance; the line has no hill of its own |
| $k_\mathrm{r} = (kT/h)\,(q^\ddagger/(q_\mathrm{A}q_\mathrm{B}))\,\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}$ | @eq:top-rate | balance at the top; nobody comes back; no tunnel |
| $k_\mathrm{r} = \pi d^2\sqrt{8kT/(\pi\mu)}$ | @eq:top-hard-balls | two balls that react at each touch, without a hill: each side is as good as any other |
| forward over back $= K$ | @eq:top-both-ways | both ways use the same line |

## Sums and areas that come back {#sec:p6-table-areas}

| You have | It is | Where it comes from |
| --------------------------- | ------------------ | ------------------------------ |
| $1 + z + z^2 + \cdots$ | $1/(1-z)$ | $z$ between 0 and 1; take $z$ times the sum away from the sum |
| $z + 2z^2 + 3z^3 + \cdots$ | $z/(1-z)^2$ | the slope of the line above, times $z$ |
| $\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\sqrt{\pi/a}$ | the bell |
| $\int_{-\infty}^{\infty}x^2\,\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\tfrac{1}{2a}\sqrt{\pi/a}$ | the slope of the bell in $a$ |
| $\int_0^\infty\mathrm{e}^{-ax}\,\mathrm{d}x$ | $1/a$ | the curve that halves |
| $\int_0^\infty x\,\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $1/(2a)$ | the traffic in one direction |
| $\ln N!$ | about $N\ln N - N$ | for large $N$ (@eq:thr-stirling) |
| $\ln(1+z)$ | about $z$ | $z$ much smaller than 1 |

In the areas $a$ is a positive number.

## Random digits {#sec:p6-random-digits}

These digits take the place of a coin, a die or a bag. A program made them, with a fixed start, and each of the ten digits has the same chance at each place.

- **A coin:** an even digit is heads, and an odd one is tails.
- **A die:** take the digits 1 to 6, and skip 0, 7, 8 and 9.
- **One of 16 places:** take two digits. Skip each pair above 95. Divide by 16 and keep the rest, from 0 to 15.
- **One of 30 squares:** take two digits, and skip each pair above 89. Divide by 30 and keep the rest.

Put your finger on a line without looking, and begin there. Go on from left to right and then with the next line. Do not choose a line because you like it. That is the one way to spoil them.

| Line | Forty digits |
| ----: | :------------------------------------------------ |
| 1 | 6142421594 0676139393 4657370927 3947884207 |
| 2 | 1059438154 2574422194 8047888536 4382990641 |
| 3 | 2864497162 2112481837 1905555693 8903976585 |
| 4 | 6366399785 1262543110 6570860233 8119877395 |
| 5 | 7458881107 7046381056 6112315696 7243906361 |
| 6 | 2929196624 2797187865 3386413563 8518681684 |
| 7 | 4489487167 7063912476 0546658018 5271006529 |
| 8 | 7652851359 4293562273 8500459517 2741398488 |
| 9 | 7308126000 9814602387 6949899218 6639176002 |
| 10 | 5035112612 2034701268 9023767476 8004359826 |
| 11 | 7365001458 2181927861 7667284202 5984646825 |
| 12 | 7328899552 8035043433 0534561485 2327267688 |
| 13 | 7841545265 7516845792 5185922014 7541795390 |
| 14 | 9555104880 4266964208 3988395261 7446020039 |
| 15 | 1500982868 7731705480 8838005630 9748822391 |
| 16 | 6500896798 4277002672 0871517216 7096225507 |
| 17 | 1593759281 8895364492 0368123230 3969142145 |
| 18 | 2899217833 4762933245 9635264057 6345886100 |
| 19 | 5793635112 5482006963 0929574339 0525004736 |
| 20 | 4639591373 8639588748 3451380862 0982422526 |
| 21 | 8887516492 8860102765 6078492229 7885043117 |
| 22 | 5441199521 4803164984 9482634038 2825847328 |
| 23 | 2801817027 6977020451 5281268239 9904264666 |
| 24 | 2770692203 2399273539 4421300137 8465861104 |
| 25 | 7757069018 8317202628 4555205637 3013714752 |
| 26 | 3775985448 4195069033 2478330866 8149767046 |
| 27 | 0409473273 8481451904 7009076810 2842882866 |
| 28 | 8116273040 9531480669 5506651067 4381811566 |
| 29 | 7196160223 7785096530 3524164974 0963781136 |
| 30 | 6023241521 6699260647 9591262065 9684045325 |
| 31 | 2835002617 8334465232 9872358969 2472481776 |
| 32 | 8564881775 0586943934 6242994500 1067254665 |
| 33 | 9672496186 7316368183 9396238987 5928651873 |
| 34 | 5352194499 1671035470 6448883232 7923751833 |
| 35 | 8300592028 3862386511 4120078225 5288786844 |
| 36 | 9502347455 1489975432 8101732164 9472907188 |
| 37 | 5858606845 8201823686 1664149913 0018999329 |
| 38 | 4863612688 3837344167 5583207140 4015524487 |
| 39 | 5001640791 1022716857 2993972133 5162940984 |
| 40 | 8801310459 6235357154 9511545576 9876837037 |
| 41 | 1056153310 5074925209 1047916466 4667748758 |
| 42 | 4028816000 6413111283 9648479122 5879366785 |
| 43 | 0295095517 1201753355 8533240749 3145660381 |
| 44 | 0344179505 3646384376 7609702621 8927318377 |
| 45 | 2961504131 6351551361 8914218023 5241255336 |
| 46 | 6082499271 0272190067 6574940938 1777620112 |
| 47 | 6347248228 7546141235 5901046323 5220440646 |
| 48 | 9494317864 9262959195 8670625499 0651896714 |
| 49 | 1460994337 2561921872 9975850681 9404877357 |
| 50 | 3769749588 9415859465 8061533703 0190928118 |
| 51 | 0077260377 3299757490 2340251868 7575115385 |
| 52 | 6726301398 4798453533 1561114750 2467715597 |
| 53 | 0055267769 1606971190 4512549804 4500970256 |
| 54 | 1779674711 0704765398 9290319534 0031818547 |
| 55 | 1001455423 0746475598 8477522765 2422098439 |
| 56 | 3671156445 8208707997 3113966950 3549805064 |
| 57 | 8757948118 6664956854 2871748716 4735284475 |
| 58 | 5590457813 3920864422 5212265731 1163827809 |
| 59 | 4977546382 4380963741 8453520299 3719294373 |
| 60 | 1723322911 7962471577 2300902831 5458370243 |
| 61 | 6691279072 4440518908 8333645159 2470007651 |
| 62 | 8503579678 7838226296 0596851597 6523024414 |
| 63 | 1279390735 0459911966 2249408393 4863410236 |
| 64 | 5412206102 2302553975 4344480893 4072984854 |
| 65 | 0942603930 8667078514 9527792327 7299712971 |
| 66 | 4512763033 6827092811 5805285956 1300510492 |
| 67 | 2605924308 1825099277 5464671670 3475465164 |
| 68 | 1546472562 8211736296 8288320656 1002546630 |
| 69 | 6623417149 8850150033 4930727750 2612695256 |
| 70 | 0310351800 7218881016 6055165110 2832877581 |
| 71 | 1101253805 7292789028 5664956398 8941713592 |
| 72 | 3960554775 2972259128 8837695601 6969953701 |
| 73 | 1685185889 2218250461 5391931933 5161949764 |
| 74 | 4867422438 2098984932 7592040230 0859212997 |
| 75 | 8407545870 1399524365 9584800865 3246838845 |
| 76 | 2057255915 8603081152 3865488265 4162320181 |
| 77 | 5835723471 0276609434 6916254441 5985799468 |
| 78 | 7747714062 6505105205 4070500193 5569155899 |
| 79 | 3352168945 0546413573 6371767218 1551148981 |
| 80 | 8549323943 4604511714 3544075427 6526793332 |
