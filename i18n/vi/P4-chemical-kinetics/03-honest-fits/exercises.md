---
title: Bài tập
source: content/P4-chemical-kinetics/03-honest-fits/exercises.md
source_hash: ad7baed2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một bảng trong bảng tính. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Mọi việc ở đây diễn ra trên giấy.

## Những bước đầu tiên

::: exercise exr:hon-error-of-a-log {level=1 kind=computation}
Một tín hiệu có độ không đảm bảo đo 2 ở mọi lúc. Bạn đọc được 200, 50 và 5. Độ không đảm bảo đo của ba logarit là bao nhiêu? Với số đọc 5, hãy tính cả $\ln 3$ và $\ln 7$. Dấu ± của một logarit có như nhau về phía trên và phía dưới không?
:::

::: exercise exr:hon-weights-for-five {level=1 kind=computation}
Năm số đọc của một sự giảm dần là 80, 41, 19, 11 và 2, ở 0, 10, 20, 30 và 40 phút. Mỗi số có độ không đảm bảo đo 2. Hãy tính trọng số của từng điểm trong một đường thẳng của logarit, so với trọng số của điểm đầu. @fig:hon-problem-noisy-tail cho ba đường thẳng. Một đồng nghiệp vứt điểm cuối đi, vì nó "trông sai sai". Bạn có đồng ý không?
:::

::: figure fig:hon-problem-noisy-tail {fig=p4-03-problem-noisy-tail width=0.8}
Cho @exr:hon-weights-for-five. Năm logarit cùng độ không đảm bảo đo của chúng, và ba đường thẳng: phiếu bằng nhau cho cả năm, phiếu theo mức xứng đáng cho cả năm, phiếu bằng nhau cho bốn điểm đầu. Các số đọc tự đặt ra.
:::

::: exercise exr:hon-read-ellipse {level=1 kind=data views=true}
Một phép khớp cho $k$ = 0,080 ± 0,004 mỗi phút, giá trị cuối 40 ± 2, và độ tương quan −0,9 giữa hai số. Hãy vẽ hình elip bằng tay: trước hết là cái hộp của nó, rồi đến độ nghiêng. Sau đó một người bạn tìm ra rằng giá trị cuối là 42. Hãy đọc $k$ mới từ hình vẽ của bạn, rồi tính nó.
:::

::: exercise exr:hon-write-a-report {level=1 kind=context}
Một cuốn sổ ghi: "Thuốc nhuộm mất màu, 30,0 °C, bể nước đúng đến 0,1 °C. Ba lần chạy, mỗi lần 25 số đọc, theo dõi đến khi 99 phần trăm đã mất. Đường cong bậc một, trọng số bằng nhau, giá trị cuối tự do. $k$ = 0,0121; 0,0127 và 0,0118 mỗi giây. Chương trình nói ±0,0001 cho mỗi lần." Hãy viết báo cáo về hằng số này trong nhiều nhất bốn câu. Cuốn sổ còn thiếu gì?
:::

## Hai ý cùng một lúc

::: exercise exr:hon-r-squared-of-the-wrong-order {level=2 kind=data}
Bạn chỉ có bốn điểm đầu của lần chạy 26. Ở 3, 4, 5 và 6 phút còn lại 258,4; 236,3; 215,4 và 196,1 mmHg. Hãy vẽ $c$, $\ln c$ và $1/c$ theo thời gian, và tính $r^2$ cho ba đường thẳng. Bậc nào thắng, và thắng bao nhiêu? Các điểm đến từ một áp kế được đọc đến 1 mmHg. Bạn có được phép nói rằng bậc là một không? @fig:hon-problem-two-laws cho thấy hai trong số các định luật nói gì về những lúc sau đó. Bạn sẽ lấy thêm một số đọc vào lúc nào?
:::

::: figure fig:hon-problem-two-laws {fig=p4-03-problem-two-laws width=0.8}
Cho @exr:hon-r-squared-of-the-wrong-order. Bốn điểm đầu của lần chạy 26, với bậc một và bậc hai đi qua chúng.
:::

::: exercise exr:hon-end-from-three {level=2 kind=estimation}
Những số đọc cuối của lần chạy 26 cách nhau tám phút là 285,7; 309,0 và 320,0 mmHg, ở 22, 30 và 38 phút. Với bậc một, mỗi bước tám phút lấy đi cùng một phần của những gì còn sắp đến. Hãy tìm giá trị cuối và $k$ từ ba con số này. Sau đó tăng số cuối thêm 1 rồi làm lại. Bạn dám cược bao nhiêu vào giá trị cuối này?
:::

::: exercise exr:hon-one-step-apart {level=2 kind=derivation}
Hãy bắt đầu từ $x(t) = E - A\,\mathrm{e}^{-kt}$. Chứng tỏ rằng logarit của *phần tăng thêm* trong một bước, $x(t+T) - x(t)$, nằm trên một đường thẳng có độ dốc $-k$, dù giá trị cuối là bao nhiêu. Kiểm tra điều đó với các phần tăng thêm của lần chạy 26 cho bước 8 phút: 122,8 mmHg kể từ phút 4, và 11,0 mmHg kể từ phút 30. Điều gì hỏng nếu bạn chọn một bước $T$ nhỏ?
:::

