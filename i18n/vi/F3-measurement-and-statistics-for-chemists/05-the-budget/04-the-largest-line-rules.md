---
title: Dòng lớn nhất quyết định
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/04-the-largest-line-rules.md
source_hash: 041a7fe2
translator: agent:vi-2026-12
reviewed_by: ""
---

Cả năm chỗ bây giờ đã có con số, vậy ta cộng được rồi. Nhưng cộng thế nào? Nếu cả năm sai số cùng lúc đi về một phía, chúng dồn lại thành 4,0 phần trăm. Đó là vận rủi thuộc loại hiếm, vì không đại lượng nào phụ thuộc vào đại lượng khác. Có cái đi lên, có cái đi xuống. Vậy bình phương của chúng cộng lại, như ở @eq:sca-squares-add. Ở đó các sai số tính bằng gam, còn ở đây tính bằng phần trăm. Làm vậy được vì trong @eq:bud-density các đại lượng nhân với nhau, và Chương 6 sẽ chỉ ra lí do.

## Toàn bộ bảng {#sec:bud-table}

| Dòng | Làm sao biết? | Hình dạng | $u_i$, phần trăm | $u_i^2$ |
| -------------------- | ---------------------------- | --------- | ------ | ------ |
| vạch của ống tiêm | tiêu chuẩn, ±4 phần trăm | phẳng | 2,31 | 5,33 |
| hệ số của cân | ta phỏng đoán, ±2 phần trăm | phẳng | 1,15 | 1,33 |
| tay, năm lần bơm | 20 lần bơm, mô phỏng | lặp lại | 0,43 | 0,18 |
| bước số của cân | 0,1 g, hai lần | phẳng | 0,08 | 0,007 |
| nhiệt độ | ta phỏng đoán, 17 đến 23 °C | phẳng | 0,04 | 0,001 |
| **tất cả** | | | **2,62** | **6,86** |

Dòng cuối tính từ các bình phương: $\sqrt{6{,}86} = 2{,}62$. Một bảng như vậy gọi là **bảng thành phần độ không đảm bảo đo**, gọi tắt là bảng thành phần. @fig:bud-budget-syringe vẽ nó ra.

::: figure fig:bud-budget-syringe {fig=f3-05-budget-syringe width=0.85}
Bảng thành phần của nước trong cốc. Các thanh là năm dòng, thanh đậm ở dưới là tổng. Nó chỉ dài hơn dòng đầu một chút.
:::

2,62 phần trăm của 1,015 g/mL là 0,027 g/mL, và báo cáo viết
$$ \rho = \qty{1.015}{g/mL} \pm \qty{0.027}{g/mL}. $$

Còn cuộc bỏ phiếu lúc đầu? Bảng cho 0,998 g/mL, thấp hơn kết quả của ta 0,017. Chỗ chênh nhỏ hơn một độ không đảm bảo đo chuẩn. Một phép đo như thế này hay lệch chừng ấy, dù người làm rất khéo. Vậy câu trả lời thứ năm là đúng: ta không tìm thấy gì sai.

Hãy đọc câu này cho kĩ. Nó không nói rằng cân tốt và ống tiêm tốt. Nó nói rằng phép đo này không phân biệt được. Một cái cân hiện dư 1,5 phần trăm vẫn hoàn toàn hợp với bức tranh này, và từ Chương 4 bạn biết rằng cái cân mô phỏng của chúng tôi làm đúng như thế.

## Bình phương quên những dòng nhỏ {#sec:bud-small-lines}

Hãy nhìn lại tổng: 2,62. Chỉ riêng dòng đầu đã là 2,31. Thêm bốn dòng nữa vào, mà tất cả chỉ cộng thêm 0,31. Sao lại thế?

Hãy vẽ mỗi dòng thành một hình vuông có cạnh $u_i$, như trong @fig:bud-squares-that-add. Thứ được cộng là diện tích. Hai hình vuông cuối chỉ là hai chấm.

::: figure fig:bud-squares-that-add {fig=f3-05-squares-that-add width=0.95}
Năm dòng vẽ thành hình vuông. Cạnh của chúng là độ không đảm bảo tính bằng phần trăm. Diện tích của chúng gộp lại bằng diện tích hình vuông lớn, và cạnh của hình ấy là tổng.
:::

