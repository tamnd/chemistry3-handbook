---
title: Hai khách cho một chỗ ngồi
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/05-two-for-one-seat.md
source_hash: 7476ac4a
translator: agent:vi-2026-12
reviewed_by: ""
---

Không khí là một hỗn hợp, và gần như mọi chất khí trong một nhà máy cũng vậy. *Hai chất khí cùng muốn một chỗ ngồi. Ai được chỗ ấy?*

## Thêm một dòng {#sec:sts-one-line-more}

Lấy khí A và khí B với áp suất riêng phần $p_\mathrm{A}$ và $p_\mathrm{B}$. Một chỗ trống nhận vị khách nào đến trước và ở lại. Đó là **hấp phụ cạnh tranh**. Chúng ta viết một cân bằng cho mỗi khí, như trong @eq:sts-balance, và chỉ có một loại chỗ trống chung cho cả hai.

::: derivation der:sts-two-gases (Hai chất khí trên một bề mặt) {lean="none: hai cân bằng với một phần chỗ trống chung"}
Gọi $\theta_0$ là phần chỗ trống. Cân bằng của mỗi khí cho
$$ \theta_\mathrm{A} = K_\mathrm{A}p_\mathrm{A}\,\theta_0, \qquad \theta_\mathrm{B} = K_\mathrm{B}p_\mathrm{B}\,\theta_0. $$ {#eq:sts-two-balances}
Tất cả các phần cộng lại bằng 1, nên $\theta_0\,(1 + K_\mathrm{A}p_\mathrm{A} + K_\mathrm{B}p_\mathrm{B}) = 1$, và
$$ \theta_\mathrm{A} = \frac{K_\mathrm{A}p_\mathrm{A}}{1 + K_\mathrm{A}p_\mathrm{A} + K_\mathrm{B}p_\mathrm{B}}. $$ {#eq:sts-two-gases}
Với B, hãy viết $K_\mathrm{B}p_\mathrm{B}$ trên tử số.
:::

Trong dòng này có ba điều. B không bao giờ chạm vào A, vậy mà nó làm $\theta_\mathrm{A}$ giảm, vì nó ngồi vào các chỗ. Kế đến, cái quyết định là tích $Kp$ chứ không phải $K$. Một khí bị giữ yếu mà áp suất cao vẫn có thể thắng. Và cuối cùng, hãy chia hai phương trình của @eq:sts-two-balances cho nhau:
$$ \frac{\theta_\mathrm{B}}{\theta_\mathrm{A}} = \frac{K_\mathrm{B}}{K_\mathrm{A}}\times\frac{p_\mathrm{B}}{p_\mathrm{A}}. $$ {#eq:sts-selectivity}
Bề mặt nhân tỉ số trong chất khí với một con số cố định, $K_\mathrm{B}/K_\mathrm{A}$. Con số ấy gọi là *độ chọn lọc*.

::: example ex:sts-mixture (80 với 20 trong chất khí)
*Câu hỏi.* Một hỗn hợp có 80 phần trăm A và 20 phần trăm B, áp suất của nó là 1 bar. $K_\mathrm{A} = 1$ và $K_\mathrm{B} = 5$ trên một bar. Ai ngồi trên các chỗ?

*Lời giải.* $K_\mathrm{A}p_\mathrm{A} = 0{,}8$ và $K_\mathrm{B}p_\mathrm{B} = 5\times0{,}2 = 1{,}0$. Vậy $1 + 0{,}8 + 1{,}0 = 2{,}8$, và
$$ \theta_\mathrm{A} = \qty{0.8}{}/\qty{2.8}{} = \qty{0.29}{}, \qquad \theta_\mathrm{B} = \qty{1.0}{}/\qty{2.8}{} = \qty{0.36}{}, \qquad \theta_0 = \qty{0.36}{}. $$

*Kiểm tra.* Ba phần cộng lại bằng 1. Tỉ số trên bề mặt là 1,25 và trong chất khí là 0,25, tức là gấp 5, đúng như @eq:sts-selectivity nói.

*Ý nghĩa.* Trong số các phân tử trên bề mặt, 44 phần trăm là A và 56 phần trăm là B. Chất khí hiếm đã trở thành chất khí đông.
:::

::: figure fig:sts-two-gases {fig=p8-05-two-gases-one-board width=1 interactive=two-gases-one-board}
Trái là chất khí, phải là các chỗ ngồi. Trên màn hình, bạn chỉnh được hỗn hợp và áp suất. Hãy tìm hai hỗn hợp kề nhau mà giữa chúng người thắng thay đổi.
:::

::: figure fig:sts-who-wins {fig=p8-05-who-wins width=1}
Khí A giữ nguyên ở 1 bar, và khí B vào thêm. Bên cạnh một B được giữ mạnh ngang A, A mất chỗ chậm. Bên cạnh một B được giữ mạnh gấp năm, A mất phần lớn số chỗ trước khi B lên đến 1 bar.
:::

## Tách một hỗn hợp như thế nào {#sec:sts-swing}

Một nhà máy dùng điều này theo hai nhịp (@fig:sts-swing). Ở nhịp thứ nhất, hỗn hợp đi qua một tầng hạt ở áp suất cao. Khí bị giữ mạnh ở lại trên các chỗ ngồi, còn khí bị giữ yếu ra ở đầu bên kia. Trước khi tầng hạt đầy, các van được xoay. Ở nhịp thứ hai, áp suất hạ xuống, các chỗ ngồi trống dần, và khí bị giữ mạnh đi ra. Hai tầng hạt thay phiên nhau, nhờ vậy dòng khí không bao giờ dừng.

::: figure fig:sts-swing {fig=p8-05-swing-the-pressure width=1}
Hai nhịp của một tầng hạt. Trái: áp suất cao làm cho các chỗ ngồi đầy khí bị giữ mạnh. Phải: áp suất thấp làm chúng trống trở lại. Các hạt vẫn ở nguyên chỗ.
:::

Ở đây, cái giá của sự giữ mạnh lộ ra. Một chất rắn có $K$ lớn thì chọn giỏi. Nhưng ở áp suất thấp, nó không chịu buông. Hãy nhìn @thm:sts-half-full: với $K$ = 100 trên một bar, ở 0,01 bar vẫn còn một nửa số chỗ có khách. *Một chỗ ngồi tốt để tách khí không phải là chỗ giữ mạnh nhất. Đó là chỗ đầy ở áp suất cao và trống ở áp suất thấp.*

## Phép tính nói được gì, và không nói được gì {#sec:sts-mixture-limits}

Chúng tôi đã tìm một bộ số liệu mở mà trong đó người ta đo hai chất khí cùng lúc trên một chất rắn. Chúng tôi không tìm thấy bộ nào. Với methane và ethane trên MOF-5 thì có số liệu của từng khí riêng [@pygaps2026]. Ở áp suất thấp, lượng ethane được giữ gấp năm lượng methane. Với @eq:sts-two-gases và hai phép khớp, một hỗn hợp có hai phần bằng nhau ở 10 bar cho 83 phần trăm ethane trên chất rắn. Chương trình mã nguồn mở có một lí thuyết tốt hơn cho hỗn hợp và cho ra 88 phần trăm. Hai con số gần nhau. *Và cả hai đều là phép tính. Không số nào là số đo.*

@eq:sts-two-gases còn chứa mọi giả thiết của các mục trước, và thêm một giả thiết nữa: A và B ngồi vào cùng những chỗ, mỗi phân tử một chỗ. Một phân tử dài che nhiều hơn một chỗ, và một phân tử to không chui vào được lỗ hẹp.

Một bộ lọc bằng than cho nước uống cũng dựa vào bức tranh ấy, với một dung dịch thay cho chất khí. Nó không giữ được mọi thứ. Theo nguồn của chúng tôi, nó lấy ra nhiều chất có mùi hoặc có vị, và không có hiệu quả với các chất khoáng, các muối và các chất vô cơ hoà tan [@wikipediacarbonfiltering2026]. Một bộ lọc cụ thể giữ được gì thì tờ giấy của nhà sản xuất kèm theo nó cho biết. Đừng dựa vào trang này để làm bộ lọc, cho nước hay cho không khí. Một phép tính về những chỗ ngồi giống nhau không thể cho bạn biết nước có uống được an toàn hay không.

::: check chk:sts-two
1. Trong @ex:sts-mixture, áp suất tăng lên 10 bar mà hỗn hợp vẫn vậy. $\theta_0$ thay đổi thế nào, và tỉ số $\theta_\mathrm{B}/\theta_\mathrm{A}$ thay đổi thế nào?
2. Khi $K_\mathrm{B}/K_\mathrm{A} = 5$, những áp suất nào của A và B cho số phân tử trên bề mặt bằng nhau?
3. Vì sao một chất rắn giữ hơi nước mạnh là lựa chọn kém khi cần lấy carbon dioxide ra khỏi không khí ẩm?
:::
