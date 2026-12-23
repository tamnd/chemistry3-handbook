---
title: Một độ dài trong ba bảng số
source: content/F1-mathematics-for-chemists/01-numbers-with-units/06-a-length-in-three-tables.md
source_hash: 5af634a4
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, một máy tính bỏ túi, một tờ giấy kẻ ô và khoảng 45 phút. Ở @sec:the-units-check-the-equation, đơn vị của $D$ đã cho ta một khoảng thời gian. Bây giờ nó cho bạn một độ dài. Bạn chưa biết đó là độ dài của cái gì, và vì thế đây mới là bài thực hành.

## Đoán trước đã {#sec:uni-lab-guess}

Khi nước ấm lên, có hai thứ thay đổi. Phân tử rời chỗ nhanh hơn, nên $D$ tăng. Và nước chảy dễ hơn, nên *độ nhớt* $\eta$ của nó giảm. Độ nhớt cho biết một chất lỏng đặc sánh đến mức nào: 0,89 mPa s với nước ở 25 °C, còn mật ong thì lớn hơn nhiều. Đơn vị của nó là pascal giây.

1. Từ 0 đến 100 °C, $D$ tăng 7,6 lần. $\eta$ sẽ giảm khoảng bao nhiêu lần: 2, 6 hay 50?
2. Từ $D$, $\eta$ và năng lượng $k_\mathrm{B}T$ của chuyển động hỗn loạn, có ghép được một độ dài không? Cả ba đều không phải là độ dài. Nếu được, nó dài cỡ nào: cỡ nguyên tử, cỡ vi khuẩn, hay cỡ bề dày sợi tóc?

::: lab lab:uni-hidden-length (Một độ dài từ ba bảng số) {kind=data data=water-diffusion}

**Các con số.** $D$ do một nhóm đo từ 0 đến 100 °C [@dietrich2018]. Độ nhớt tính từ một phương trình cho nước ở áp suất thường [@iapws2011]. Hằng số là $k_\mathrm{B} = 1{,}3806 \times 10^{-23}$ J/K.

| $t/\text{°C}$ | 0 | 10 | 25 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D/(10^{-9}\,\mathrm{m^2/s})$ | 1,130 | 1,536 | 2,296 | 3,240 | 4,772 | 6,582 | 8,623 |
| $\eta/(\mathrm{mPa\,s})$ | 1,792 | 1,306 | 0,890 | 0,653 | 0,466 | 0,354 | 0,282 |

**Việc của bạn.**

1. **Ba đơn vị.** Hãy viết đơn vị của $k_\mathrm{B}T$, $\eta$ và $D$ bằng kg, m và s. Một jun là $\mathrm{kg\,m^2/s^2}$, và một pascal là $\mathrm{kg/(m\,s^2)}$.
2. **Các số mũ.** Hãy tìm các số mũ $a$, $b$ và $c$ để $(k_\mathrm{B}T)^a\,\eta^b\,D^c$ là một độ dài. Bạn có một phương trình cho kg, một cho m và một cho s, như trong @fig:uni-match-powers. Có bao nhiêu nghiệm?
3. **Độ dài.** Hãy tính nó ở 25 °C. Cẩn thận với kelvin và với các luỹ thừa của mười trong tiêu đề.
4. **Cả bảy cột.** Hãy tính độ dài cho các cột còn lại. Vẽ nó theo $t$, với trục đứng bắt đầu từ số 0.
5. **Con số đứng trước.** Lí thuyết của Einstein cho một quả cầu nhỏ trong chất lỏng nói rằng $D = k_\mathrm{B}T/(6\pi\eta r)$ khi chất lỏng bám vào quả cầu. Khi chất lỏng trượt dọc theo quả cầu, thay $6\pi$ bằng $4\pi$ [@aitken2021]. Ở 25 °C bạn được hai bán kính nào? Hãy so với nước đá, trong đó tâm của hai phân tử cạnh nhau cách nhau 2,76 Å (@sec:axes-that-lean).
6. **Thử trong giá lạnh.** Nước sạch có thể vẫn lỏng ở rất xa dưới 0 °C. Ở −19,15 °C, độ nhớt của nó là 4,18 mPa s. Hãy dùng độ dài của bạn để dự đoán $D$. Làm xong rồi hãy đọc tiếp.

:::

Dừng lại ở đây cho đến khi bạn có một con số cho bước 6.

## So sánh {#sec:uni-lab-compare}

**Ba đơn vị.** $k_\mathrm{B}T$ có $\mathrm{kg\,m^2/s^2}$, $\eta$ có $\mathrm{kg/(m\,s)}$ và $D$ có $\mathrm{m^2/s}$.

