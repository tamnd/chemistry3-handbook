---
title: Tốc độ là gì
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/01-what-a-rate-is.md
source_hash: 6dbc603d
translator: agent:vi-2026-12
reviewed_by: ""
---

Đồng hồ iodine chỉ cho bạn thấy một khoảnh khắc và giấu đi mọi điều trước đó. Vì vậy ta bắt đầu với một phản ứng cho thấy toàn bộ diễn biến của nó. Năm 1921, Farrington Daniels và Elmer Johnston nạp vào một bình thuỷ tinh một chất khí, dinitrogen pentoxide (đinitơ pentaoxit), $\ce{N2O5}$, và giữ bình ở \qty{55}{°C} trong bể nước [@daniels1921]. Khí này phân huỷ thành nitrogen dioxide (nitơ đioxit) và oxygen (oxi).

::: reaction rxn:fas-n2o5 (Dinitrogen pentoxide phân huỷ)
$$
\ce{2N2O5(g) -> 4NO2(g) + O2(g)}
$$
:::

Hai phân tử khí thành năm phân tử, nên áp suất trong bình kín tăng lên. Một áp kế theo dõi áp suất ấy. Các tác giả đánh dấu các số đo lên đồ thị, vẽ một đường cong qua chúng, rồi lấy các áp suất trong bảng của họ từ đường cong ấy. Từ mỗi áp suất, họ tính xem còn lại bao nhiêu $\ce{N2O5}$ (@sec:fas-gauge cho thấy vì sao việc này cần cẩn thận). Họ ghi lượng đó bằng một áp suất, tức áp suất của riêng khí này khi nó chiếm cả bình mà không có khí nào khác. Dưới đây là sáu trong 16 điểm của lần chạy 26. Đơn vị là milimét thuỷ ngân: \qty{1}{mmHg} bằng 133,322 Pa.

| Thời gian, phút | 3 | 6 | 9 | 12 | 22 | 30 |
| --- | --- | --- | --- | --- | --- | --- |
| $\ce{N2O5}$ còn lại, mmHg | 258,4 | 196,1 | 148,5 | 113,5 | 45,6 | 22,3 |

Bạn thấy một con số giảm dần. @fig:fas-shrinking-boxes cho thấy trong lúc đó các phân tử làm gì. Mỗi phân tử trong hình thay cho rất nhiều phân tử. Từng phân tử biến mất trọn vẹn, và các nguyên tử của hai phân tử ấy trở lại thành bốn phân tử $\ce{NO2}$ và một phân tử $\ce{O2}$.

::: figure fig:fas-shrinking-boxes {fig=p2-06-shrinking-boxes width=1}
Sau 7,75 phút còn lại một nửa $\ce{N2O5}$, và sau 7,75 phút nữa còn một nửa của nửa ấy (lần chạy 26, đọc giữa các điểm của bảng). Các hộp giữ nguyên số nguyên tử: mỗi hộp có 32 N và 80 O. Hình vẽ, không theo tỉ lệ.
:::

Không được điều chế khí này. Nó là chất oxi hoá mạnh, và khí $\ce{NO2}$ màu nâu thoát ra từ nó làm tổn thương phổi. Ở đây mọi việc đã được làm xong từ một thế kỉ trước.

## Tốc độ trong một khoảng thời gian {#sec:fas-average-rate}

Khí phân huỷ nhanh đến mức nào? Lấy hai điểm rồi so sánh. Từ phút 3 đến phút 9, áp suất của $\ce{N2O5}$ giảm $258{,}4 - 148{,}5 = 109{,}9$ mmHg. Tính trung bình, mỗi phút giảm \qty{18.3}{mmHg}. Từ phút 22 đến phút 30 nó giảm 23,3 mmHg, tức là mỗi phút chỉ giảm \qty{2.9}{mmHg}.

Độ biến thiên chia cho thời gian của nó là [tốc độ trung bình]{.idx}. Trong @fig:fas-two-averages, đó là độ dốc của đường thẳng qua hai điểm của đường cong. Đường thứ nhất dốc, đường thứ hai gần như nằm ngang. Vậy "tốc độ" của phản ứng này không phải là một con số duy nhất. Phản ứng càng chạy càng chậm.

::: figure fig:fas-two-averages {fig=p2-06-two-averages width=0.8}
Tốc độ trung bình giảm dần. Lần chạy 26 của [@daniels1921] ở 55 °C: 18,3 mmHg mỗi phút từ phút 3 đến phút 9, và 2,9 từ phút 22 đến phút 30. Đường cong được khớp với cả 16 điểm.
:::

Người làm hoá học đếm bằng mol, nên họ cần tốc độ tính bằng số mol trong mỗi lít và mỗi giây. Một chất khí ở áp suất $p$ có nồng độ $c = p/RT$, theo phương trình khí lí tưởng ở tập P1, Chương 13.

