---
title: Bài tập
source: content/P4-chemical-kinetics/13-faster-than-mixing/exercises.md
source_hash: d1a74acc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Ở đâu không nói gì khác thì nhiệt độ là 25 °C.

## Những bước đầu tiên

::: exercise exr:jum-length-to-time {level=1 kind=computation views=true}
Một hỗn hợp chạy với 12 m/s qua một ống. Màu của nó nhạt dần theo một phản ứng bậc 1 có chu kì bán huỷ 2,5 ms.

- *Kí hiệu:* ở cách bộ trộn 0,60 cm, 3,0 cm và 9,0 cm, hỗn hợp bao nhiêu tuổi? Ở đó còn lại phần nào của màu?
- *Điều bạn thấy:* bạn đứng trước ống suốt một giờ. Trong thời gian ấy, ở dấu 3,0 cm có gì thay đổi?
- *Các hạt:* một phân tử đi qua cả ba dấu. Nó "thấy" gì của phản ứng, và bạn thấy gì của phân tử ấy?
:::

::: exercise exr:jum-both-constants {level=1 kind=computation}
Với $\ce{A + B <=> C}$, có người tìm được các thời gian sau đây sau một cú đẩy nhỏ:

| $[\mathrm{A}] + [\mathrm{B}]$, mmol/L | 0,20 | 0,50 | 1,0 | 2,0 |
| --- | --- | --- | --- | --- |
| $\tau$, µs | 1250 | 800 | 500 | 286 |

Hãy tìm $k_1$, $k_{-1}$ và $K$. Nếu trong hỗn hợp hầu như không có A và B thì $\tau$ sẽ bằng bao nhiêu?
:::

::: exercise exr:jum-mirror {level=1 kind=computation}
Gương trong @fig:jum-mirror-on-a-rail phải dời bao xa để có độ trễ 5,0 ps? Bao xa để có 2,0 ns? Đường ray chỉnh được đến 1,0 µm. Bước nhỏ nhất của độ trễ là bao nhiêu?
:::

::: exercise exr:jum-dead-time {level=1 kind=estimation}
Một dụng cụ có thời gian chết 2,0 ms, và nó vẫn còn thấy tín hiệu khi chỉ còn 5 phần trăm lượng ban đầu. Hãy ước tính trước, rồi mới tính: với nó, bạn đo được hằng số tốc độ bậc 1 lớn nhất là bao nhiêu? Với hằng số nào thì một nửa phản ứng bị giấu đi? Một trang quảng cáo ghi "dùng cho các phản ứng đến 10 000 mỗi giây". Bạn hỏi người bán điều gì?
:::

## Hai ý cùng một lúc

::: exercise exr:jum-dimer {level=2 kind=derivation}
Hai phân tử giống nhau kết hợp, $\ce{2A <=> A2}$. Chiều thuận có tốc độ $k_1[\mathrm{A}]^2$ và chiều nghịch $k_{-1}[\mathrm{A2}]$.

- *(a)* Gọi $x$ là khoảng cách của [A] đến trạng thái nghỉ mới. Khi ấy $[\mathrm{A2}]$ cách trạng thái nghỉ của nó bao nhiêu?
- *(b)* Hãy chứng tỏ rằng $1/\tau = 4k_1[\mathrm{A}] + k_{-1}$ khi cú đẩy nhỏ. Số 4 từ đâu ra?
- *(c)* @fig:jum-problem-dimer có bốn bản ghi. Hãy đọc bốn thời gian, vẽ đường thẳng, và tìm cả hai hằng số.
:::

::: figure fig:jum-problem-dimer {fig=p4-13-problem-dimer width=0.8}
Khoảng cách đến trạng thái nghỉ sau một cú đẩy, cho bốn lượng A lúc nghỉ: 10, 20, 40 và 80 µmol/L. Các hằng số tự đặt ra, các đường cong tính ra.
:::

::: exercise exr:jum-warm-water {level=2 kind=data}
Tích số ion của nước, viết bằng $\mathrm{p}K_\mathrm{w}$, ở 0,1 MPa [@iapws2024]:

| Nhiệt độ, °C | 0 | 25 | 50 | 75 | 100 |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{p}K_\mathrm{w}$ | 14,95 | 13,99 | 13,26 | 12,70 | 12,25 |

- *(a)* Hãy tính $[\ce{H+}]$ trong nước tinh khiết ở mỗi nhiệt độ.
- *(b)* Giả sử $k_1 = 1{,}4 \times 10^{11}$ L/(mol s) ở mọi nhiệt độ. Khi ấy $\tau$ bằng bao nhiêu?
- *(c)* Hằng số ấy không giữ nguyên. Khi nước ấm lên, nó thay đổi theo chiều nào, và điều này làm gì với các con số của bạn ở câu (b)?
- *(d)* Nước ở 100 °C có nhiều $\ce{H+}$ hơn nước ở 25 °C. Nó có phải là acid không?
:::

