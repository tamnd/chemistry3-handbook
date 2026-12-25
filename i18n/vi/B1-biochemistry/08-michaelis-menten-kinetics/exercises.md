---
title: Bài tập
source: content/B1-biochemistry/08-michaelis-menten-kinetics/exercises.md
source_hash: 386b7511
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần một bảng số. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính. Trong một phép ước lượng, hơn kém ba lần đã là kết quả tốt. Những số ghi là tự đặt ra thì được đặt ra cho trang này. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:mmk-three-multiples {level=1 kind=computation}
Một enzyme có $K_\mathrm{M}$ = 4 mmol/L, và trong ống này $r_\mathrm{max}$ = 60 µmol/(L min). (Tự đặt ra.)

- *(a)* Nó nhanh đến đâu ở 2, ở 4, ở 12 và ở 36 mmol/L cơ chất? Làm mà không dùng máy tính.
- *(b)* Ở lượng cơ chất nào thì tốc độ là 40 µmol/(L min)?
- *(c)* Một người bạn muốn có 60 µmol/(L min) và hỏi cần bao nhiêu cơ chất. Bạn trả lời thế nào?
:::

::: exercise exr:mmk-read-both {level=1 kind=data}
Có người đo tốc độ ở sáu lượng cơ chất (tính ra từ những số tự đặt ra).

| Cơ chất, mmol/L | 1 | 2 | 5 | 10 | 20 | 50 |
| ---------------------- | --- | --- | --- | --- | --- | --- |
| Tốc độ, µmol/(L min) | 2,0 | 3,4 | 6,0 | 8,0 | 9,6 | 10,9 |

- *(a)* Vẽ các điểm và một đường cong. Đoán $r_\mathrm{max}$. Có phải là 11 không?
- *(b)* Đọc $K_\mathrm{M}$ ở một nửa $r_\mathrm{max}$ của bạn.
- *(c)* Thử hai con số ấy với điểm đầu tiên và với điểm ở 20 mmol/L.
:::

::: exercise exr:mmk-units {level=1 kind=computation}
Cho sơ đồ ở @fig:mmk-scheme, $k_1 = 2 \times 10^7$ L/(mol s), $k_{-1}$ = 400 1/s và $k_\mathrm{cat}$ = 200 1/s. (Tự đặt ra.)

- *(a)* Tìm đơn vị của $(k_{-1} + k_\mathrm{cat})/k_1$, rồi tính con số. Viết nó bằng µmol/L.
- *(b)* Đơn vị của $k_1[\mathrm{S}]$, của $k_\mathrm{cat}/K_\mathrm{M}$ và của $r_\mathrm{max}/[\mathrm{E}]_0$ là gì?
- *(c)* Trong ba hằng số tốc độ của sơ đồ, hằng số nào có đơn vị khác với các hằng số kia, và vì sao?
:::

::: exercise exr:mmk-seats-at-three {level=1 kind=context views=true}
Mười hai enzyme ở trong một giọt nước có cơ chất bằng ba lần $K_\mathrm{M}$.

- *(a)* Vẽ chúng thành mười hai cái túi và tô đầy đúng số túi. Rồi đánh dấu cùng thời điểm ấy trên một đường cong như @fig:mmk-curve. Rồi viết nó thành phân số.
- *(b)* Bây giờ trong giọt nước có nhiều sản phẩm đến mức $a[\mathrm{P}]$ = 1. Bao nhiêu túi chứa cơ chất, bao nhiêu túi chứa sản phẩm, và bao nhiêu túi trống? Hãy vẽ cả điều này.
- *(c)* Trong ba cách nhìn, cách nào cho bạn thấy vì sao enzyme chậm đi?
:::

## Hai ý cùng một lúc

::: exercise exr:mmk-start-of-run {level=2 kind=data}
Một lần đo bắt đầu với 50 mmol/L cơ chất (tính ra từ những số tự đặt ra).

| Thời gian, min | 4 | 8 | 12 | 20 | 30 | 40 |
| ----------------- | --- | --- | --- | --- | --- | --- |
| Sản phẩm, mmol/L | 5,6 | 11,0 | 16,2 | 25,6 | 35,4 | 42,4 |

- *(a)* Tính tốc độ trung bình từ không đến mỗi mẫu.
- *(b)* Vẽ các tốc độ trung bình ấy theo thời gian rồi lần ngược về thời điểm không. Tốc độ lúc đầu là bao nhiêu?
- *(c)* Bạn sẽ sai bao nhiêu nếu lấy tốc độ trung bình của mẫu đầu tiên? Còn nếu lấy của mẫu ở phút 30?
- *(d)* Lần đo tiếp theo bắt đầu với 5 mmol/L. Bạn sẽ lấy mẫu đầu tiên sớm hơn hay muộn hơn?
:::

