---
title: Những phân tử tách ra
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/05-molecules-that-fall-apart.md
source_hash: 9c1e03ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Hơi iodine có màu tím. Làm nó đủ nóng thì các phân tử vỡ ra: $\ce{I2 <=> 2 I}$. Liên kết ấy tốn 149 kJ/mol. Ở 1000 K, đó là 18 lần $RT$, và thừa số Boltzmann là $1{,}7\times10^{-8}$. Một phân tử như thế có bao giờ vỡ ra không?

## Cái giá và con số {#sec:keq-price-number}

Hãy đếm những cái ghế ở cả hai vế, như trong @eq:keq-chairs.

::: example ex:keq-iodine-atoms (Iodine ở 1000 K)
*Một nguyên tử.* $\Lambda = \qty{4.90}{pm}$, và chỗ rộng ở 1 bar là $kT/p^\circ = \qty{1.381e-25}{m^3}$. Vậy có $1{,}173\times10^9$ trạng thái bay. Mức thấp nhất của nguyên tử iodine có bốn trạng thái của các electron. Gộp lại là $4{,}69\times10^9$.

*Một phân tử.* Nó nặng gấp đôi, nên $\Lambda = \qty{3.47}{pm}$, và có $3{,}32\times10^9$ trạng thái bay. Chuyển động quay cho 9313 và dao động cho 3,78. Với các hiệu chỉnh cho một liên kết không phải là lò xo, tích của chúng là 36 080. Gộp lại là $1{,}197\times10^{14}$.

*Hằng số.* Hai nguyên tử ở một vế, một phân tử ở vế kia:
$$ K = \frac{(\qty{4.69}{}\times10^9)^2}{\qty{1.197}{}\times10^{14}}\times\qty{1.68}{}\times10^{-8} = \qty{1.84}{}\times10^5\times\qty{1.68}{}\times10^{-8} = \qty{3.1}{}\times10^{-3}. $$

*Nhìn lại.* Một phân tử có nhiều trạng thái hơn một nguyên tử, nhiều hơn hẳn. Nhưng có *hai* nguyên tử, và mỗi nguyên tử ở đâu trong bình cũng được. Vậy cặp nguyên tử có số trạng thái gấp $1{,}8\times10^5$ lần phân tử. Đó là con số chống lại cái giá.
:::

::: figure fig:keq-price {fig=p6-07-price-and-number width=1}
Iodine ở 1000 K. Đi xuống là cái giá của liên kết, một thừa số 60 triệu chống lại các nguyên tử. Đi lên là số trạng thái mở, một thừa số 184 000 ủng hộ chúng. Phần còn lại là hằng số.
:::