::: derivation der:bud-share (Phần của một dòng) {lean="none: dựa vào quy tắc bình phương của các sai số độc lập cộng lại với nhau"}
1. Các bình phương cộng lại: $u^2 = u_1^2 + u_2^2 + \dots$
2. Chia cho $u^2$:
$$ 1 = \frac{u_1^2}{u^2} + \frac{u_2^2}{u^2} + \dots $$ {#eq:bud-shares}
Mỗi số hạng là [phần đóng góp]{.idx} của một dòng. Tất cả các phần cộng lại bằng 1.
3. Lấy một dòng nhỏ hơn dòng lớn nhất $q$ lần. Bình phương của nó nhỏ hơn $q^2$ lần, và phần đóng góp của nó cũng vậy.
<!-- chb:allow U003 q is a factor without a unit -->
4. Với $q = 3$, phần đóng góp của nó bằng một phần chín phần lớn nhất. Tổng của hai dòng 3 và 1 là $\sqrt{9 + 1} = 3{,}16$, chỉ nhiều hơn 3 có 5 phần trăm.
:::

Trong bảng của ta, các vạch chiếm 78 phần trăm của tất cả, cân 19 và tay 3 (@fig:bud-shares). Bước số chiếm một phần nghìn, và nhiệt độ còn ít hơn.

::: figure fig:bud-shares {fig=f3-05-shares width=0.95}
Phần đóng góp của năm dòng. Thanh trên là chính các độ không đảm bảo, đặt nối đuôi nhau, thanh dưới là bình phương của chúng. Ở thanh dưới, các dòng nhỏ đã biến mất.
:::

Vậy đây là cái nhìn mười giây. Tìm dòng lớn nhất. Đặt ngón tay lên từng dòng nhỏ hơn một phần ba của nó. Bạn có thể quên những dòng ấy, trừ khi chúng quá đông. Chín dòng, mỗi dòng bằng một phần ba, có diện tích bằng dòng lớn.

## Đoán sai ở đâu thì đau {#sec:bud-wrong-guess}

Hai dòng của ta là phỏng đoán. Nếu chúng sai hai lần thì sao? Hãy thử.

| Ta thay đổi | từ | thành | tổng đi từ 2,62 đến |
| -------------------- | ------ | ------ | ------ |
| nhiệt độ | 0,04 | 0,07 | 2,62 |
| bước số của cân | 0,08 | 0,16 | 2,62 |
| tay | 0,43 | 0,86 | 2,72 |
| hệ số của cân | 1,15 | 2,31 | 3,30 |
| vạch của ống tiêm | 2,31 | 4,62 | 4,78 |

Với nhiệt độ, bạn muốn đoán ẩu thế nào cũng được. Với các vạch, bạn cần một lí do vững cho con số của mình. Vậy dòng nào đáng nghĩ bao lâu thì hãy nghĩ bấy lâu, và dòng lớn nhất đáng gần như toàn bộ thời gian của bạn. Điều này cũng trả lời câu hỏi về không khí. Độ không đảm bảo 0,002 phần trăm của nó nhỏ hơn dòng của các vạch một nghìn lần.

Trong @fig:bud-drag-a-line bạn có thể tự thay đổi ba dòng. Hãy lấy dòng của tay và kéo nó về không. Rồi làm như vậy với các vạch.

::: figure fig:bud-drag-a-line {fig=f3-05-drag-a-line width=0.95 interactive=drag-a-line}
Một dòng ngắn đi thì tổng thay đổi ra sao. (a) Tay hoàn hảo, và tổng giảm từ 2,62 xuống 2,58. (b) Các vạch hoàn hảo, và tổng giảm xuống 1,23.
:::

## Một bảng thành phần của phòng thí nghiệm {#sec:bud-cadmium}

::: example ex:bud-cadmium (Một dung dịch cadmium)
Một phòng thí nghiệm cân \qty{100.28}{mg} kim loại cadmium (cađimi), hoà tan rồi thêm nước đến 100 mL. Độ tinh khiết trên giấy chứng nhận là 0,9999. Nồng độ là bao nhiêu, và đáng tin đến đâu? Đây là ví dụ A1 của [@ellison2012].

Công thức có ba đại lượng đầu vào:
<!-- chb:allow U003 the concentration in this example is a mass per volume -->
$$ c = \frac{m P}{V} = \frac{\qty{100.28}{mg} \times \qty{0.9999}{}}{\qty{0.1000}{L}} = \qty{1002.7}{mg/L}. $$

Tài liệu này cho khối lượng một độ không đảm bảo 0,05 mg. Độ tinh khiết đúng đến ±0,0001, hình phẳng. Với thể tích, tài liệu có ba nhánh con là hãng làm bình, việc đổ đến vạch và nhiệt độ phòng, tất cả cho 0,07 mL.

| Dòng | $u_i$, phần trăm | phần đóng góp, phần trăm |
| ------------- | ------- | ------ |
| khối lượng | 0,050 | 34 |
| độ tinh khiết | 0,006 | 0,4 |
| thể tích | 0,070 | 66 |
| **tất cả** | **0,086** | |

Kết quả là $1002{,}7 \pm 0{,}9$ mg/L.
:::

Mọi con số trong bảng này chỉ bằng khoảng một phần ba mươi so với bảng của ta, nhưng được dựng theo cùng một cách. Ở đây cũng vậy, một vạch trên cổ thuỷ tinh quyết định tất cả. Ngay cả cái cân tinh nhất cũng không đưa được tổng xuống dưới 0,07 phần trăm.

Thanh kim loại có bảng ngắn nhất. Độ dịch cho 0,0011 phần trăm, độ phân tán cho 0,0003, và gộp lại là $\sqrt{0{,}0011^2 + 0{,}0003^2} = 0{,}0011$. Bao nhiêu cẩn thận của 100 phép phân tích đã biến mất sau một độ dịch mà không ai giải thích được.

::: check chk:the-largest-line-rules
1. Ba dòng có 4, 3 và 0,5 phần trăm. Hãy nói tổng mà không dùng máy tính.
2. Một bảng có các dòng 1,0; 0,4; 0,4 và 0,4 phần trăm. Bạn có được quên ba dòng nhỏ không?
3. Dòng lớn nhất đóng góp 90 phần trăm. Nếu dòng này về không thì tổng giảm bao nhiêu?
4. Kết quả của bạn lệch khỏi bảng tra ba lần $u$. Bây giờ bảng thành phần nói gì?
:::