::: exercise exr:mmk-twice-the-enzyme {level=2 kind=data}
Đường cong màu xám ở @fig:mmk-problem-twice thuộc về một lượng nào đó của một enzyme. *A*, *B* và *C* là ba thí nghiệm khác.

- *(a)* Đường nào có lượng gấp đôi của cùng enzyme ấy?
- *(b)* Ở hai đường kia có gì khác? Đọc $r_\mathrm{max}$ và $K_\mathrm{M}$ của mỗi đường.
- *(c)* Bốn đường cong làm thành hai cặp, mỗi cặp bắt đầu với cùng một độ dốc. Đó là những cặp nào? Mỗi cặp có gì chung?
- *(d)* Đường nào có thể là của một enzyme đã bị thay đổi, với cái túi tìm được cơ chất như trước, nhưng làm việc nhanh gấp đôi?
:::

::: figure fig:mmk-problem-twice {fig=b1-08-problem-twice-the-enzyme width=0.97}
Cho @exr:mmk-twice-the-enzyme. Bốn đường cong với những số tự đặt ra.
:::

::: exercise exr:mmk-beet-juice {level=2 kind=computation}
Trong nước ép củ cải đường có bao nhiêu sucrose? Có thể hỏi invertase. Trên giấy, bạn có enzyme của năm 1913 với $K_\mathrm{M}$ = 16,4 mmol/L và $r_\mathrm{max}$ = 0,764 mmol/(L min), và đường cong ở @fig:mmk-problem-beet. (Nước ép thì tự đặt ra.)

- *(a)* Người ta pha loãng nước ép thành thể tích gấp 50 lần, và tốc độ lúc đầu là 0,29 mmol/(L min). Trong nước ép có bao nhiêu sucrose, tính bằng mmol/L và bằng g/L? Khối lượng mol là 342 g/mol.
- *(b)* Một mẫu khác chỉ được pha loãng thành thể tích gấp 5 lần và cho 0,66. Hai kết quả có khớp nhau không?
- *(c)* Mỗi tốc độ có mức nghi ngờ là 0,02. Mức nghi ngờ của lượng sucrose ở *(a)* và ở *(b)* là bao nhiêu?
- *(d)* Vì sao không ai dùng nước ép mà không pha thêm nước?
:::

::: figure fig:mmk-problem-beet {fig=b1-08-problem-beet-juice width=0.97}
Cho @exr:mmk-beet-juice. Đường cong của enzyme và hai tốc độ. Từ mỗi tốc độ, hãy đi sang phải rồi đi xuống.
:::

::: exercise exr:mmk-time-to-ninety {level=2 kind=computation}
Một dung dịch có 100 mmol/L cơ chất. Với enzyme ở trong đó, $r_\mathrm{max}$ là 1,0 mmol/(L min) và $K_\mathrm{M}$ là 20 mmol/L. (Tự đặt ra.)

- *(a)* Dùng hết 90 phần trăm thì mất bao lâu, nếu mọi túi đều đầy cho đến cuối?
- *(b)* Theo @eq:mmk-integrated-simple thì mất bao lâu?
- *(c)* Mất bao lâu nếu các sản phẩm làm enzyme chậm lại với $a$ = 0,028 L/mmol?
- *(d)* Có người muốn 99 phần trăm chứ không phải 90. Trong ba thời gian, thời gian nào tăng nhiều nhất?
:::

::: exercise exr:mmk-one-atom {level=2 kind=computation views=true}
**Thay đổi một nguyên tử.** Cơ chất A là một loại đường. Ở cơ chất B, một nhóm OH của nó được thay bằng H. Vậy là thiếu một nguyên tử oxygen. Cùng một enzyme dùng được cả hai (số tự đặt ra):

| | $K_\mathrm{M}$, mmol/L | $k_\mathrm{cat}$, 1/s |
| --- | --- | --- |
| A | 0,10 | 100 |
| B | 1,0 | 10 |

- *(a)* Một ống có 10 mmol/L của A, một ống khác có 10 mmol/L của B. Trong mỗi ống, một enzyme làm bao nhiêu lượt trong một giây?
- *(b)* Bây giờ một ống có 10 mmol/L của cả hai. Tỉ số của hai tốc độ là bao nhiêu?
- *(c)* Vẽ mười hai cái túi cho ống ở *(b)*. Bao nhiêu túi chứa A, bao nhiêu túi chứa B?
- *(d)* Tỉ số ở *(b)* lớn hơn nhiều so với tỉ số ở *(a)*. Hãy dùng hình vẽ của bạn để nói vì sao.
:::

::: exercise exr:mmk-one-bad-point {level=2 kind=data}
Có năm tốc độ đo được (tự đặt ra).

| Cơ chất, mmol/L | 1 | 2 | 4 | 8 | 16 |
| ---------------------- | --- | --- | --- | --- | --- |
| Tốc độ, µmol/(L min) | 2,0 | 3,3 | 5,0 | 6,7 | 6,0 |