::: exercise exr:hon-six-runs {level=2 kind=data}
Sáu lần chạy cho $10^3 k$ tính bằng s⁻¹, mỗi số kèm ± của phép khớp riêng: 5,12 ± 0,03; 4,86 ± 0,02; 5,31 ± 0,04; 4,93 ± 0,03; 5,24 ± 0,05 và 4,78 ± 0,02. Hãy tính trung bình có trọng số cùng độ không đảm bảo đo của nó, tỉ số Birge (@eq:man-birge), và trung bình thường với độ không đảm bảo đo tính từ độ phân tán. Bạn in con số nào?
:::

::: exercise exr:hon-error-in-percent {level=2 kind=derivation}
Một quang kế có nhiễu $u_0$ lúc nào cũng có, và một sai số thứ hai bằng một phần cố định $a$ của tín hiệu, nên $u^2 = u_0^2 + a^2c^2$. Hãy tìm ra trọng số của một điểm trên đường thẳng của logarit. Nó trở thành gì khi $c$ lớn, và khi $c$ nhỏ? Với $u_0$ = 1 và $a$ = 0,02, ở đâu thì loại sai số này nhường chỗ cho loại kia?
:::

::: exercise exr:hon-one-bad-point {level=2 kind=context}
Có người chép lại bảng của lần chạy 26 và gõ 310,0 thay cho 320,0 ở điểm cuối. Bây giờ đường thẳng đơn giản của logarit cho 0,0803 ± 0,0035, và đường cong cho 0,0907 ± 0,0013. Trước khi gõ nhầm, chúng cho 0,0900 và 0,0914. Phép khớp nào bị hại nhiều hơn, và vì sao? Nếu không biết trước, bạn tìm ra chỗ gõ nhầm bằng cách nào? Hãy viết một quy tắc cho chính mình: khi nào được bỏ một điểm?
:::

::: exercise exr:hon-how-long {level=2 kind=estimation views=true}
Một sự giảm dần có chu kì bán huỷ khoảng 12 phút. Không ai biết giá trị cuối của nó. Một người bạn lấy 20 số đọc trong 20 phút, mỗi số đúng đến 1 phần trăm của lượng lúc đầu. Dùng bảng ở @sec:hon-how-long để ước lượng xem $k$ sẽ được biết tốt đến đâu. Muốn được 3 phần trăm thì người bạn ấy phải ở lại bao lâu? Hãy phác hình elip của $k$ và giá trị cuối cho lần chạy ngắn và cho lần chạy dài, trong cùng một hình.
:::

## Cho một buổi tối dài

::: exercise exr:hon-limit-of-the-end {level=3 kind=derivation}
Một sự giảm dần được theo dõi đến lúc hết, với nhiều số đọc cách đều nhau, tất cả có cùng một sai số. Có người khớp đường cong và giữ giá trị cuối ở một con số quá lớn một lượng nhỏ $\delta$. Hãy chứng tỏ rằng $k$ ra quá nhỏ một phần bằng $4\delta/c_0$, và $c_0$ không đổi. Vậy một giá trị cuối sai 1 phần trăm không bao giờ làm đường cong mất hơn khoảng 4 phần trăm. Vì sao đường thẳng đơn giản của logarit không có giới hạn như thế?
:::

::: exercise exr:hon-drifting-baseline {level=3 kind=data}
Một dụng cụ theo dõi một phản ứng trong một giờ, từ lúc đầu cứ năm phút một số đọc: 0,6; 37,8; 61,8; 75,3; 83,3; 88,0; 89,9; 91,7; 91,9; 93,1; 91,9; 91,2 và 90,7. Một đường cong bậc một với giá trị cuối tự do cho $k$ = 0,111 ± 0,003 mỗi phút. Hãy nhìn các phần dư của nó: 0,7; −1,5; −0,2; 0,2; 0,7; 1,1; 0,5; 0,9; 0,3; 1,0; −0,5; −1,3; −1,9. Hoạ tiết này nói gì? Hãy tìm một hằng số tốt hơn, và nói rõ bạn đã phải giả định điều gì. Vì sao $r^2$ = 0,999 không an ủi được gì?
:::

::: exercise exr:hon-grid-by-hand {level=3 kind=computation}
Lấy bốn điểm của lần chạy 26: còn lại 236,3; 163,3; 79,1 và 22,3 mmHg ở 4, 8, 16 và 30 phút. Hãy khớp $c = c_0\,\mathrm{e}^{-kt}$ bằng máy tính cầm tay. Với một $k$ cố định, định luật là một đường thẳng qua gốc theo $\mathrm{e}^{-kt}$, nên $c_0$ tốt nhất có một công thức. Dùng nó, tính $Q$ cho $k$ = 0,090; 0,091 và 0,092, rồi tìm chỗ thấp nhất bằng một parabol. So với phép khớp của cả 16 điểm.
:::

::: exercise exr:hon-plan-for-one-percent {level=3 kind=context}
Người ta nhờ bạn tìm một hằng số tốc độ đúng đến 1 phần trăm. Phản ứng có $k$ khoảng 0,005 mỗi phút và tín hiệu 200 đơn vị, và mỗi số đọc đúng đến 1 đơn vị. Bạn không biết giá trị cuối. Từ công việc trước đây, bạn biết rằng các lần chạy khác nhau 3 phần trăm. Hãy lập kế hoạch: một lần chạy dài bao lâu, bao nhiêu số đọc, bao nhiêu lần chạy, và bể nước phải tốt đến đâu, nếu một kelvin làm $k$ thay đổi 11,5 phần trăm? Một đồng nghiệp mời bạn mua một dụng cụ lấy được số đọc nhiều gấp bốn lần. Bạn có mua không?
:::
