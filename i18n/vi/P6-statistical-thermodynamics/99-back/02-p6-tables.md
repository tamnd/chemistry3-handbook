---
title: Các bảng
source: content/P6-statistical-thermodynamics/99-back/02-p6-tables.md
source_hash: 3035af45
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những công thức và con số trở lại ở nhiều chương. Một công thức của môn này chỉ tốt bằng điều kiện của nó, vì thế hãy đọc cột cuối trước.

## Cú hích của hơi ấm lớn đến đâu {#sec:p6-table-kt}

| Nhiệt độ | $kT$ cho một mol | theo số sóng | theo điện áp | theo lực |
| ----------- | -----------: | -----------: | -----------: | -----------: |
| 298,15 K | 2,479 kJ/mol | 207,2 cm⁻¹ | 25,7 mV | 4,116 pN nm |
| 300 K | 2,494 kJ/mol | 208,5 cm⁻¹ | 25,85 mV | 4,142 pN nm |

Table: Cùng một năng lượng trong bốn chiếc áo. Để đổi số sóng thành nhiệt độ, hãy lấy 1,4388 K cho mỗi cm⁻¹.

## Năm cái tổng {#sec:p6-table-sums}

Trạng thái thấp nhất có năng lượng bằng không, còn $x$ là bậc chia cho $kT$. Nhiệt dung ở đây là của một phân tử, ở thể tích cố định.

| Trường hợp | $q$ | Năng lượng trung bình | Nhiệt dung | Đọc ở |
| ------------------ | ------------------------ | ---------------- | --------------------- | -------- |
| một trạng thái | $1$ | $0$ | $0$ | @sec:how-many-doors-are-open |
| hai trạng thái, bậc $\varepsilon$ | $1+\mathrm{e}^{-x}$ | $\varepsilon/(\mathrm{e}^x+1)$ | $kx^2\mathrm{e}^x/(\mathrm{e}^x+1)^2$ | @sec:the-hump |
| cái thang có các bậc bằng nhau | $1/(1-\mathrm{e}^{-x})$ | $\varepsilon/(\mathrm{e}^x-1)$ | $kx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @sec:a-molecule-that-shakes |
| cặp nguyên tử đang quay, khi nóng | $T/(s\,\theta_\mathrm{r})$ | $kT$ | $k$ | @sec:a-molecule-that-turns |
| hộp có thể tích $V$ | $V/\Lambda^3$ | $\tfrac32kT$ | $\tfrac32k$ | @sec:the-thermal-wavelength |

## Từ cái tổng đến một đại lượng đo được {#sec:p6-table-roads}

| Đại lượng | Từ $Q$, luôn đúng | Chỗ cố định, $Q = q^N$ | Chất khí, $Q = q^N/N!$ |
| ---------------- | -------------------- | -------------------- | ------------------------- |
| năng lượng $U$ tính từ trạng thái thấp nhất | $kT^2\,\partial\ln Q/\partial T$ | $NkT^2\,\partial\ln q/\partial T$ | cũng thế |
| năng lượng Helmholtz $A$ | $-kT\ln Q$ | $-NkT\ln q$ | $-NkT\,(\ln(q/N)+1)$ |
| entropy $S$ | $U/T + k\ln Q$ | $U/T + Nk\ln q$ | $U/T + Nk\,(\ln(q/N)+1)$ |
| áp suất $p$ | $kT\,\partial\ln Q/\partial V$ | | $NkT/V$ |

Hai cột bên phải chỉ dùng khi các phân tử không xô đẩy nhau. Cột đầu tiên thì không cần điều ấy.

## Các công thức và khi nào chúng đúng {#sec:p6-table-laws}

Phần tóm tắt của các chương có nhiều công thức hơn bảng này, và ở đó có nghĩa của từng chữ.