Một phép khớp với cả năm điểm cho $K_\mathrm{M}$ = 2,3 mmol/L và $r_\mathrm{max}$ = 7,6 µmol/(L min).

- *(a)* Tính năm độ lệch, số đo trừ số tính. Trong chúng có trật tự nào không?
- *(b)* Chỉ nhìn bốn điểm đầu và đoán cả hai con số từ các cặp 1 và 4, 2 và 8.
- *(c)* Nêu hai lí do khiến tốc độ cuối cùng có thể thấp. Một lí do là một sai sót, lí do kia thì không.
- *(d)* Bạn có được phép bỏ điểm cuối đi không? Bạn làm gì trước đã?
:::

::: exercise exr:mmk-why-it-bends {level=2 kind=data}
Một enzyme làm việc trong một dung dịch rất thừa cơ chất, bằng 500 lần $K_\mathrm{M}$. Hai ống có một phần và hai phần enzyme ấy. Sản phẩm tính bằng mmol/L (tính ra từ những số tự đặt ra).

| Một phần, sau | 10 min | 20 min | 40 min | 80 min |
| ---------------- | ------ | ------ | ------ | ------ |
| Sản phẩm | 8,5 | 14,4 | 21,6 | 27,1 |

| Hai phần, sau | 5 min | 10 min | 20 min | 40 min |
| ---------------- | ------ | ------ | ------ | ------ |
| Sản phẩm | 9,2 | 16,9 | 28,9 | 43,3 |

- *(a)* Lập một bảng của sản phẩm theo thời gian nhân với enzyme. Hai ống có khớp nhau không?
- *(b)* Trong ba lí do ở @sec:mmk-three-bends, lí do nào có mặt ở đây?
- *(c)* Sau bao nhiêu phút thì enzyme chỉ còn nhanh bằng một nửa lúc đầu? Dùng quãng từ 0 đến 20 min và quãng từ 20 đến 40 min.
- *(d)* Ống thứ nhất được để cả một ngày. Nhiều nhất nó đạt được bao nhiêu sản phẩm?
:::

::: exercise exr:mmk-two-for-glucose {level=2 kind=context}
Hai enzyme gắn một phosphate vào glucose. *H* là một hexokinase, có $K_\mathrm{M}$ dưới 1 mmol/L [@wikipediahexokinase2026]. Hãy lấy 0,1 mmol/L. *G* là glucokinase trong gan và trong tuỵ. Nó đầy một nửa ở khoảng 8 mmol/L [@wikipediaglucokinase2026]. Hãy dùng @eq:mmk-law cho cả hai, dù đường cong thật của G là một chữ S thoải.

- *(a)* Ở 4, 5 và 10 mmol/L glucose, mỗi enzyme có bao nhiêu phần trăm tốc độ cao nhất?
- *(b)* Trong hai enzyme, enzyme nào có thể cho một tế bào biết trong máu có bao nhiêu glucose?
- *(c)* Enzyme nào hợp với một tế bào não cần glucose với tốc độ như nhau suốt ngày?
- *(d)* Với hệ số Hill là 1,7, phần của G ở 5 mmol/L là 31 phần trăm. Điều đó có làm câu trả lời của bạn ở *(b)* thay đổi không?
:::

## Những câu hỏi dài hơn

::: exercise exr:mmk-way-back {level=3 kind=derivation}
Trong sơ đồ của ta, không sản phẩm nào quay lại. Bây giờ hãy cho nó quay lại: P có thể vào một cái túi trống với $k_{-2}$ và thành ES.

- *(a)* Viết trạng thái dừng cho ES và tìm phần của nó.
- *(b)* Chứng minh rằng tốc độ của toàn bộ phản ứng là
$$ r = [\mathrm{E}]_0\,\frac{k_1k_2[\mathrm{S}] - k_{-1}k_{-2}[\mathrm{P}]}{k_1[\mathrm{S}] + k_{-2}[\mathrm{P}] + k_{-1} + k_2}, $$
trong đó $k_2$ là thứ mà ta đã gọi là $k_\mathrm{cat}$.
- *(c)* Khi nào phản ứng đứng yên? So sánh với hằng số cân bằng.
- *(d)* Ở cân bằng, một enzyme có thể nhanh theo một chiều mà không làm gì theo chiều kia không?
:::

::: exercise exr:mmk-no-bend {level=3 kind=derivation}
Một người bạn nói rằng đường cong của một enzyme "bắt đầu cong ở $K_\mathrm{M}$".

