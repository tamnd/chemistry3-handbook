---
title: Phép thử bằng ánh sáng
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/06-the-test-with-light.md
source_hash: 5ab9da0e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến hàng còn trống. Khi electron rơi từ một mức cao xuống một mức thấp hơn, một photon mang phần chênh lệch đi (@eq:lin-jump trong P1). Các vạch nhìn thấy được đều kết thúc ở mức $n = 2$ (@fig:hat-three-views-hydrogen-line). Vậy vạch đỏ có năng lượng
$$ E_3 - E_2 = \qty{13.606}{eV}\times\left(\frac14 - \frac19\right) = \qty{1.8897}{eV}, $$
và bước sóng của nó là $1239{,}84/1{,}8897 = 656{,}11$ nm. Bước sóng đo được là 656,46 nm.

::: figure fig:hat-three-views-hydrogen-line {fig=q1-05-three-views-hydrogen-line width=1}
Vạch đỏ, nhìn theo ba cách. Bạn thấy gì, trạng thái của electron trước và sau, và hai mức với photon ở giữa. Hai đám mây vẽ trên cùng một thang, trạng thái 3p ở bên trái và 2s ở bên phải.
:::

Gần rồi. Nhưng đã tốt chưa? Hai số lệch nhau 0,35 nm, 1 phần trong 1900. Một cách tử nhìn ra điều này dễ dàng. Mà lí thuyết thì chính xác: ta không làm một phép gần đúng nào trong phương trình. Vậy phải có cái gì đó sai trong *bài toán*. Đó là cái gì?

## Cả hai cùng chuyển động {#sec:hat-both-move}

Ta đã giữ chặt hạt nhân. Thật ra không có gì giữ nó cả. Khi một em bé và một người lớn nắm tay nhau quay tròn, cả hai đều đi vòng quanh, em bé trên một vòng tròn lớn, người lớn trên một vòng tròn nhỏ. Ở đây proton là người lớn, nặng gấp 1836 lần bạn của nó (@fig:hat-both-partners-move).

::: figure fig:hat-both-partners-move {fig=q1-05-both-partners-move width=0.85}
Hai vật đi vòng quanh tâm chung của chúng. Ở đây khối lượng là 1 và 4 để bạn nhìn thấy được. Các vòng tròn rỗng là vị trí của chúng một lát trước đó. Với electron và proton, vòng tròn nhỏ sẽ nhỏ hơn vòng tròn lớn 1836 lần.
:::

::: derivation der:hat-reduced-mass (Hai vật chuyển động là một) {lean="none: một tổng của hai năng lượng"}
Cả nguyên tử thì đứng yên. Khi ấy hai động lượng bằng nhau và ngược chiều, và cùng có một độ lớn $p$. Năng lượng chuyển động là
$$ \frac{p^2}{2m_\mathrm{e}} + \frac{p^2}{2m_\mathrm{N}} = \frac{p^2}{2}\left(\frac1{m_\mathrm{e}} + \frac1{m_\mathrm{N}}\right), $$
trong đó $m_\mathrm{N}$ là khối lượng của hạt nhân. Nó trông như năng lượng của *một* vật có khối lượng $m_\mathrm{r}$, với $1/m_\mathrm{r} = 1/m_\mathrm{e} + 1/m_\mathrm{N}$. Lực hút chỉ phụ thuộc vào khoảng cách giữa hai vật. Vậy mọi điều ta đã làm trong chương này vẫn đúng, với $r$ là khoảng cách từ vật này đến vật kia và $m_\mathrm{r}$ thay cho $m_\mathrm{e}$.
:::