| Công thức | Số | Đúng khi |
| -------------------------------- | -------------- | ------------------------------ |
| $W = \frac{N!}{n_1!\,n_2!\cdots}$ | @eq:thr-ways | các vật có đánh dấu |
| $\sigma = \tfrac12\sqrt N$ | @eq:thr-width | hai mặt có xác suất bằng nhau, không vật nào biết gì về vật khác |
| $\frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}$ | @eq:thr-price | độ lệch nhỏ, $N$ lớn |
| $\Delta S = nR\ln\frac{V_2}{V_1}$ | @eq:thr-expansion | khí lí tưởng, nhiệt độ trước và sau bằng nhau |
| $p_i \propto W_\text{kho}(E-\varepsilon_i)$ | @law:bol-store | luôn đúng, cho một trạng thái của một vật trong một toàn bộ cô lập |
| $\frac{1}{kT} = \frac{\partial\ln W}{\partial U}$ | @eq:bol-temperature | thể tích cố định, vật lớn |
| $p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:bol-factor | kho lớn đã yên, từng trạng thái đơn |
| $\frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}$ | @eq:bol-ratio | như trên; đếm từng trạng thái của một mức |
| $T = \frac{\varepsilon_j-\varepsilon_i}{k\ln(n_i/n_j)}$ | @eq:bol-read-t | mẫu có nhiệt độ |
| $q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:prt-q | năng lượng thuộc về một phân tử |
| $p_i = g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}/q$ | @eq:prt-share | như trên, và mẫu đã yên |
| $U = NkT^2\,(\partial\ln q/\partial T)_V$ | @eq:prt-energy | năng lượng tính từ mức thấp nhất |
| $S = U/T + Nk\ln q$ | @eq:prt-entropy | phân tử ở những chỗ cố định |
| $A = -NkT\ln q$ | @eq:prt-helmholtz | phân tử ở những chỗ cố định |
| $Q = q^N$ | @law:prt-product | chỗ cố định, các phân tử không xô đẩy nhau |
| $p = NkT\,(\partial\ln q/\partial V)_T$ | @eq:prt-pressure | các phân tử không xô đẩy nhau |
| $\Lambda = h/\sqrt{2\pi mkT}$ | @eq:mon-wavelength | luôn luôn, vì là định nghĩa |
| $q/N = kT/(p\Lambda^3)$ | @eq:mon-states-per-atom | định luật chất khí đúng |
| $Q = q^N/N!$ | @eq:mon-no-names | $q/N$ lớn, và các nguyên tử không ảnh hưởng đến nhau |
| $S_\mathrm{m} = R\,(\ln(kT/(p\Lambda^3)) + \tfrac52)$ | @eq:mon-sackur-tetrode | như trên, với các nguyên tử riêng lẻ chỉ có một trạng thái ngoài chuyển động bay |
| $U = \tfrac32NkT$ | @eq:mon-energy | như trên |
| $\theta_\mathrm{r} = hc\tilde B/k$, $\theta_\mathrm{v} = hc\tilde\nu/k$ | @eq:stp-theta | luôn đúng, vì là định nghĩa |
| $q = q_\mathrm{tr}\,q_\mathrm{rot}\,q_\mathrm{vib}\,q_\mathrm{el}$ | @eq:stp-product | các chuyển động không làm phiền nhau |
| $q_\mathrm{rot} = T/(s\,\theta_\mathrm{r})$ | @eq:stp-rot-s | các nguyên tử thẳng hàng, và $T$ ít nhất là $10\,\theta_\mathrm{r}$ |
| $q_\mathrm{vib} = 1/(1-\mathrm{e}^{-\theta_\mathrm{v}/T})$ | @eq:stp-vib | mọi bậc bằng nhau |
| $C_\mathrm{vib} = Rx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @eq:stp-vib-heat | cũng như trên |
| $q_\mathrm{rot} = (\sqrt\pi/s)\sqrt{T^3/(\theta_1\theta_2\theta_3)}$ | @eq:stp-water | các nguyên tử không thẳng hàng, $T$ lớn hơn mỗi $\theta$ rất nhiều |
| $q = q_\mathrm{even} + 3\,q_\mathrm{odd}$ | @eq:oph-full-sum | hai proton, và phân tử nào cũng đến được trạng thái nào |
| $p_\mathrm{para} = q_\mathrm{even}/(q_\mathrm{even} + 3\,q_\mathrm{odd})$ | @eq:oph-share | $\ce{H2}$ đã có thời gian để theo kịp |
| $C_\mathrm{rot} = \tfrac14C_\mathrm{para} + \tfrac34C_\mathrm{ortho}$ | @eq:oph-frozen | $\ce{H2}$ lấy từ chỗ ấm, làm lạnh nhanh hơn sự chuyển của nó |
| $K = \prod_i\left(\frac{q_i^\circ}{N_\mathrm{A}}\right)^{\nu_i}\mathrm{e}^{-\Delta E_0/(RT)}$ | @eq:keq-ratio | các khí lí tưởng ở cân bằng, mỗi $q$ tính từ sàn của chính nó |
| $K = \prod_i s_i^{-\nu_i}$ | @eq:keq-hot-limit | trao đổi đồng vị, $kT$ lớn so với mọi bậc |
| $\Delta H^\circ = \Delta E_0 + \sum_i\nu_i(U_i + RT)$ | @eq:keq-vant-hoff | các khí lí tưởng |
| $x = \sqrt{K/(K + 4p/p^\circ)}$ | @eq:keq-share-split | một phân tử vỡ thành hai phần giống nhau, và không có khí nào khác: $p$ là áp suất chung |
| $C_V = 3R$ | @eq:qui-dulong-petit | một mol nguyên tử, mọi dao động đều thức |
| $C_V = 3R\,\frac{x^2\mathrm{e}^x}{(\mathrm{e}^x-1)^2}$, $x = \theta_\mathrm{E}/T$ | @eq:qui-einstein | một bậc cho tất cả; tốt ở trên $\theta_\mathrm{E}/4$, sai khi lạnh |
| $\theta_\mathrm{D} = \frac{hv_\mathrm{s}}{k}\left(\frac{3N}{4\pi V}\right)^{1/3}$ | @eq:qui-debye-temperature | phép đếm cho âm thanh, dừng ở $3N$ |
| $C_V = 1944\,(T/\theta_\mathrm{D})^3$ J/(K mol) | @eq:qui-t-cubed | $T$ dưới $\theta_\mathrm{D}/12$, lệch không quá 1 % so với mô hình |
| $W \approx (3/2)^N$ | @eq:lef-pauling | mỗi điểm có bốn đường nối, hai vào và hai ra; một ước lượng, hơi quá thấp |
| $w = (4/3)^{3/2}$ | @eq:lef-lieb | một tấm phẳng, ô vuông, vô tận; chính xác |
| $S_0 = -Nk\left[x\ln x + (1-x)\ln(1-x)\right]$ | @eq:lef-two-ends | mỗi chỗ có hai cách, đặt ngẫu nhiên |
| $S_0 = k\ln W_0$ | @eq:lef-third-law | ở gần 0 K, với $W_0$ cách không còn đổi qua lại được |
| $B = \tfrac23\pi N_\mathrm{A}d^3$ | @eq:vir-hard-balls | quả cầu cứng, không có lực hút |
| $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ | @eq:vir-f | luôn luôn, vì là định nghĩa |
| $B(T) = -2\pi N_\mathrm{A}\int f(r)\,r^2\,\mathrm{d}r$ | @eq:vir-b-of-t | phân tử tròn, $\Lambda$ ngắn |
| $B(T) = b\,[1 - (\lambda^3-1)(\mathrm{e}^{\varepsilon/(kT)}-1)]$ | @eq:vir-square-well | thung lũng vách thẳng |
| $B(T) = b - a/(RT)$ | @eq:vir-van-der-waals | $\varepsilon/(kT)$ nhỏ |
| $g(r) = \mathrm{d}n/(4\pi r^2\rho\,\mathrm{d}r)$ | @eq:rdf-g | luôn luôn, vì là định nghĩa |
| $n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r$ | @eq:rdf-count | luôn luôn; bạn chọn $R$ |
| $S(Q)$ từ $g(r)$, và ngược lại | @eq:rdf-s-of-q, @eq:rdf-back | một loại nguyên tử, không hướng nào đặc biệt |
| $U_\mathrm{pot} = \tfrac N2\int 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r$ | @eq:rdf-energy | năng lượng là tổng của các cặp |
| $g(r) = \mathrm{e}^{-u(r)/(kT)}$ | @eq:rdf-thin-gas | khí loãng |
| $w(r) = -kT\ln g(r)$ | @def:rdf-mean-force | luôn luôn, vì là định nghĩa |
| $\sigma^2 = \langle n\rangle$ | @eq:ups-count | mỗi vật có xác suất nhỏ và không biết đến các vật kia |
| $\sigma_E^2 = kT^2C_V$ | @eq:ups-energy | mẫu đã yên với một cái kho; $C_V$ của cả mẫu |
| $\langle R^2\rangle = Nb^2$ | @eq:ups-chain-size | các mắt xích không có cái giá và không có trí nhớ |
| $\langle x\rangle/(Nb) = \tanh(fb/(kT))$ | @eq:ups-chain-force | cũng chuỗi ấy trên một đường thẳng; trong không gian thì @eq:ups-chain-space |
| $\langle\mathrm{e}^{-w/(kT)}\rangle = \mathrm{e}^{-\Delta A/(kT)}$ | @eq:ups-jarzynski | mỗi lần thử bắt đầu khi đã yên; thật nhiều lần thử |
| $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ | @eq:ups-bell | công có dạng một quả chuông |
| $Q = (2\cosh K)^N + (2\sinh K)^N$ | @eq:nei-ring | một vòng $N$ ô; chính xác |
| $\tanh K$ | @eq:nei-tanh | hai láng giềng trong một hàng dài; chính xác |
| $kT_\mathrm{c} = 2\varepsilon_\mathrm{n}/\ln(1+\sqrt2)$ | @eq:nei-critical | một tấm phẳng vô tận gồm các ô vuông; chính xác, trích từ tài liệu |
| $m = \tanh(4\varepsilon_\mathrm{n}m/(kT))$ | @eq:nei-mean-field | một ước đoán; bước chuyển nằm cao quá |
| $q = 1 + a\sum(n-j+1)\,s^{\,j}$ | @eq:nei-zipper | nhiều nhất một đoạn xoắn, tức là sợi ngắn hoặc $a$ nhỏ |
| $\Phi = \rho\sqrt{kT/(2\pi m)}$ | @eq:top-flux | các tốc độ ở trạng thái cân bằng; không ai lái chúng |
| $kT/h$ cho mỗi trạng thái mở | @eq:top-kt-over-h | trạng thái được lấp đầy như khi cân bằng; đường thẳng không có ngọn đồi của riêng nó |
| $k_\mathrm{r} = (kT/h)\,(q^\ddagger/(q_\mathrm{A}q_\mathrm{B}))\,\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}$ | @eq:top-rate | cân bằng ở trên đỉnh; không ai quay lại; không có đường hầm |
| $k_\mathrm{r} = \pi d^2\sqrt{8kT/(\pi\mu)}$ | @eq:top-hard-balls | hai quả cầu phản ứng ở mỗi lần chạm, không có ngọn đồi: phía nào cũng tốt như phía nào |
| đi chia cho về $= K$ | @eq:top-both-ways | cả hai chiều dùng cùng một vạch |

