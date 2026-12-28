---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/summary.md
source_hash: bcf96d83
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:thr-summary có cả chương trên một trang. Hãy lấy tay che nửa phải, rồi với mỗi phép đếm ở bên trái, nói xem logarit của nó cho bạn điều gì.

::: figure fig:thr-summary {fig=p6-01-summary-count-and-logarithm width=1}
Từ một phép đếm đến logarit của nó. Trái: những thứ nhân với nhau. Phải: chúng trở thành gì trong logarit.
:::

- *Cách và phân bố.* Một cách nói từng vật ở đâu. Một phân bố chỉ nói ở đâu có bao nhiêu vật (@def:thr-way, @def:thr-distribution).
- *Một tên, nhiều cách.* Xét riêng từng cách thì cách nào cũng dễ gặp như nhau. Một kết quả dễ gặp khi có nhiều cách mang tên nó (@sec:thr-no-way-is-special).
- *Hẹp lại.* Đám đông càng lớn thì số chấm càng lệch nhiều, còn tỉ lệ càng lệch ít (@law:thr-width). Trong cái giá, cỡ của đám đông nằm trên số mũ (@law:thr-price).
- *Logarit.* Số cách thì nhân, logarit thì cộng. Phần còn lại cho mỗi vật chỉ phụ thuộc vào các tỉ lệ (@der:thr-shares).
- *Chuyển một vật.* Đi từ trạng thái đầy sang trạng thái vơi hơn thì có thêm cách (@eq:thr-one-move). Chương 2 bắt đầu từ đây.
- *Số hạng lớn nhất là đủ.* Không phải cho số cách, mà cho logarit của chúng (@sec:thr-largest-term).
- *Chỗ.* Chất khí có nhiều chỗ hơn thì có nhiều cách hơn, và áp suất của nó chính là phần được thêm ấy (@der:thr-equal-pressure).
- *Một giả thiết.* Trong một mẫu cô lập đã yên, mỗi cách có cùng một xác suất. Chưa ai chứng minh được, và tập này kiểm tra nó (@law:thr-equal-ways).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào đúng |
| -------------------------------- | ------------ | ------------------------------ |
| $W = \frac{N!}{n_1!\,n_2!\cdots}$ | @eq:thr-ways | các vật có đánh dấu |
| $\sigma = \tfrac12\sqrt N$ | @eq:thr-width | hai mặt có xác suất bằng nhau, không vật nào biết gì về vật khác |
| $\frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}$ | @eq:thr-price | độ lệch nhỏ, $N$ lớn |
| $\ln N! \approx N\ln N - N$ | @eq:thr-stirling | $N$ lớn |
| $\ln W \approx -N\sum_i p_i\ln p_i$ | @eq:thr-shares | trạng thái nào có vật thì có nhiều vật |
| $\frac{W_\text{sau}}{W_\text{trước}} = \frac{n_1}{n_2+1}$ | @eq:thr-one-move | luôn luôn, với các vật có đánh dấu |
| $\Delta S = nR\ln\frac{V_2}{V_1}$ | @eq:thr-expansion | khí lí tưởng, nhiệt độ trước và sau bằng nhau |

Có ba con số đáng thuộc lòng. Một nghìn đồng xu lệch chừng 16. Với $10^{22}$ phân tử, độ rộng tương đối vào khoảng $10^{-11}$. Chỗ rộng gấp đôi cho một mol thêm 5,76 J/K.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $W$ | số cách, một số thuần tuý | @def:thr-distribution |
| $N$, $n_i$ | số vật tất cả; số vật ở trạng thái $i$ | @eq:thr-ways |
| $p_i$ | tỉ lệ của trạng thái $i$, $n_i/N$ | @eq:thr-shares |
| $\sigma$ | độ lệch chuẩn của số chấm | @law:thr-width |
| $\delta$ | độ lệch của tỉ lệ so với một nửa | @law:thr-price |
| $k$, $R$ | hằng số Boltzmann, J/K; hằng số khí, J/(K mol) | @eq:thr-expansion |
| $S$ | entropy, J/K | @eq:thr-expansion |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng sau một ngày. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao với ba con xúc xắc, tổng 10 đến nhiều hơn tổng 9? (@sec:thr-nine-or-ten)
2. Bạn tung số mảnh giấy nhiều gấp bốn. Độ rộng của số chấm thay đổi thế nào, và độ rộng của tỉ lệ thì sao? (@sec:thr-how-wide)
3. Vì sao entropy là $\ln W$ mà không phải $W$? (@sec:thr-only-shares)
4. Cách chia đều của 1000 mảnh giấy có 2,5 % số cách. Vì sao ta vẫn được phép chỉ làm việc với riêng nó? (@sec:thr-largest-term)
5. Một tấm vách trượt giữa hai chất khí. Nó dừng ở đâu, và vì sao ở đó? (@sec:thr-wall-that-slides)
6. Giả thiết duy nhất ấy không nói điều gì? (@sec:thr-not-visited)
