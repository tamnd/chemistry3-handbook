---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/04-slopes/summary.md
source_hash: 941e44d8
translator: agent:vi-2026-12
reviewed_by: ""
---

Carbon dioxide trong không khí đang giảm chăng? Hai người bạn có hai độ dốc, và cả hai đều đúng, vì mỗi độ dốc thuộc về một khoảng. @fig:slo-chapter-map đặt cả chương lên một trang.

::: figure fig:slo-chapter-map {fig=f1-04-chapter-map width=1}
Bốn con đường đến một độ dốc, và điều bạn phải để ý trên mỗi con đường.
:::

- *Tốc độ trung bình.* Giá trị sau trừ giá trị trước, chia cho thời điểm sau trừ thời điểm trước. Nó cần có dấu, có đơn vị và có hai thời điểm của nó.
- *Độ dốc tại một điểm.* Hãy cho khoảng nhỏ dần. Con số mà các độ dốc trung bình tiến về là đạo hàm (@def:slo-derivative). Tại một góc gãy thì không có đạo hàm.
- *Độ cao và độ dốc.* Có bao nhiêu và thay đổi nhanh bao nhiêu là hai câu hỏi. Đường cong có thể ở cao mà nằm ngang, hay ở thấp mà dốc.
- *Các quy tắc.* Trong một tổng, các độ dốc cộng lại. Trong một tích, các thừa số lần lượt thay đổi. Trong một dây chuyền, các độ dốc nhân với nhau.
- *Hàm mũ.* Độ dốc của $\mathrm{e}^x$ là độ cao của nó. Vì thế trong $c_0\,\mathrm{e}^{-kt}$, mỗi giây mất đi cùng một tỉ lệ.
- *Logarit.* Độ dốc của $\ln c$ là tốc độ tương đối. Đơn vị của nó là một chia cho đơn vị thời gian.
- *Số liệu.* Các số đo gần nhau quá cho một độ dốc hầu hết là nhiễu. Các số đo xa nhau quá thì bỏ lỡ độ cong. Lựa chọn tốt nhất nằm ở giữa, và một đường thẳng qua nhiều số đo tốt hơn hai số đo.
- *Chỗ phẳng.* Tại một đỉnh trơn tru, độ dốc bằng không, và nó đi từ cộng sang trừ. Hãy tìm số không của độ dốc, đừng tìm độ cao lớn nhất.
- *Chỗ cong.* Nơi độ dốc tăng, đường cong cong lên. Chỗ dốc nhất là nơi chiều cong đổi bên. Trong phép chuẩn độ, chỗ ấy nằm tại điểm tương đương.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\Delta f/\Delta x$ | @eq:slo-chord | luôn luôn, cho riêng khoảng này |
| độ dốc của $x^n$: $n\,x^{n-1}$ | @eq:slo-power | ẩn số ở cơ số, và $n$ là một con số cố định |
| độ dốc của $\mathrm{e}^x$: $\mathrm{e}^x$ | @eq:slo-exp | ẩn số ở trên số mũ, và cơ số là $\mathrm{e}$ |
| độ dốc của $\ln x$: $1/x$ | @eq:slo-ln | $x$ dương và không có đơn vị |
| độ dốc của $\ln c$: $(1/c)\,\mathrm{d}c/\mathrm{d}t$ | @eq:slo-relative | $c$ khác không |
| độ dốc của $\ln k$ theo $T$: $E_\mathrm{a}/(RT^2)$ | @eq:slo-arrhenius | định luật Arrhenius đúng |
| sai số của độ dốc: $\sqrt{2}\,\sigma/\Delta t$ | @eq:slo-noise | có hai số đo với sai số riêng, cỡ $\sigma$, và một đồng hồ tốt |
| đỉnh của parabol | @eq:slo-parabola | có ba số đo cách đều nhau, ở gần đỉnh |

Năm hàng đầu là toán học. Chúng đúng cho mọi đường cong có độ dốc, và không thí nghiệm nào thay đổi được chúng. Công thức của Arrhenius là một định luật hoá học có đạo hàm ở trong, và nó tốt đến đâu là tuỳ định luật ấy. Hai hàng cuối giúp bạn làm việc với số đo, và hàng nào cũng bỏ qua một điều gì đó.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta x$ | độ biến thiên của $x$, sau trừ trước, đơn vị của $x$ | @sec:a-rate-over-an-interval |
| $\mathrm{d}f/\mathrm{d}x$ | độ dốc của $f$ tại một điểm, đơn vị của $f$ chia cho đơn vị của $x$ | @sec:the-slope-at-a-point |
| $\mathrm{d}^2 f/\mathrm{d}x^2$ | độ dốc của độ dốc, đơn vị của $f$ chia cho bình phương đơn vị của $x$ | @sec:flat-points-and-bends |
| $\alpha$ | góc mà đường làm quay ánh sáng, độ | @sec:a-rate-over-an-interval |
| $k$ | hằng số tốc độ, ở đây là 1/s hoặc 1/min | @sec:the-rules |
| $\sigma$ | sai số thường gặp của một số đo, đơn vị của số đo | @sec:slopes-from-data |
| $h$ | khoảng cách giữa hai giá trị cạnh nhau trong bảng, đơn vị của $x$ | @sec:flat-points-and-bends |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Trong cùng một năm, carbon dioxide ở Mauna Loa vừa giảm vừa tăng. Sao cả hai có thể cùng đúng? (@sec:a-rate-over-an-interval)
2. Làm thế nào để đi từ độ dốc trung bình của $x^2$ đến độ dốc tại một điểm, và bạn chia cho không ở chỗ nào? (@sec:the-slope-at-a-point)
3. $\mathrm{e}^x$ có gì đặc biệt, và điều đó có nghĩa gì với một chất đang phân rã? (@sec:the-rules)
4. Vì sao một bảng có số đo ở mỗi giây lại cho những độ dốc tồi? (@sec:slopes-from-data)
5. Độ dốc của một nồng độ bằng không. Trong cốc có thể đang xảy ra chuyện gì? (@sec:flat-points-and-bends)
6. Từ một bảng số, làm sao tìm được điểm cuối của phép chuẩn độ? (@sec:flat-points-and-bends)