## Những tổng và diện tích hay gặp lại {#sec:p6-table-areas}

| Bạn có | Nó bằng | Nó từ đâu mà ra |
| --------------------------- | ------------------ | ------------------------------ |
| $1 + z + z^2 + \cdots$ | $1/(1-z)$ | $z$ nằm giữa 0 và 1; lấy $z$ lần cái tổng trừ khỏi cái tổng |
| $z + 2z^2 + 3z^3 + \cdots$ | $z/(1-z)^2$ | độ dốc của dòng trên, nhân với $z$ |
| $\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\sqrt{\pi/a}$ | quả chuông |
| $\int_{-\infty}^{\infty}x^2\,\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\tfrac{1}{2a}\sqrt{\pi/a}$ | độ dốc của quả chuông theo $a$ |
| $\int_0^\infty\mathrm{e}^{-ax}\,\mathrm{d}x$ | $1/a$ | đường cong cứ mỗi đoạn lại còn một nửa |
| $\int_0^\infty x\,\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $1/(2a)$ | dòng đi theo một chiều |
| $\ln N!$ | khoảng $N\ln N - N$ | với $N$ lớn (@eq:thr-stirling) |
| $\ln(1+z)$ | khoảng $z$ | $z$ nhỏ hơn 1 rất nhiều |