**Các số mũ.** Kilôgam cho $a + b = 0$. Giây cho $-2a - b - c = 0$, và mét cho $2a - b + 2c = 1$. Từ hai phương trình đầu, $b = c = -a$. Khi đó phương trình thứ ba thành $2a + a - 2a = 1$, vậy $a = 1$. Có một nghiệm, và chỉ một:
$$ \ell = \frac{k_\mathrm{B}T}{\eta\,D}. $$ {#eq:uni-hidden-length}

**Độ dài.** Ở 25 °C
$$ \ell = \frac{\qty{1.3806e-23}{}\,\mathrm{J/K} \times \qty{298.15}{}\,\mathrm{K}}{\qty{0.890e-3}{}\,\mathrm{Pa\,s} \times \qty{2.296e-9}{}\,\mathrm{m^2/s}} = \qty{2.01e-9}{}\,\mathrm{m}. $$
Đó là hai nanômét, bằng bảy phân tử nước xếp thành hàng. Không cần kính hiển vi nào cả. Một nhóm đo xem phân tử rời chỗ nhanh đến mức nào, những người khác đo xem nước chảy dễ đến mức nào, và không ai đo một độ dài nào cỡ ấy.

**Cả bảy cột.** Kết quả là 1,86; 1,95; 2,01; 2,04; 2,07; 2,09 và 2,12 nm. Hãy nhìn @fig:uni-up-and-down. $D$ tăng 7,6 lần, $\eta$ giảm 6,4 lần, còn độ dài chỉ đổi 14 phần trăm.

::: figure fig:uni-up-and-down {fig=f1-01-up-and-down width=1 interactive=up-and-down}
Ba đại lượng của nước, mỗi đại lượng chia cho giá trị của nó ở 0 °C. Một đi lên, một đi xuống, còn độ dài ghép từ cả hai gần như đứng yên.
:::

Đơn vị không hứa điều này. Chúng chỉ nói: *nếu* ngoài $k_\mathrm{B}T$, $\eta$ và $D$ không còn gì tham gia, thì phải là phân số này. Còn chuyện phân số ấy gần như không đổi là do phép đo cho biết. Vậy trong khoảng nhiệt độ này, một thứ chi phối cả hai đại lượng: cái gì làm nước loãng ra thì cũng buông các phân tử của nước ra. Phần tăng chậm 14 phần trăm cũng là thật, vì các con số chính xác đến khoảng một phần trăm. Đó là phần ta đã bỏ qua.

**Con số đứng trước.** Với $6\pi$, bán kính là 0,107 nm, và với $4\pi$ là 0,160 nm. Một nửa khoảng cách giữa hai phân tử cạnh nhau trong nước đá là 0,138 nm, nằm giữa hai số ấy (@fig:uni-ball-sizes). Một nhóm khác đo $D$ từ 4 đến 60 °C, dùng $4\pi$ và tìm được 0,142 nm [@aitken2021]. Lí thuyết này được lập cho một quả cầu to hơn hẳn các phân tử của chất lỏng. Ở đây quả cầu *chính là* một trong các phân tử ấy. Kích thước ra đúng đến thế đã là hơn cả mong đợi.

::: figure fig:uni-ball-sizes {fig=f1-01-ball-sizes width=1}
Hai phân tử cạnh nhau trong nước đá, và hai quả cầu mà lí thuyết cho với một phân tử trong nước ở 25 °C, tất cả vẽ cùng một tỉ lệ.
:::

**Thử trong giá lạnh.** Với $\ell = 2{,}0$ nm, bạn được
$$ D = \frac{\qty{1.3806e-23}{} \times \qty{254.0}{}}{\qty{4.18e-3}{} \times \qty{2.0e-9}{}}\,\frac{\mathrm{m^2}}{\mathrm{s}} = \qty{0.42e-9}{}\,\frac{\mathrm{m^2}}{\mathrm{s}}. $$
Một nhóm đo được 0,438 với đơn vị $10^{-9}$ m²/s, độ không đảm bảo là 5 phần trăm [@dietrich2018]. Nếu lấy 1,9 nm, bạn được 0,44. Một độ dài tìm ra trong khoảng từ 0 đến 100 °C vẫn dùng được ở nơi thấp hơn đầu bảng 19 độ. @fig:uni-hidden-length có đủ hai mươi giá trị. Ở gần 0 °C, hai nhóm không khớp nhau lắm: $D$ là 1,13 ở 0 °C, và 1,05 ở nhiệt độ cao hơn một phần ba độ. Chênh lệch này lớn hơn sai số mà họ ghi. Gặp một bậc nhảy như thế, đừng vội lấy hoá học ra giải thích khi chưa hỏi mỗi nhóm đã đo bằng cách nào.

::: figure fig:uni-hidden-length {fig=f1-01-hidden-length width=1}
Độ dài $k_\mathrm{B}T/(\eta D)$ với nước, từ hai nhóm. Các điểm dưới 0 °C là của nước vẫn còn lỏng. Các thanh cho thấy độ không đảm bảo 5 phần trăm của nhóm thứ hai.
:::

## Điều bài thực hành này không nói được

Nó không cho bạn biết độ dài ấy *là gì*. Ta gọi nó là bán kính vì một lí thuyết bảo thế, và trong lí thuyết ấy có một con số đứng trước mà đơn vị không thấy. Nó cũng không nói quy tắc này đúng mãi. Một nhóm cho nước nóng chịu áp suất cao và thấy tích $\eta D$ thay đổi dù nhiệt độ giữ nguyên [@aitken2021]. Phép đo cho thấy được điều đó, đơn vị thì không.

Điều nó làm được là thế này. Khi gặp ba đại lượng mà không có lí thuyết nào, hãy hỏi chúng ghép thành độ dài, thời gian hay năng lượng nào. Việc ấy mất năm phút, và cho bạn biết phải tìm ở cỡ nào.