::: exercise exr:jum-size-of-push {level=2 kind=derivation views=true}
Hãy lấy trường hợp khó của @ex:jum-how-small, $[\mathrm{A}] = [\mathrm{B}] = K_\mathrm{d}$ lúc nghỉ.

- *Kí hiệu:* viết @eq:jum-with-the-square cho trường hợp này, chỉ dùng $k_1$ và $K_\mathrm{d}$. Cú đẩy được phép lớn đến đâu, tính bằng phần trăm của [A], nếu bình phương phải nhỏ hơn 2 phần trăm của số hạng thứ nhất?
- *Các hạt:* cú đẩy để lại quá nhiều A và B. Vì sao chúng trở về nhanh hơn một chút so với điều hàm mũ nói? Còn nếu cú đẩy để lại quá ít cả hai?
- *Điều bạn thấy:* có người khớp một hàm mũ với nửa đầu của đường cong và một hàm mũ khác với nửa cuối. Phép khớp nào cho $\tau$ của định luật?
:::

::: exercise exr:jum-silent {level=2 kind=context}
Bốn hỗn hợp ở trạng thái nghỉ đang chờ một cú nhảy nhiệt độ. Với mỗi hỗn hợp, hãy nói bản ghi sẽ trông ra sao, và bạn sẽ thử cách nào thay cho nó.

- *(a)* Phản ứng không toả nhiệt cũng không thu nhiệt. Sản phẩm của nó màu xanh lam, mọi thứ khác không có màu.
- *(b)* Phản ứng toả nhiều nhiệt. Trong đó không có gì có màu, và không có gì mang điện tích.
- *(c)* Phản ứng toả nhiều nhiệt, sản phẩm màu vàng, và lúc nghỉ thì 99,99 phần trăm là sản phẩm.
- *(d)* Phản ứng toả nhiệt, hai ion kết hợp thành một phân tử trung hoà, và lúc nghỉ thì một nửa số chúng đã kết hợp.
:::

::: exercise exr:jum-two-parents {level=2 kind=data}
Sau một chớp sáng, hai dải mới hiện ra. Độ cao của chúng:

| Thời gian, µs | 0 | 1 | 2 | 3 | 4 | 6 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dải 1 | 60 | 36 | 22 | 13 | 8 | 3 | 0 | 0 | 0 | 0 |
| Dải 2 | 20 | 34 | 42 | 46 | 47 | 46 | 39 | 24 | 14 | 9 |

- *(a)* Hãy vẽ cả hai đường cong. Dải 1 giảm với thời gian nào? Ở đoạn cuối, dải 2 giảm với thời gian nào?
- *(b)* Có người nói: "Dải 1 biến thành dải 2." Con số nào trong bảng hợp với câu ấy, con số nào không?
- *(c)* Hãy kể một câu chuyện có hai cha mẹ hợp với tất cả. Thí nghiệm nào có thể chứng tỏ là bạn sai?
:::

::: exercise exr:jum-five-marks {level=2 kind=data}
Trong một dòng chảy với 8,0 m/s, tín hiệu của chất A được đọc ở năm dấu. Chất lỏng có A, trước bộ trộn và pha loãng như ở trong ống, có tín hiệu 100.

| Dấu, cm | 1,0 | 2,0 | 4,0 | 6,0 | 8,0 |
| --- | --- | --- | --- | --- | --- |
| Tín hiệu | 62,3 | 48,5 | 29,4 | 17,9 | 10,8 |

- *(a)* Hãy đổi các dấu thành thời gian, và vẽ logarit của tín hiệu. Đó có phải là một phản ứng bậc 1 duy nhất không? $k$ bằng bao nhiêu?
- *(b)* Hãy kéo đường thẳng ngược về thời điểm không. Bạn tìm được gì, và bạn đã chờ đợi gì?
- *(c)* Có hai câu chuyện cho phần còn thiếu: một phản ứng thứ hai nhanh hơn, hoặc một bộ trộn dài hơn trong bản vẽ. Bạn được phép thay đổi tốc độ của dòng chảy. Mỗi câu chuyện báo trước điều gì cho 4,0 m/s?
:::

::: exercise exr:jum-ph-and-tau {level=2 kind=computation views=true}
$\ce{H+}$ và $\ce{OH-}$ tìm thấy nhau với $1{,}4 \times 10^{11}$ L/(mol s).

- *Kí hiệu:* hãy tính $\tau$ trong nước có pH 4, 6, 7, 8 và 10. Bỏ $k_{-1}$ đi, và lấy $K_\mathrm{w} = 1{,}0 \times 10^{-14}$.
- *Điều bạn thấy:* hãy phác $\log\tau$ theo pH. Đỉnh ở đâu, và vì sao đường cong giống nhau ở hai bên?
- *Các hạt:* ở pH 4, cú đẩy tạo thêm một $\ce{H+}$ và một $\ce{OH-}$. Trong hai ion ấy, ion nào tìm được bạn cặp ngay, và bạn cặp của nó là những ai?
:::