::: example ex:fas-two-averages (Một tốc độ tính bằng mol/(L s))
Tốc độ trung bình thứ nhất bằng bao nhiêu mol/(L s)?

Áp suất giảm $\Delta p = \qty{109.9}{mmHg}$ trong $\Delta t = \qty{6}{min}$, ở $T = \qty{328.15}{K}$. Nồng độ thay đổi $\Delta c = \Delta p / (R T)$, nên
$$ \frac{\Delta p}{R\,T\,\Delta t} = \frac{\Delta p}{\const[4]{R} \times T \times \Delta t} = \qty{1.49e-5}{mol/(L s)}. $$
Trong một giây, mỗi lít mất đi 15 phần triệu mol $\ce{N2O5}$.

Như thế có chậm không? Các tác giả tính ra áp suất lúc đầu là 331,3 mmHg, tức là $\qty{331.3}{mmHg} / (\const[4]{R} \times T) = \qty{0.01619}{mol/L}$. Với tốc độ này, toàn bộ khí sẽ hết sau $\qty{0.01619}{mol/L} / \qty{1.49e-5}{mol/(L s)} = \qty{1090}{s}$, khoảng 18 phút. Bảng cho biết sau 30 phút vẫn còn một ít. Hai điều này khớp nhau, vì tốc độ giảm dần trong lúc phản ứng chạy.
:::

## Tốc độ tại một thời điểm {#sec:fas-rate-at-a-moment}

Phản ứng nhanh đến mức nào đúng lúc phút thứ 9, chứ không phải trong một khoảng quanh nó? Hãy rút ngắn khoảng thời gian. Các điểm cách nhau một phút hoặc hơn, nên ta dùng đường cong khớp với cả 16 điểm.

| Khoảng | Độ dài, phút | Độ dốc, mmHg/min |
| --- | --- | --- |
| từ phút 3 đến 15 | 12 | $-14{,}1$ |
| từ phút 6 đến 12 | 6 | $-13{,}6$ |
| từ phút 8,5 đến 9,5 | 1 | $-13{,}4$ |

Các độ dốc ổn định dần. Đường thẳng qua hai điểm trở thành [tiếp tuyến]{.idx}, đường thẳng chạm vào đường cong ở phút 9 và có cùng hướng với nó tại đó. Độ dốc của tiếp tuyến là đạo hàm $\mathrm{d}p/\mathrm{d}t$ trong math3:N1, Chương 7: ở thời điểm này nó bằng $-13{,}4$ mmHg/min. Trong @fig:fas-tangent-on-curve bạn thấy đường thẳng xoay dần.

::: figure fig:fas-tangent-on-curve {fig=p2-06-tangent-on-curve width=1 interactive=tangent-on-curve}
Độ dốc tại một thời điểm. Đường thẳng qua hai điểm cách nhau 12 phút giảm 14,1 mmHg mỗi phút, còn đường cong ở phút 9 giảm 13,4. Hai điểm càng gần nhau thì hai độ dốc càng gần nhau. Các chấm là các điểm của lần chạy 26 [@daniels1921], đường cong được khớp với chúng.
:::

Dấu trừ cho biết $\ce{N2O5}$ mất đi. Nó không nói rằng phản ứng chạy ngược.

## Một phản ứng, một tốc độ {#sec:fas-one-rate}

Có một vấn đề. Hỏi cùng câu hỏi ấy về $\ce{NO2}$, bạn nhận được một con số khác. Mỗi khi hai $\ce{N2O5}$ biến mất, có bốn $\ce{NO2}$ xuất hiện. Vậy $\ce{NO2}$ tăng nhanh gấp đôi mức giảm của $\ce{N2O5}$, còn $\ce{O2}$ tăng chỉ bằng một nửa. Một phản ứng có ba độ dốc. Cái nào là tốc độ?

Phương trình trả lời câu này. Gán cho mỗi chất J [số tỉ lượng]{.idx} $\nu_\mathrm{J}$ của nó, như ở Chương 1. Đó là hệ số của chất trong phương trình, thêm dấu trừ nếu J bị tiêu thụ. Trong @rxn:fas-n2o5, các số này là $-2$ với $\ce{N2O5}$, $+4$ với $\ce{NO2}$ và $+1$ với $\ce{O2}$. Chia mỗi độ dốc cho số tỉ lượng của nó thì cả ba bằng nhau, như trong @fig:fas-one-rate-three-slopes. Ta viết $[\mathrm{J}]$ cho nồng độ của J.

::: figure fig:fas-one-rate-three-slopes {fig=p2-06-one-rate-three-slopes width=1}
Ba độ dốc, một tốc độ. Kết quả tính toán cho 10 mmol/L $\ce{N2O5}$ lúc đầu, với tốc độ của lần chạy 26. (a) Ở phút 5, ba độ dốc khác nhau. (b) Chia mỗi độ dốc cho số tỉ lượng của nó thì chúng bằng nhau.
:::

