---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/07-rate-equations/summary.md
source_hash: 97cf6d5f
translator: agent:vi-2026-12
reviewed_by: ""
---

Đã hai giờ chiều, và cột đã đầy lên suốt sáu giờ. Nó có 61 phần trăm của lượng nhiều nhất mà nó sẽ đạt được sau lần rửa này. Câu trả lời thứ ba đã đúng: hơn một nửa, mà hơn khá nhiều. Một chu kì bán rã của technetium chỉ đưa đến một nửa của giá trị mà một nguồn cấp *đều đặn* rốt cuộc sẽ cho, nhưng đỉnh sau một lần rửa thấp hơn giá trị ấy, vì molybdenum cũng hết dần. Để tìm ra con số, ta cần một quy tắc cho độ dốc và một con đường đi từ quy tắc đến đường cong. @fig:req-chapter-map đặt con đường ấy lên một trang.

::: figure fig:req-chapter-map {fig=f1-07-chapter-map width=1}
Cả chương trên một trang. Ở giữa là ý duy nhất: một quy tắc cho độ dốc, và đường cong đi theo nó. Chung quanh là những gì rút ra từ đó.
:::

- *Quy tắc.* Một phương trình tốc độ cho độ dốc tại mỗi điểm. Nghiệm của nó là một đường cong, và bạn thử nó bằng cách thay trở lại.
- *Giá trị dừng.* Trước khi giải bất cứ điều gì, hãy cho độ dốc bằng không. Khi ấy bạn biết đường cong đi về đâu.
- *Bậc một.* Tách biến, cộng lại, đưa điểm xuất phát vào. Trong những thời gian bằng nhau thì mất những tỉ lệ bằng nhau, nên chu kì bán huỷ luôn như nhau.
- *Đo từ giá trị dừng.* Khi có một nguồn cấp đều đặn, hoặc khi phản ứng cũng chạy ngược lại, khoảng cách đến giá trị dừng giảm như một hàm mũ.
- *Mất ở đây, được ở kia.* Trong một chuỗi, mỗi tốc độ xuất hiện hai lần, một lần với dấu trừ và một lần với dấu cộng.
- *Đỉnh của chất ở giữa.* Ở đó nó được bao nhiêu thì mất bấy nhiêu. Chất thứ nhất chưa hết.
- *Chất cuối cùng đợi cả hai bước.* Bước chậm chiếm phần lớn hơn của thời gian đợi, dù nó đứng ở đâu.
- *Điều một đường cong giấu đi.* Đường cong của C, hoặc một hoạt độ tính theo tỉ lệ, vẫn như cũ khi hai hằng số đổi chỗ. Muốn biết thứ tự thì cần một thí nghiệm khác.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | -------------------------- |
| $c = c_0\,\mathrm{e}^{-kt}$ | @eq:req-exp | bậc một, và $k$ không đổi: nhiệt độ cố định, không có chiều nghịch |
| $1/c - 1/c_0 = k_\mathrm{II}\,t$ | @eq:req-second | bậc hai theo một chất, với tốc độ $k_\mathrm{II}c^2$ |
| $y = y_\infty + (y_0 - y_\infty)\,\mathrm{e}^{-bt}$ | @eq:req-approach | độ dốc là $a - b\,y$, với $a$ và $b$ cố định và $b$ lớn hơn không |
| $c_\infty = c_\mathrm{in}/(1 + k\tau)$ | @eq:req-tank-rest | bể có khuấy, dòng chảy đều, bậc một, sau một thời gian dài |
| $[\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right)$ | @eq:req-chain | A → B → C, cả hai bước là bậc một, lúc đầu chỉ có A, $k_1 \neq k_2$ |
| $t_\mathrm{max} = \ln(k_2/k_1)/(k_2 - k_1)$ | @eq:req-tmax | như hàng trên |
| $[\mathrm{B}] = [\mathrm{A}]_0\,kt\,\mathrm{e}^{-kt}$ | @eq:req-equal | cùng chuỗi ấy với $k_1 = k_2 = k$ |
| thời gian trung bình để thành C $= 1/k_1 + 1/k_2$ | @eq:req-mean-time | cùng chuỗi ấy, không có chiều nghịch |
| $[\mathrm{B}] \approx (k_1/k_2)\,[\mathrm{A}]$ | @eq:req-steady | $k_2$ lớn hơn $k_1$ rất nhiều, và đã qua lúc đầu một thời gian |

Tất cả các công thức này nói về rất nhiều phân tử. Với 64 mảnh giấy, đường cong chỉ là phần giữa của những gì có thể xảy ra. Hàng cuối là phép gần đúng duy nhất trong bảng. Các hàng khác là chính xác, chừng nào các quy tắc cho độ dốc còn đúng, và điều đó thì chỉ một phép đo mới cho bạn biết.

## Các kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Ở đâu |
| ------------ | ------------------------------------ | ------------ | ------------------ |
| $k$, $k_1$, $k_2$ | hằng số tốc độ bậc một | 1/s, 1/min, 1/h | @sec:first-order, @sec:two-steps-in-a-row |
| $k_\mathrm{II}$ | hằng số tốc độ bậc hai | L/(mol s) | @sec:other-single-equations |
| $k_\mathrm{f}$, $k_\mathrm{r}$ | hằng số của chiều thuận và của chiều nghịch | 1/min | @sec:other-single-equations |
| $c_\infty$, $y_\infty$ | giá trị dừng | như $c$ hoặc $y$ | @sec:other-single-equations |
| $\tau$ | thời gian trung bình chất lỏng ở lại trong bể | min | @sec:other-single-equations |
| $t_\mathrm{max}$ | thời điểm của đỉnh B | min, h | @sec:two-steps-in-a-row |
| $r$ | tỉ số $k_2/k_1$ | không có | @sec:the-limits |
| $s$ | độ lệch khớp, khoảng cách tiêu biểu giữa số đo và đường cong | như số đo | @sec:meet-the-data |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Nghiệm của một phương trình như $\mathrm{d}c/\mathrm{d}t = -k\,c$ là một con số hay một đường cong? Bạn thử nó bằng cách nào? (@sec:a-rule-for-the-slope)
2. Việc nào biến $\mathrm{d}c/c = -k\,\mathrm{d}t$ thành một công thức có logarit, và $c_0$ vào đó ở chỗ nào? (@sec:first-order)
3. Một cái bể có nguồn cấp đều đặn và mỗi phút mất một tỉ lệ cố định. Làm sao tìm giá trị dừng của nó mà không phải giải? (@sec:other-single-equations)
4. Vì sao khi B lên đến đỉnh thì vẫn còn một ít A? (@sec:two-steps-in-a-row)
5. Bước chậm là bước cuối. Trong A, B và C, chất nào dồn lại? C có đến muộn hơn so với khi bước chậm đi trước không? (@sec:the-limits)
6. Khớp một đường cong cho bạn hai chu kì bán rã. Nó không nói được điều gì về chúng? (@sec:meet-the-data)
