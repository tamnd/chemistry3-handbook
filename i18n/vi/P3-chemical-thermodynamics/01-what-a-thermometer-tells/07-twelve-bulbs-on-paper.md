---
title: Mười hai bình khí trên giấy
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/07-twelve-bulbs-on-paper.md
source_hash: 8d4993fb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần hai bảng dưới đây, một máy tính bỏ túi và giấy để vẽ. Các con số của bảng thứ nhất được tính từ những phương trình khớp với nhiều phép đo [@nistfluid2026]. Chúng không phải là số chỉ của áp kế. Các con số của bảng thứ hai là số mô phỏng.

## Câu hỏi

Một kim loại nóng chảy trong một lò kín. Người ta giữ nó ở điểm mà thể rắn và thể lỏng ở cạnh nhau, nên nhiệt độ của nó đứng yên. Mười hai bình khí đã ở trong bể kim loại này, và cũng đã ở trong bình điểm ba của nước. Kim loại nóng đến đâu, và đó là kim loại nào?

Trước khi bắt đầu, hãy nhìn hàng đầu và hàng cuối của bảng. Nếu chỉ có một bình, bạn sẽ lấy bình nào?

::: lab lab:zer-gas-thermometer (Mười hai bình khí trong một bể kim loại) {kind=data data=gas-thermometer}

Mọi việc ở đây chỉ làm với các con số. Kim loại nóng chảy và những bình khí kín đang nóng là việc của phòng thí nghiệm.

| Khí | Mật độ, mol/L | $p_3$ trong bình điểm ba, bar | $p$ trong bể kim loại, bar |
| --- | --- | --- | --- |
| helium | 0,01 | 0,2271449 | 0,4199913 |
| helium | 0,02 | 0,4543441 | 0,8400749 |
| helium | 0,03 | 0,6815976 | 1,260251 |
| helium | 0,04 | 0,9089054 | 1,680520 |
| nitơ | 0,01 | 0,2270958 | 0,4200183 |
| nitơ | 0,02 | 0,4541451 | 0,8401782 |
| nitơ | 0,03 | 0,6811480 | 1,260480 |
| nitơ | 0,04 | 0,9081047 | 1,680924 |
| carbon dioxide | 0,01 | 0,2267779 | 0,4198233 |
| carbon dioxide | 0,02 | 0,4528739 | 0,8393985 |
| carbon dioxide | 0,03 | 0,6782886 | 1,258726 |
| carbon dioxide | 0,04 | 0,9030228 | 1,677807 |

**Việc của bạn.**

1. **Các tỉ số.** Tính $p/p_3$ cho từng hàng, lấy năm chữ số thập phân.
2. **Hình vẽ.** Vẽ các tỉ số theo mật độ, như trong @fig:zer-lab-page. Các điểm của carbon dioxide đã có sẵn ở đó. Kẻ đường thẳng tốt nhất cho mỗi khí và đi theo nó đến mật độ bằng không.
3. **Nhiệt độ.** Dùng @eq:zer-gas-thermometer. Cho kết quả bằng K và bằng °C.
4. **Tên của kim loại.** Các kim loại tinh khiết đông đặc ở những nhiệt độ cố định: indium ở 429,7485 K, thiếc ở 505,078 K và kẽm ở 692,677 K [@bipm2018]. Đây là kim loại nào?
5. **Một bình thôi.** Nhiệt độ sai bao nhiêu nếu bạn tin vào chỉ một bình carbon dioxide ở 0,04 mol/L? Còn nếu là một bình helium?
6. **Một áp kế thật.** Bảng tiếp theo lại là nitơ. Lần này áp kế chỉ bốn chữ số thập phân, và mỗi số chỉ có một sai số ngẫu nhiên khoảng 0,0002 bar. Hãy tính bốn tỉ số và nhiệt độ mà mỗi bình cho. Bây giờ bình nào tốt nhất?

| Mật độ của nitơ, mol/L | $p_3$, mô phỏng, bar | $p$, mô phỏng, bar |
| --- | --- | --- |
| 0,01 | 0,2273 | 0,4199 |
| 0,02 | 0,4543 | 0,8402 |
| 0,03 | 0,6814 | 1,2606 |
| 0,04 | 0,9081 | 1,6813 |

::: figure fig:zer-lab-page {fig=p3-01-lab-page-gas-thermometer width=0.97}
Trang giấy của bạn. Bốn điểm của carbon dioxide đã ở đúng chỗ, tám điểm còn lại là việc của bạn. Ba đường sẽ gặp mép trái ở đâu?
:::

:::

## Công thức cho độ không đảm bảo