::: definition def:fas-rate (Tốc độ của một phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một phản ứng chạy trong thể tích không đổi. Với mỗi chất J trong phương trình của nó, **tốc độ phản ứng** là
$$ r = \frac{1}{\nu_\mathrm{J}}\,\frac{\mathrm{d}[\mathrm{J}]}{\mathrm{d}t}. $$ {#eq:fas-rate}
Đơn vị của nó là \unit{mol/(L s)}.
:::

Vì sao mọi chất đều phải cho cùng một $r$? Hãy đếm xem phản ứng đã xảy ra bao nhiêu lần.

::: derivation der:fas-rate-from-equation (Một tốc độ cho mọi chất) {lean="none: một bước, đạo hàm của một tổng chỉ có một số hạng thay đổi"}
Gọi $\xi$ là [độ tiến triển của phản ứng]{.idx} trong @def:eqp-extent: số mol phản ứng, tính theo phương trình đã viết, đã xảy ra cho đến lúc này. Khi độ tiến triển là $\xi$, lượng của J thay đổi $\nu_\mathrm{J}\,\xi$. Gọi $[\mathrm{J}]_0$ là nồng độ của J lúc đầu và $V$ là thể tích. Khi đó
$$ [\mathrm{J}] = [\mathrm{J}]_0 + \frac{\nu_\mathrm{J}\,\xi}{V}. $$
Thể tích không đổi, nên chỉ $\xi$ phụ thuộc thời gian. Lấy đạo hàm rồi chia cho $\nu_\mathrm{J}$:
$$ \frac{1}{\nu_\mathrm{J}}\,\frac{\mathrm{d}[\mathrm{J}]}{\mathrm{d}t} = \frac{1}{V}\,\frac{\mathrm{d}\xi}{\mathrm{d}t}. $$
Vế phải không chứa J. Vậy mọi chất cho cùng một con số, và nó dương khi phản ứng chạy theo chiều thuận.
:::

Phép suy ra này dùng hai giả thiết, và giả thiết nào cũng có thể không đúng.

- **Thể tích không đổi.** Trong quả bóng bay hay trong xi lanh có pít tông thì không phải vậy. Khi đó nồng độ còn thay đổi vì khí giãn ra, và @eq:fas-rate không còn chỉ tính riêng phản ứng.
- **Một phương trình mô tả tất cả.** Khi một chất sinh ra giữa chừng tích tụ lại, $\ce{N2O5}$ có thể biến mất trước khi $\ce{O2}$ xuất hiện. Trong một lúc, không có một $r$ duy nhất. Trong đồng hồ iodine có hai phản ứng chạy song song, và mỗi phản ứng có tốc độ riêng.

::: pitfall pit:fas-half-an-equation (Tốc độ đi kèm với một phương trình)
Bạn cũng có thể viết $\ce{N2O5 -> 2NO2 + 1/2 O2}$. Khí trong bình vẫn làm đúng như trước. Nhưng bây giờ số tỉ lượng của $\ce{N2O5}$ là $-1$, nên tốc độ lớn gấp đôi. Luôn ghi phương trình bên cạnh tốc độ, và tìm phương trình khi lấy một tốc độ từ bảng. Daniels và Johnston đếm từng phân tử $\ce{N2O5}$, như trong phương trình thứ hai. Từ đây trở đi ta cũng làm như vậy.
:::

Một lời cuối về mũi tên. Các sản phẩm có thể gặp nhau và biến trở lại, như trong Chương 5 của tập này. Khi đó độ dốc cho biết hiệu giữa tốc độ phản ứng thuận và tốc độ phản ứng nghịch. Trong chương này ta xét những phản ứng, hoặc những lúc của phản ứng, mà chiều nghịch chậm đến mức không đáng kể.

::: check chk:what-a-rate-is
1. Một bình kín chứa 10 mmol/L $\ce{N2O5}$. Trong khi nó phân huỷ, một đường cong đi lên tới 20 mmol/L và một đường đi lên tới 5 mmol/L. Đường nào là $\ce{O2}$?
2. Nồng độ của $\ce{N2O5}$ luôn giảm. Vì sao tốc độ phản ứng vẫn là một số dương?
3. Ở một thời điểm, $\ce{NO2}$ tăng 1,2 mmol/L trong một phút. $\ce{O2}$ tăng nhanh bao nhiêu và $\ce{N2O5}$ giảm nhanh bao nhiêu? $r$ của @rxn:fas-n2o5 là bao nhiêu?
4. Một bảng cho tốc độ của một phản ứng khí tính bằng mmHg/min. Bạn chia cho gì để được mol/(L min)?
:::

Trong đồng hồ iodine không có áp kế nào vẽ cho bạn một đường cong. Bạn chỉ có một cái cốc và một đồng hồ bấm giờ. Đồng hồ bấm giờ đo cái gì?