::: definition def:hat-reduced-mass (Khối lượng rút gọn) {lean="none: một định nghĩa"}
**Khối lượng rút gọn** của hai vật có khối lượng $m_1$ và $m_2$ là
$$ m_\mathrm{r} = \frac{m_1m_2}{m_1 + m_2}. $$ {#eq:hat-reduced-mass}
Nó luôn nhỏ hơn khối lượng nhỏ hơn trong hai khối lượng ấy.
:::

Năng lượng trong @eq:hat-levels có thừa số $m_\mathrm{e}$. Vậy mỗi mức, và cùng với nó mỗi vạch, được nhân với
$$ \frac{m_\mathrm{r}}{m_\mathrm{e}} = \frac{1}{1 + m_\mathrm{e}/m_\mathrm{p}} = \frac{1}{1 + 1/\qty{1836.153}{}} = \qty{0.999456}{} . $$ {#eq:hat-mass-factor}
Các mức nhích lên một chút. Thay vì 13,6057 eV, hydrogen có 13,5983 eV, và cái giá đo được của electron là 13,5984 eV. Câu hỏi ở @sec:hat-test-one-s cũng đã có câu trả lời.

## Hàng đã đầy {#sec:hat-row-is-full}

::: example ex:hat-four-lines (Bốn vạch mà không cần đèn)
Mỗi vạch có năng lượng $13{,}59829\ \mathrm{eV}\times\left(\frac14 - \frac1{n^2}\right)$ và bước sóng $1239{,}8420\ \mathrm{eV\,nm}/E$.

| $n$ | $\frac14 - \frac1{n^2}$ | Năng lượng, eV | Tính ra, nm | Đo được, nm | Hiệu, nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 5/36 | 1,88865 | 656,470 | 656,463 | 0,007 |
| 4 | 3/16 | 2,54968 | 486,274 | 486,269 | 0,005 |
| 5 | 21/100 | 2,85564 | 434,173 | 434,169 | 0,004 |
| 6 | 2/9 | 3,02184 | 410,294 | 410,290 | 0,004 |

Các giá trị đo được là trong không gian trống [@kramida2024]. Cả bốn vạch khớp nhau đến 1 phần trong 100 000.
:::

::: figure fig:hat-computed-over-measured {fig=q1-05-computed-over-measured width=1}
Hàng trống ở trang mở đầu đã đầy. Bên trên là các vạch đo được. Bên dưới là các vạch tính từ điện tích và khối lượng của electron, khối lượng của proton và $\hbar$. Trên thang này, không mắt nào phân biệt được hai hàng.
:::

Hãy dừng lại ở đây một lát. Bạn đặt bốn hằng số vào một phương trình, và màu của một ngọn đèn hiện ra, đúng đến năm chữ số. Người ta đo các hằng số ấy, hoặc có thể đo chúng, bằng những thứ không phải là ánh sáng của hydrogen: bằng cuộn dây, bằng tinh thể, bằng những ion bay vòng tròn. Khi các nhà vật lí nói họ tin một phương trình, họ muốn nói điều này.

Cũng công thức ấy cho những vạch mà không mắt nào thấy. Các bước nhảy kết thúc ở $n = 1$ nằm trong vùng tử ngoại, các bước nhảy kết thúc ở $n = 3$ nằm trong vùng hồng ngoại (@fig:hat-series-of-hydrogen). Đó là công thức của Balmer và Rydberg (@eq:lin-rydberg), và hằng số của nó không còn là một món quà nữa. Nó là $R_\mathrm{H} = 13{,}5983\ \mathrm{eV}/hc = \qty{1.09678e7}{1/m}$.

::: figure fig:hat-series-of-hydrogen {fig=q1-05-series-of-hydrogen width=1}
Ba dãy vạch của hydrogen, tính bằng công thức. Mỗi dãy chen dần về một giới hạn, nơi electron đến từ rìa của nguyên tử: 91,2; 364,7 và 820,6 nm.
:::

::: pitfall pit:hat-air (Trong không khí hay trong không gian trống?)
P1 ghi 656,28 nm cho cùng vạch đỏ này. Đó không phải là lỗi. Trong không khí, ánh sáng đi chậm hơn, và sóng của nó ngắn hơn 3 phần trong 10 000. Phép tính cho bước sóng trong không gian trống. Với vạch đỏ, từ không gian trống sang không khí là một bước 0,18 nm. Quên bước ấy, bạn sẽ "tìm ra" một độ dịch lớn bằng độ dịch của mục sau.
:::

## Một người anh em nặng hơn {#sec:hat-heavier-brother}

Thừa số trong @eq:hat-mass-factor có chứa khối lượng của hạt nhân. Vậy một nguyên tử hydrogen có hạt nhân nặng hơn phải có những vạch khác, nhích một bước rất nhỏ về phía xanh lam.

Niels Bohr thấy điều này năm 1913, trong những tháng đầu tiên của lí thuyết của ông. Ở Cambridge, người ta gặp một hạt lạ có khối lượng 3, và ông tự hỏi đó có phải là một hydrogen nặng không. Ông tính độ dịch, 3,6 phần trong 10 000, rồi đi tìm nó. Ông không tìm thấy gì, và hình như vì thế mà ông không đăng ý tưởng này [@kragh2023]. Năm 1931, Harold Urey và các đồng nghiệp tìm một hạt nhân có khối lượng 2, ở những chỗ đã tính trước, và các vạch mờ nằm đúng ở đó. I1 kể câu chuyện ấy (@sec:hyd-urey).

::: example ex:hat-heavy-hydrogen (Vạch đỏ của deuterium)
Hạt nhân của deuterium (đơteri) nặng gấp 3670,483 lần electron [@codata2022]. Thừa số là $1/(1 + 1/3670{,}483) = 0{,}999\,727\,6$. Vậy
$$ E = \qty{13.605693}{} \times \qty{0.9997276}{} \times \frac5{36} = \qty{1.889165}{eV}, \qquad \lambda = \qty{656.291}{nm}. $$
Cũng phép tính ấy cho hydrogen 656,470 nm. Vạch của nguyên tử nặng ngắn hơn 0,179 nm, còn bước đo được là 0,181 nm.
:::

::: figure fig:hat-deuterium-beside-hydrogen {fig=q1-05-deuterium-beside-hydrogen width=0.95}
Vạch đỏ của hydrogen và của deuterium, đặt cạnh nhau. Thang đo được kéo giãn đến mức cả hình chưa rộng tới 1 nm. Bề rộng của các vạch do chúng tôi tự vẽ, không phải là kết quả đo.
:::

Hãy nghĩ xem điều gì vừa xảy ra. Electron không bao giờ va vào hạt nhân như trong một vụ va chạm, và hạt nhân nhỏ hơn nguyên tử một trăm nghìn lần. Thế mà màu của ánh sáng cho biết khối lượng của nó. Trong @lab:hat-the-heavy-line, bạn sẽ cân một hạt nhân bằng tám bước sóng.

## Phần còn sót lại {#sec:hat-left-over}

Hãy nhìn lại cột cuối của bảng trong @ex:hat-four-lines. Cả bốn hiệu đều dương. Một sai số ngẫu nhiên thì phải có cả hai dấu. Các vạch tính ra dài quá từ 9 đến 10 phần triệu (@fig:hat-rest-that-is-left), còn các vạch của deuterium thì dài quá từ 11 đến 13 phần triệu. Phương trình chưa xong. (Việc hai nguyên tử khác nhau không phải là vật lí. Mỗi vạch có nhiều phần nhỏ, và cơ sở dữ liệu lấy trung bình của chúng cho hydrogen theo một cách, cho deuterium theo một cách khác. Nếu chỉ lấy riêng một phần nhỏ thì hai nguyên tử có cùng phần còn sót, như @lab:hat-the-heavy-line cho thấy.)

::: figure fig:hat-rest-that-is-left {fig=q1-05-rest-that-is-left width=0.9}
Bước sóng tính ra trừ bước sóng đo được, với bốn vạch của hydrogen và của deuterium, tính bằng phần triệu. Các điểm không phân tán quanh số không.
:::

Còn thiếu cái gì? Phương trình của Schrödinger không biết đến thuyết tương đối. Electron của 1s chuyển động với chừng 1/137 tốc độ ánh sáng. Các hiệu ứng của thuyết tương đối đi theo bình phương của số này, tức là 53 phần triệu, và mỗi mức nhận một phần nào đó. Cỡ như thế là đúng. Electron còn có spin, và spin cũng làm các mức xê dịch chừng ấy. Q6 sửa cả hai. Với hoá học của các nguyên tử nhẹ, đúng đến 1 phần trong 100 000 là đủ tốt. Với vàng thì không, và ở đó, chính màu của kim loại đến từ hiệu ứng này.

::: check chk:hat-light
1. Trong @fig:hat-check-lines có bốn bước nhảy, từ a đến d. Bước nào cho vạch đỏ? Bước nào cho ánh sáng có bước sóng ngắn nhất?
2. Muon là một hạt giống electron, chỉ nặng gấp 207 lần. Bán kính của trạng thái 1s của một muon và một proton là chừng bao nhiêu?
3. Khối lượng rút gọn quan trọng hơn với hydrogen hay với $\ce{U^{91+}}$?
4. Cả bốn hiệu trong bảng có cùng một dấu. Vì sao điều này cho bạn biết nhiều hơn độ lớn của chúng?
:::

::: figure fig:hat-check-lines {fig=q1-05-check-lines width=0.8}
Dành cho câu hỏi thứ nhất. Bốn bước nhảy giữa các mức của hydrogen.
:::