Nếu mỗi áp suất có độ không đảm bảo $u$ thì tỉ số $Q = p/p_3$ có
$$ u(Q) = Q\sqrt{\left(\frac{u}{p_3}\right)^2 + \left(\frac{u}{p}\right)^2}. $$ {#eq:zer-lab-doubt}
Sai số của áp kế thì như nhau, dù khí loãng hay đặc. Nhưng ở khí loãng, nó chiếm một phần lớn hơn của một áp suất nhỏ.

## So sánh

Hãy làm xong phần của bạn trước đã. Một chương trình đã làm đúng các bước ấy và tìm ra những con số dưới đây.

- **Các tỉ số.** Helium có 1,84900; 1,84898; 1,84897 và 1,84895. Nitơ có 1,84952; 1,85002; 1,85052 và 1,85102. Carbon dioxide có 1,85125; 1,85349; 1,85574 và 1,85799.
- **Điểm cuối của các đường.** Helium và nitơ gặp mép trái ở 1,84902, carbon dioxide ở 1,84900.
- **Nhiệt độ.** $1{,}84902 \times \qty{273.16}{K} = \qty{505.08}{K}$, tức là 231,93 °C.
- **Kim loại** là thiếc. Chúng tôi đã chọn bể này, nên đây không phải là một phát hiện. Nó cho thấy quy tắc vẫn dùng được ở xa nước đến thế.
- **Một bình thôi.** Carbon dioxide ở 0,04 mol/L cho 507,53 K, thừa 2,5 K. Helium ở cùng mật độ cho 505,06 K, chỉ thiếu 0,02 K.

**Áp kế thật.** Bây giờ bốn bình nitơ cho các nhiệt độ sau (@fig:zer-lab-gauge):

| Mật độ, mol/L | $p/p_3$ | $T$, K | Độ không đảm bảo do áp kế, K | Sai số vì khí không lí tưởng, K |
| --- | --- | --- | --- | --- |
| 0,01 | 1,8473 | 504,6 | 0,5 | +0,14 |
| 0,02 | 1,8494 | 505,2 | 0,25 | +0,27 |
| 0,03 | 1,8500 | 505,4 | 0,17 | +0,41 |
| 0,04 | 1,8514 | 505,7 | 0,13 | +0,55 |

::: figure fig:zer-lab-gauge {fig=p3-01-lab-gauge-and-line width=0.82}
Bốn số đo mô phỏng với nitơ và độ không đảm bảo của chúng. Khí loãng có thanh dài, khí đặc có thanh ngắn nhưng nằm sai chỗ. Quy tắc của khí loãng bảo bạn đi đến mép trái, mà ở đó đường thẳng lại kém chắc chắn nhất.
:::

Hai sai số kéo về hai phía. Khí loãng gần như lí tưởng, nhưng áp kế khó mà đọc được nó. Khí đặc thì dễ đọc, và nó sai một lượng mà ta biết là thuộc loại gì. Đường thẳng qua cả bốn điểm, trong đó bình có độ không đảm bảo nhỏ được tính nặng hơn (trọng số $1/u^2$ cho độ không đảm bảo $u$), cho 504,4 K với độ không đảm bảo 0,4 K. Nếu bốn điểm được tính như nhau, bạn được 504,3 K và 0,5 K. Với đường thứ nhất, giá trị thật cách xa 1,7 lần độ không đảm bảo. Chuyện như vậy xảy ra trong khoảng một trên mười một trường hợp, và chẳng ai làm sai điều gì.

**Điều gì giúp được?** Ba điều. Đọc mỗi bình nhiều lần. Làm một áp kế tốt hơn. Hoặc dùng helium. Đường của nó gần như nằm ngang, nên bạn chẳng cần đi đến tận mép trái: một bình ở 0,04 mol/L chỉ sai 0,02 K vì chất khí và 0,13 K vì áp kế của ta. Thang năm 1990 dùng một nhiệt kế khí cho khoảng từ 3 K đến 24,6 K, và nó chứa helium [@bipm2018].

**Điều ta không được nói.** Bài thực hành này không chứng minh rằng mọi chất khí khớp nhau ở mật độ bằng không. Các phương trình đứng sau bảng thứ nhất đã được xây dựng như thế (@rem:zer-honest-table). Nó cho thấy một người đọc cẩn thận lấy ra được bao nhiêu điều từ mười hai cặp số, và chỗ không chắc chắn từ đâu đến.

## Thay đổi một điều

- Chỉ dùng hai bình nitơ đặc nhất trong bảng thứ hai và kẻ đường thẳng qua chúng. Nó gặp mép trái ở đâu? Chúng tôi được 504,2 K với độ không đảm bảo 0,8 K, kém chắc chắn gấp đôi so với bốn bình.
- Áp kế lúc nào cũng chỉ thừa 0,0005 bar. Bình nào bị ảnh hưởng nặng nhất? Đi theo đường thẳng đến mật độ bằng không có giúp được gì không?
- Thư mục `data/P3/gas-thermometer/extract/` có cùng mười hai bình ấy trong một bể thứ ba, nước sôi ở 1,01325 bar. Các con số của nó thuộc về bảng ở @sec:zer-bulb. Hãy làm lại với khí thứ nhất và so các tỉ số của bạn với bảng ấy.