## Cho một buổi tối dài

::: exercise exr:jum-two-steps {level=3 kind=derivation}
Sau lần gặp là một giai đoạn thứ hai, chậm hơn: $\ce{A + B <=> C}$, rồi $\ce{C <=> D}$, với $k_1$, $k_{-1}$ rồi $k_2$, $k_{-2}$. Giai đoạn thứ nhất nhanh đến mức nó đã trở lại trạng thái nghỉ trước khi giai đoạn thứ hai kịp nhúc nhích. Viết $S = [\mathrm{A}] + [\mathrm{B}]$ lúc nghỉ và $K_\mathrm{d} = k_{-1}/k_1$.

- *(a)* Một cú đẩy cho hai thời gian. Thời gian thứ nhất là của @eq:jum-relaxation. Hãy chứng tỏ rằng thời gian thứ hai là
$$ \frac{1}{\tau_2} = k_2\,\frac{S}{S + K_\mathrm{d}} + k_{-2}. $$
- *(b)* Hãy vẽ $1/\tau_2$ theo $S$. Giá trị của nó gần $S = 0$ là bao nhiêu, và khi $S$ lớn là bao nhiêu? Bạn đã thấy đường cong này ở đâu?
- *(c)* $k_1 = 1{,}0 \times 10^{8}$ L/(mol s), $k_{-1} = 1{,}0 \times 10^{4}$, $k_2$ = 400 và $k_{-2}$ = 100 mỗi giây. Hãy tính cả hai thời gian cho $S$ = 0,10 và 0,40 mmol/L. Gọi giai đoạn thứ nhất là nhanh thì có thoả đáng không?
:::

::: exercise exr:jum-large-push {level=3 kind=derivation}
Ở đây cú đẩy không nhỏ. Bạn giữ bình phương trong @eq:jum-with-the-square:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -\frac{x}{\tau} - k_1x^2. $$

- *(a)* Đặt $u = 1/x$, và tìm phương trình cho $u$. Đó là một phương trình bạn giải được.
- *(b)* Hãy chứng tỏ rằng
$$ x = \frac{x_0\,e^{-t/\tau}}{1 + k_1x_0\tau\left(1 - e^{-t/\tau}\right)}. $$
- *(c)* Hãy dùng nó để kiểm tra bốn con số của @ex:jum-how-small. Sau một cú đẩy 100 phần trăm, còn lại bao nhiêu ở $t = \tau$?
- *(d)* Ở những thời điểm muộn, đường cong trông ra sao? Từ đó suy ra điều gì cho một người chỉ tạo được những cú đẩy lớn?
:::

::: exercise exr:jum-choose {level=3 kind=context}
Bốn phản ứng đến phòng thí nghiệm của bạn. Với mỗi phản ứng, hãy nói bạn chọn phương pháp nào, cái gì khởi động phản ứng, cái gì cho biết thời gian, và *một* con số nào bạn phải hỏi trước khi nhận lời.

- *(a)* Hai chất lỏng trong suốt cho một chất lỏng màu vàng. Sau năm phút thì được một nửa.
- *(b)* Một enzyme gặp bạn cặp của nó, và một ánh phát ra tắt đi. Việc này mất khoảng 20 ms. Có một miligam enzyme.
- *(c)* Hai ion kết hợp rồi rời nhau, mỗi bên một nửa. Một dụng cụ trộn không cho thấy gì: ở lần nhìn đầu tiên, hỗn hợp luôn đã ở trạng thái nghỉ.
- *(d)* Một liên kết mở ra sau khi nhận ánh sáng, và các mảnh có màu khác. Một đèn chớp cho thấy các mảnh ngay lập tức, và không bao giờ cho thấy phân tử ở giữa.
:::

::: exercise exr:jum-next-flash {level=3 kind=context}
Một chớp sáng đi qua dung dịch của một chất màu tự đặt ra, chất Q. Ngay lập tức có một dải ở 600 nm, và nó giảm với 3 µs. Một dải ở 480 nm tăng với 3 µs rồi ở lại lâu. Một người bạn viết: "Q mở ra, dạng mở X hấp thụ ở 600 nm, và X biến thành P ở 480 nm."

Có ba câu chuyện khác. X gặp một X thứ hai, và P là một cặp. X gặp oxygen của không khí. X là Q có nhiều năng lượng và rơi trở lại thành Q, còn P đến từ một thứ khác. Bạn được làm thêm ba thí nghiệm với chớp sáng. Hãy lập kế hoạch cho chúng. Với mỗi thí nghiệm, hãy viết điều mà mỗi câu chuyện trong bốn câu chuyện báo trước. Bạn làm thí nghiệm nào đầu tiên, và vì sao? Đến cuối, bạn vẫn chưa biết điều gì?
:::
