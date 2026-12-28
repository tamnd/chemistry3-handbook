---
title: Các quả cầu cho lại câu trả lời cũ
source: content/P6-statistical-thermodynamics/14-rates-from-counting/03-balls-give-the-old-answer.md
source_hash: 8dbd80bb
translator: agent:vi-2026-12
reviewed_by: ""
---

P4 có một bức tranh khác về tốc độ. Hai quả cầu cứng bay đây đó, và chúng phản ứng khi chạm nhau (@law:hit-line-of-centres). Trong đó không có đỉnh, không có trạng thái và không có $h$. Còn phép đếm của chúng ta thì đầy $h$. Cả hai có cùng đúng được không?

## Đỉnh của hai quả cầu {#sec:top-of-two-balls}

Cho hai quả cầu A và B có khối lượng $m_\mathrm{A}$ và $m_\mathrm{B}$, và khi chúng chạm nhau thì hai tâm cách nhau $d$. Vạch trên tấm bản đồ là: *khoảng cách hai tâm bằng $d$*. Ai đến gần hơn thế thì đã phản ứng. Lúc này chưa có ngọn đồi nào.

Một cặp ở trên vạch này có những chuyển động nào? Nó bay như một vật có khối lượng $m_\mathrm{A} + m_\mathrm{B}$. Nó quay, như một cặp có chiều dài cố định $d$ (@fig:top-two-balls). Và hai quả cầu có thể lại gần nhau, nhưng đó là chuyển động qua vạch, nên không tính. Khi còn riêng lẻ, các quả cầu chỉ biết bay.

::: figure fig:top-two-balls {fig=p6-14-two-balls-touch width=1}
Trái, trước đó: hai quả cầu bay, sáu chuyển động. Phải, ở trên vạch: một cặp vừa bay vừa quay, năm chuyển động. Chuyển động thứ sáu là đường đi qua vạch.
:::

::: law law:top-hard-balls (Quả cầu cứng, bằng phép đếm) {lean="none: phép dẫn dưới đây triệt tiêu h bằng tay; một chương trình đã so hai công thức ở 191 nhiệt độ"}
Với hai quả cầu cứng phản ứng ở mỗi lần chạm, phép đếm của @eq:top-rate cho