Trong các diện tích, $a$ là một số dương.

## Chữ số ngẫu nhiên {#sec:p6-random-digits}

Những chữ số này dùng thay cho đồng xu, con xúc xắc hay cái túi. Một chương trình đã tạo ra chúng từ một điểm bắt đầu cố định, và ở mỗi chỗ, cả mười chữ số đều có xác suất như nhau.

- **Đồng xu:** chữ số chẵn là mặt ngửa, chữ số lẻ là mặt sấp.
- **Con xúc xắc:** lấy các chữ số từ 1 đến 6, bỏ qua 0, 7, 8 và 9.
- **Một trong 16 chỗ:** lấy hai chữ số. Bỏ qua mọi cặp lớn hơn 95. Chia cho 16 rồi giữ lại số dư, từ 0 đến 15.
- **Một trong 30 ô vuông:** lấy hai chữ số, bỏ qua mọi cặp lớn hơn 89. Chia cho 30 rồi giữ lại số dư.

Hãy nhắm mắt đặt ngón tay lên một dòng, và bắt đầu từ đó. Đi từ trái sang phải, rồi sang dòng tiếp theo. Đừng chọn một dòng vì bạn thích nó. Đó là cách duy nhất làm hỏng những chữ số này.

| Dòng | Bốn mươi chữ số |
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
