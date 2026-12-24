---
title: Tóm tắt
source: content/P4-chemical-kinetics/03-honest-fits/summary.md
source_hash: cc002db1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn người, một tờ số liệu, bốn hằng số. Mỗi phép khớp đã trả lời đúng câu hỏi mà người ta hỏi nó. @fig:hon-summary-fit có sáu câu hỏi mà *bạn* nên hỏi mọi phép khớp, kể cả của chính mình.

::: figure fig:hon-summary-fit {fig=p4-03-summary-fit width=1}
Sáu câu hỏi cho một phép khớp, bên cạnh mỗi câu là câu trả lời của lần chạy 26.
:::

- *Logarit.* Logarit biến một sai số đều nhau thành một sai số không đều. Một điểm còn lại ít thì có sai số lớn và cánh tay đòn dài. Hãy cho nó trọng số $c^2/u^2$ (@law:hon-weight-of-a-log).
- *Đường cong.* Đường cong tốt nhất làm tổng các bình phương nhỏ hết mức có thể (@def:hon-sum-of-squares). Bạn tìm nó trên một cái lưới hoặc bằng một chương trình. Chương trình cần một chỗ bắt đầu, còn bạn cần một đồ thị.
- *Phần dư.* Nhiễu là tin tốt. Hình cánh cung là sai hình dạng, cú nhảy là có chuyện xảy ra, xu hướng ở cuối là sai giá trị cuối hoặc bị trôi. Hình quạt là sai trọng số.
- *Chỗ để lộ mặt.* Một định luật sai vẫn khớp với một lần chạy ngắn. Bậc một và bậc hai cần khoảng ba phần tư phản ứng mới tách nhau ra.
- *Giá trị cuối.* Một giá trị cuối sai làm hằng số dời đi (@der:hon-end-moves-k). Nếu bạn không biết nó, hãy thả nó ra và theo dõi lần chạy trong năm lần $1/k$.
- *Những con số bị buộc vào nhau.* Hằng số và giá trị cuối dính với nhau. Hãy dùng độ tương quan khi bạn tính với cả hai (@law:hon-tied-numbers).
- *Các lần chạy.* Độ phân tán giữa các lần chạy thường lớn hơn nhiều so với ± của một phép khớp. Hãy lấy số lớn hơn.
- *Bài thực hành.* Thống kê làm ra 2,5 phần trăm trong độ trải của các mẩu giấy. Một lỗi về hoá học làm ra 6,5 phần trăm, và không phép khớp nào sửa được nó (@lab:hon-one-table-three-answers).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $u(\ln c) = u/c$ | @eq:hon-error-of-a-log | $u$ nhỏ so với $c$ |
| $w = c^2/u^2$ | @eq:hon-weight-of-a-log | như trên, và các điểm độc lập |
| $Q = \sum (c_i - f(t_i))^2$ | @eq:hon-sum-of-squares | sai số bằng nhau; nếu không thì phải có trọng số |
| $\frac{\delta k}{\delta} = -\sum \frac{v_i}{c_i}$ | @eq:hon-end-moves-k | đường thẳng của logarit với phiếu bằng nhau, $\delta$ nhỏ |
| $x(t) = E - A\,\mathrm{e}^{-kt}$ | @eq:hon-free-end | bậc một, tín hiệu là một tổng |
| $u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\alpha\beta\,r\,u_a u_b$ | @eq:hon-tied-numbers | thừa số $\alpha$ và $\beta$ cố định |
| $x(t+T) = q\,x(t) + (1-q)E$ | @eq:hon-one-step-later | bậc một, một bước $T$ cố định |
| $u = s/\sqrt{N}$ | @eq:hon-mean-of-runs | $N$ lần chạy độc lập, không có sai số chung |

Không công thức nào trong số này là định luật hoá học. Chúng là toán học, và chúng đúng khi các điều kiện của chúng đúng. Các điều kiện ấy là những lời khẳng định về dụng cụ của bạn, và chỉ bạn mới kiểm tra được.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $c$, $c_0$ | lượng còn lại, bây giờ và ở thời điểm 0, ở đây tính bằng mmHg | @sec:what-a-logarithm-does |
| $x$, $E$ | lượng đã phản ứng, và giá trị cuối của nó, ở đây tính bằng mmHg | @sec:an-end-that-nobody-knows |
| $u$, $u(k)$ | độ không đảm bảo đo chuẩn, với đơn vị của con số đi cùng | @sec:what-a-logarithm-does |
| $w$ | trọng số của một điểm | @sec:what-a-logarithm-does |
| $Q$ | tổng các bình phương, ở đây tính bằng mmHg² | @sec:fit-the-curve-itself |
| $r$ | độ tương quan của hai con số từ một phép khớp, không có đơn vị | @sec:hon-tied |
| $r^2$ | hệ số xác định của F3, không có đơn vị | @sec:hon-three-orders |
| $q$, $T$ | thừa số của một bước $\mathrm{e}^{-kT}$, và bước ấy tính bằng min | @sec:hon-hidden-end |
| $s$, $N$ | độ lệch chuẩn giữa các lần chạy, và số lần chạy | @sec:one-constant-from-many-runs |

Chú ý: chữ $r$ của những con số bị buộc vào nhau không phải là tốc độ phản ứng như ở Chương 1 và Chương 2.

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao trên một đường thẳng của logarit, các điểm cuối của một sự giảm dần lại hét to? (@sec:what-a-logarithm-does)
2. Một chương trình làm gì khi nó khớp một đường cong, và nó cần gì ở bạn? (@sec:fit-the-curve-itself)
3. Định luật nào được $r^2$ đẹp hơn khi lần chạy ngắn hơn? (@sec:what-is-left-over)
4. Giá trị cuối quá lớn. Điều gì xảy ra với $k$, và vì sao? (@sec:an-end-that-nobody-knows)
5. Bạn theo dõi một sự giảm dần bao lâu khi không biết giá trị cuối của nó? (@sec:hon-how-long)
6. Ba lần chạy, mỗi lần 100 điểm: bạn có bao nhiêu lần thử độc lập? (@sec:one-constant-from-many-runs)