$$ k_\mathrm{r} = 4\pi d^2\,\sqrt{\frac{kT}{2\pi\mu}} = \pi d^2\,\sqrt{\frac{8kT}{\pi\mu}}, \qquad \mu = \frac{m_\mathrm{A}m_\mathrm{B}}{m_\mathrm{A} + m_\mathrm{B}}. $$ {#eq:top-hard-balls}

Đây là tiết diện nhân với tốc độ tương đối trung bình, đúng như trong bức tranh va chạm.
:::

::: derivation der:top-hard-balls (Các trạng thái của một cặp chạm nhau) {lean="none: đại số với các cái tổng của Chương 4 và 5"}
1. *Bay.* Các cái tổng cho một đơn vị thể tích là $1/\Lambda^3$, mỗi cái có khối lượng riêng của nó. Trong tỉ số $q^\ddagger/(q_\mathrm{A}q_\mathrm{B})$, các khối lượng gộp lại thành
$$ \left(\frac{h^2}{2\pi kT}\right)^{3/2}\left(\frac{m_\mathrm{A} + m_\mathrm{B}}{m_\mathrm{A}m_\mathrm{B}}\right)^{3/2} = \Lambda_\mu^3, $$
tức luỹ thừa bậc ba của bước sóng nhiệt ứng với khối lượng $\mu$.
2. *Quay.* Cặp ấy có mômen quán tính $I = \mu d^2$, và @law:stp-rotation cho $8\pi^2\mu d^2kT/h^2$ trạng thái. Hãy so với $\Lambda_\mu^2 = h^2/(2\pi\mu kT)$. Số trạng thái là
$$ \frac{4\pi d^2}{\Lambda_\mu^2}. $$ {#eq:top-ball-tiles}
3. *Tỉ phần.* Hai thứ gộp lại là $\Lambda_\mu^3\times4\pi d^2/\Lambda_\mu^2 = 4\pi d^2\,\Lambda_\mu$.
4. *Dòng.* Bây giờ $\frac{kT}{h}\,\Lambda_\mu = \sqrt{\frac{kT}{2\pi\mu}}$, và $h$ đã biến mất.
5. *Dạng thứ hai.* $\sqrt{\frac{8}{\pi}} = 4\,\sqrt{\frac{1}{2\pi}}$, nên $4\pi d^2\sqrt{\frac{kT}{2\pi\mu}} = \pi d^2\sqrt{\frac{8kT}{\pi\mu}}$.
:::

Hãy nhìn bước 2. Số cách quay là *bề mặt của một quả cầu* có bán kính $d$, đếm bằng những viên gạch nhỏ có cạnh $\Lambda_\mu$ (@fig:top-pair-as-area). Một cặp đang quay là một điểm đi lang thang trên một quả cầu. Ở Chương 4, các trạng thái tự do là một thể tích, đếm bằng những khối lập phương. Ở đây chúng là một bề mặt, đếm bằng những hình vuông.

::: figure fig:top-pair-as-area {fig=p6-14-turning-pair-as-area width=1 interactive=turning-pair-as-area}
Một nguyên tử hydrogen và một phân tử hydrogen chạm nhau ở 0,2 nm, tại 300 K. Mỗi chấm thay cho một trạng thái quay đang mở, cả quả cầu có 33 chấm. Trong hình động, bạn xoay quả cầu và thay đổi khoảng cách cùng nhiệt độ.
:::

Bước 3 cũng là một bức tranh. Tỉ phần là một lớp vỏ mỏng quanh quả cầu: bề mặt $4\pi d^2$ và bề dày $\Lambda_\mu$. "Ở trên đỉnh" nghĩa là ở trong lớp vỏ này.

::: example ex:top-hard-balls (Hai con đường, với các con số)
Hãy lấy khối lượng của $\ce{H}$ và $\ce{H2}$, 1,008 và 2,016 u, và $d = 0{,}20$ nm, ở 300 K. Giá trị $d$ này là một số tròn, chọn cho ví dụ.

*Theo va chạm.* Khối lượng rút gọn là $\mu = 0{,}672$ u, và tốc độ tương đối trung bình là 3074 m/s. Hình tròn có diện tích $\pi d^2 = 0{,}1257$ nm². Tích của chúng là $3{,}86\times10^{-10}$ cm³/s.

*Theo phép đếm.* Bước sóng là $\Lambda_\mu = 0{,}1230$ nm. Bề mặt là $4\pi d^2 = 0{,}5027$ nm², nên có $0{,}5027/0{,}1230^2 = 33{,}2$ trạng thái quay. Lớp vỏ có thể tích $0{,}5027\times0{,}1230 = 0{,}0618$ nm³, tức $6{,}18\times10^{-23}$ cm³. Nhân với $kT/h = 6{,}251\times10^{12}$ 1/s, ta được $3{,}86\times10^{-10}$ cm³/s.

*Nhìn lại.* Hai con số khớp nhau ở mọi chữ số mà máy tính in ra. Chúng là cùng một công thức trong hai bộ quần áo.
:::

::: figure fig:top-both-roads {fig=p6-14-collisions-or-count width=1}
Hai con đường đặt cạnh nhau. Bên trái, các tốc độ được cộng trước. Bên phải, các trạng thái được đếm trước. Dòng cuối cùng giống nhau.
:::

## Vì sao đó không phải là ngẫu nhiên {#sec:top-no-accident}

Hãy tạm quên $h$. Hãy ngồi trên quả cầu A và nhìn các quả cầu B bay qua. Một lần chạm là một lần đi qua mặt cầu bán kính $d$, từ ngoài vào trong. Vậy số lần chạm là *dòng qua một bề mặt*. Diện tích là $4\pi d^2$, và dòng qua một đơn vị diện tích là $\rho\sqrt{kT/(2\pi\mu)}$ (@eq:top-flux). Đó chính là @eq:top-hard-balls.

Bức tranh cũ thì quét một hình tròn qua chất khí. Hình tròn có diện tích $\pi d^2$, bằng một phần tư bề mặt của quả cầu. Nó chuyển động với trọn tốc độ trung bình, tức bốn lần $\sqrt{kT/(2\pi\mu)}$. Số bốn chuyển từ thừa số này sang thừa số kia. Cả hai vẽ ra cùng những lần chạm ấy.

Vậy với các quả cầu, phép đếm chỉ là một con đường dài hơn. Cái được của nó là nó không dừng lại ở các quả cầu. @fig:top-last-digit cho thấy hai con đường từ 100 đến 2000 K.

::: figure fig:top-last-digit {fig=p6-14-same-to-the-last-digit width=1}
Hằng số tốc độ của hai quả cầu trong @ex:top-hard-balls. Đường: theo va chạm. Vòng tròn: theo phép đếm trạng thái, ở tám nhiệt độ. Cả hai do chúng tôi tính.
:::

## Một ngọn đồi trên quả cầu {#sec:top-hill-on-the-ball}

Bây giờ hãy cho các quả cầu một ngọn đồi: năng lượng ở khoảng cách $d$ là $E_0$. Trong phép đếm, đó là thêm một thừa số, cái giá:

$$ k_\mathrm{r} = \pi d^2\,\sqrt{\frac{8kT}{\pi\mu}}\;\mathrm{e}^{-E_0/(RT)}. $$ {#eq:top-balls-with-hill}

Đây là *đường nối hai tâm* của P4. Ở đó cần một tích phân trên mọi cuộc gặp, vì chỉ phần năng lượng dọc theo đường nối hai tâm mới có ích. Điều kiện ấy đi đâu rồi? Nó vẫn ở đây. Một cuộc gặp xiên là một cặp vừa chạm nhau vừa quay. Năng lượng của phần xiên là năng lượng quay ở trên đỉnh. Nó được đếm ở đó, trong $4\pi d^2/\Lambda_\mu^2$ trạng thái, và nó không giúp gì cho việc qua vạch.

::: check chk:top-larger-ball
@fig:top-larger-ball vẽ hai cặp có khối lượng như nhau. Ở cặp bên phải, $d$ lớn gấp đôi. *(a)* Số trạng thái quay tăng lên mấy lần? *(b)* $k_\mathrm{r}$ tăng lên mấy lần? *(c)* Cả $d$ lẫn nhiệt độ đều tăng gấp đôi. Bây giờ (a) và (b) cho gì?
:::

::: figure fig:top-larger-ball {fig=p6-14-check-larger-ball width=1}
Dành cho câu hỏi tự kiểm tra. Các khối lượng giống nhau, chỉ khoảng cách lúc chạm là khác.
:::

Các quả cầu là trường hợp mà lúc chạm không gì có thể trục trặc: phía nào cũng tốt như phía nào. Phân tử thật thì có các phía. Điều đó tốn bao nhiêu? Hãy để một con số đo được trả lời.