Như thế là bao nhiêu phần của các phân tử? Giả sử một phần $x$ đã tách ra, ở áp suất chung $p$. Từ một mol còn lại $1-x$, và có $2x$ nguyên tử, nên các áp suất là $\frac{1-x}{1+x}\,p$ và $\frac{2x}{1+x}\,p$. Vậy
$$ K = \frac{4x^2}{1-x^2}\,\frac{p}{p^\circ}, \qquad x = \sqrt{\frac{K}{K + 4p/p^\circ}}. $$ {#eq:keq-share-split}
Ở 1000 K và 1 bar, $x$ là 0,028. Cứ một trăm phân tử thì ba phân tử đã tách. Ở 1600 K thì cứ ba phân tử có hai.

::: figure fig:keq-iodine-share {fig=p6-07-iodine-falls-apart width=1}
Phần phân tử iodine đã tách, từ 600 đến 1600 K, ở ba áp suất. Số tính ra.
:::

## Có thật thế không? {#sec:keq-quartz}

Năm 1910, G. Starck và Max Bodenstein đo khối lượng riêng của hơi iodine nóng trong một cái bình thạch anh. Khi các phân tử tách ra, số hạt nhiều lên và áp suất tăng. Hai năm sau, một cuốn sách bảng số in các hằng số của họ [@tablesannuelles1912]. Chúng tôi đã đổi atmosphere của sách ra bar.

| °C | 800 | 900 | 1000 | 1100 | 1200 |
| --------------- | -----: | -----: | -----: | -----: | -----: |
| đo năm 1910 | 0,0116 | 0,0480 | 0,167 | 0,499 | 1,25 |
| các tổng của chúng tôi | 0,0110 | 0,0479 | 0,166 | 0,484 | 1,22 |
| của chúng tôi : đo được | 0,95 | 1,00 | 0,99 | 0,97 | 0,98 |

Table: Hằng số của $\ce{I2 <=> 2 I}$ với áp suất chuẩn 1 bar.

Trong bảng này, hằng số tăng gấp trăm lần, mà hai dòng không lệch nhau quá 5 %. Đó có phải là một phép thử không? Lần này thì phải, và là một phép thử sạch. Khối lượng, chuyển động quay và dao động đến từ ánh sáng. Cái sàn cũng thế: các vạch của iodine dồn sát lại về phía một giới hạn, và giới hạn ấy là năng lượng làm phân tử vỡ ra [@huberherzberg2026]. Dòng số đo đến từ một áp suất trong thạch anh. Hai bên không biết gì về nhau.

## Vì sao vật nóng thì tách ra {#sec:keq-hot-apart}

::: figure fig:keq-why-apart {fig=p6-07-why-hot-things-fall-apart width=1}
Hai logarit của iodine theo nhiệt độ. Cái giá $D_0/(RT)$ giảm xuống. Logarit của số trạng thái hầu như không nhúc nhích. Ở chỗ hai đường cắt nhau, $K$ bằng 1.
:::

@fig:keq-why-apart kể cả câu chuyện bằng hai đường. Số trạng thái ít thay đổi: từ $1{,}3\times10^5$ ở 600 K đến $2{,}4\times10^5$ ở 1600 K. Cái giá, tính theo đơn vị $RT$, giảm như $1/T$. Ở 1450 K hai bên bằng nhau, và ở đó $K = 1$. *Phân tử vỡ không phải vì nhiệt giằng xé nó. Nó vỡ vì mỗi độ làm cái giá nhỏ đi, còn vô số trạng thái của hai nguyên tử tự do thì vẫn chờ sẵn từ đầu.*

Chúng tôi đã làm như thế cho $\ce{Cl2}$, $\ce{H2}$, $\ce{O2}$ và $\ce{N2}$. Khi một nửa số phân tử đã tách ở 1 bar, tỉ số của các trạng thái nằm giữa $10^5$ và $10^7$, còn $D_0/(RT)$ nằm giữa 12 và 16. Vậy một liên kết 149 kJ/mol chịu thua ở gần 1480 K, và một liên kết 942 kJ/mol ở gần 7200 K. Quy tắc này thô, nhưng chỉ cần một con số.

::: figure fig:keq-heat-iodine {fig=p6-07-heat-the-iodine width=1 interactive=heat-the-iodine}
Hơi iodine ở 1000, 1200 và 1400 K, dưới áp suất 0,1 bar. Lúc đầu có năm mươi phân tử. Xanh: còn nguyên. Nâu: đã tách. Trong hình động, bạn chọn nhiệt độ và áp suất.
:::

Còn áp suất? @eq:keq-share-split có nó dưới dấu căn. Áp suất thấp cho mỗi hạt nhiều chỗ hơn. Hai nguyên tử tự do được lợi hai lần, còn phân tử được lợi một lần. Vậy khí loãng thì tách ra sớm hơn.

::: check chk:keq-low-pressure
Hơi iodine ở 1000 K nằm trong một xi lanh dưới áp suất 1 bar (@fig:keq-check-low). Người ta kéo pit tông ra từ từ cho đến khi áp suất là 0,01 bar, còn nhiệt độ giữ nguyên. *(a)* Số nguyên tử tăng, giảm hay giữ nguyên? *(b)* $K$ thì sao? *(c)* Phần phân tử đã tách thì sao?
:::

::: figure fig:keq-check-low {fig=p6-07-check-low-pressure width=1}
Cùng lượng iodine ấy ở 1 bar, và sau khi pit tông đã dời chỗ. Chỉ hình thứ nhất có vẽ các nguyên tử. Trong hình thứ hai phải có gì?
:::