- *(a)* Chứng minh rằng ở $K_\mathrm{M}$, tốc độ bằng một nửa $r_\mathrm{max}$.
- *(b)* Tìm độ dốc của đường cong ở mỗi điểm. Ở $K_\mathrm{M}$ nó lớn bao nhiêu so với lúc đầu?
- *(c)* Chứng minh rằng đường này cong ngay từ khoảnh khắc đầu tiên, và luôn cong về cùng một phía.
- *(d)* Mắt thấy nó cong mạnh nhất ở đâu? Lấy $K_\mathrm{M}$ = 2 mmol/L và vẽ cùng đường cong ấy đến 5, rồi đến 500 mmol/L. Chỗ ấy có dời đi không?
:::

::: exercise exr:mmk-ceiling {level=3 kind=estimation}
$k_\mathrm{cat}/K_\mathrm{M}$ có thể lớn đến đâu? Một phân tử nhỏ lang thang trong nước với hằng số khuếch tán $D$ tìm được một quả cầu nhận nó ở mọi chỗ, với hằng số tốc độ $4\pi D R N_\mathrm{A}$, trong đó $R$ là bán kính. Nó tìm được một lỗ tròn nhỏ có bán kính $s$ trên một bức tường với hằng số tốc độ $4DsN_\mathrm{A}$.

- *(a)* Lấy $D = 6 \times 10^{-10}$ m²/s và $R$ = 2 nm. Tính hằng số thứ nhất bằng L/(mol s).
- *(b)* Lấy $s$ = 0,3 nm cho cái túi. Tính hằng số thứ hai.
- *(c)* So với enzyme tốt nhất ở @fig:mmk-speed-limit. Điều đó nói gì về cái túi của nó?
- *(d)* Một thay đổi ở cái túi có thể làm enzyme này tốt lên một trăm lần trong dung dịch loãng không?
:::

::: exercise exr:mmk-reciprocal {level=3 kind=data}
Một chương trình làm ra năm tốc độ từ một định luật có $K_\mathrm{M}$ = 2 mmol/L và $r_\mathrm{max}$ = 1, rồi thay đổi mỗi số đi một sai số nhỏ (tự đặt ra).

| Cơ chất, mmol/L | 0,5 | 1 | 2 | 5 | 10 |
| ---------------------- | --- | --- | --- | --- | --- |
| Tốc độ | 0,15 | 0,34 | 0,51 | 0,70 | 0,84 |

- *(a)* Sai số của mỗi tốc độ lớn bao nhiêu? Tốc độ nào tệ nhất?
- *(b)* Tính $1/r$ và $1/[\mathrm{S}]$, rồi vẽ đường thẳng bình phương tối thiểu hoặc một đường thẳng bằng mắt. Bạn được $K_\mathrm{M}$ và $r_\mathrm{max}$ nào?
- *(c)* Phép khớp trực tiếp cho 2,2 và 1,02. Vì sao nó tốt hơn nhiều đến thế?
- *(d)* Trong đường thẳng, bạn phải cho điểm nào ít trọng lượng hơn, và ít hơn khoảng bao nhiêu lần?
:::

::: exercise exr:mmk-gram-of-yeast {level=3 kind=estimation}
**Có bao nhiêu?** Một gam men tươi trong thật nhiều nước đường cắt 0,5 mmol sucrose trong một phút. Một phân tử invertase của nó làm 4000 lượt trong một giây khi đang đầy. Một gam có $10^{10}$ tế bào. (Cả ba số đều tự đặt ra, với cỡ có thể có thật.)

- *(a)* Hãy đoán trước: mỗi tế bào có bao nhiêu phân tử invertase? Một trăm, một trăm nghìn hay một trăm triệu?
- *(b)* Tính số ấy cho một gam và cho một tế bào.
- *(c)* Một phần enzyme mang một cái túi có thể nặng 60 000 g/mol. Trong gam men ấy, invertase có khối lượng bao nhiêu?
- *(d)* Trong các số ban đầu của bạn, số nào đáng nghi ngờ nhất, và nó làm câu trả lời thay đổi thế nào?
:::

::: exercise exr:mmk-five-concentrations {level=3 kind=context}
Một phòng thí nghiệm có một enzyme mới. Dựa vào những enzyme tương tự, họ chờ đợi $K_\mathrm{M}$ vào khoảng 2 mmol/L, nhưng nó có thể nhỏ hơn hoặc lớn hơn ba lần. Cơ chất tan được đến 20 mmol/L. Lượng enzyme đủ cho năm tốc độ.

- *(a)* Có người đề nghị 4, 8, 12, 16 và 20 mmol/L, có người khác đề nghị 0,2; 0,4; 0,6; 0,8 và 1,0. Mỗi người sẽ biết được gì, và không biết được gì?
- *(b)* Hãy đề nghị năm nồng độ của riêng bạn.
- *(c)* Bạn sẽ xếp năm lần đo theo thứ tự nào, và vì sao?
- *(d)* Bạn có thể làm gì với một tốc độ thứ sáu?
:::
