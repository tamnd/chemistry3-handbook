---
title: Một phần tư giây
source: content/T4-industrial-chemistry/09-cracking/03-a-quarter-of-a-second.md
source_hash: e3095972
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 600 °C ethane (etan) cần nhiều phút mới vỡ. Ở 850 °C phần lớn ethane vỡ giữa hai tiếng tích tắc của đồng hồ. Mục này đo sự vội vã ấy bằng các con số, rồi đặt câu hỏi của cả chương: khi nào phải dừng?

## Đồng hồ của cái ống {#sec:crk-clock}

Một dây chuyền có nhiều bước. Nhưng chừng nào đường quay lại chưa đáng kể thì cả hệ cư xử đơn giản: ethane mất đi với một tốc độ tăng theo lượng ethane. Đó là phản ứng bậc một (@def:fas-half-life).

::: proposition prop:crk-first-order (Phần còn lại) {lean="none: định luật bậc một của P2 với hằng số của một mô hình"}
Một chất khí ở lại trong thời gian $t$ tại một nhiệt độ, và nguyên liệu của nó vỡ với hằng số tốc độ $k$. Chừng nào đường quay lại chưa đáng kể thì phần còn lại là
$$ \frac{n}{n_0} = \mathrm{e}^{-kt}, \qquad\text{và chu kì bán huỷ là}\qquad t_{1/2} = \frac{\ln 2}{k}. $$ {#eq:crk-first-order}
:::

Chúng ta cần một con số cho $k$, và phải thành thật về nó. Chúng tôi không tìm được bảng mở nào có các hằng số đo được mà chúng tôi in lại được. Vì vậy chúng tôi dùng một *mô hình* của riêng mình:

$$ k = 4.5\times10^{13}\ \text{s}^{-1}\cdot \mathrm{e}^{-\qty{272000}{}/(RT)}, $$ {#eq:crk-model-rate}

với $RT$ tính bằng J/mol. Mô hình được chọn sao cho độ lớn đúng: vài giây ở 700 °C và vài phần trăm giây ở 850 °C. Đừng coi nó là một định luật đo được.

::: example ex:crk-half-life (Bốn chu kì bán huỷ)
*Câu hỏi.* Trong mô hình, chu kì bán huỷ của ethane ở 700, 800, 850 và 900 °C dài bao nhiêu?

*Kế hoạch.* Đưa nhiệt độ tính bằng kelvin vào @eq:crk-model-rate, rồi chia $\ln 2$ cho $k$.

*Với 850 °C.* $T = 1123$ K, và $272{\,}000/(8{,}314\times1123{,}15) = 29{,}13$. Vậy $k = 4{,}5\times10^{13}\times\mathrm{e}^{-29{,}13} = 10{,}1$ s⁻¹, và chu kì bán huỷ là $0{,}693/10{,}1 = 0{,}069$ s.

*Cả bốn cùng nhau.*

| Nhiệt độ, °C | $k$, s⁻¹ | Chu kì bán huỷ, s |
| ---: | ---: | ---: |
| 700 | 0,11 | 6,1 |
| 800 | 2,6 | 0,27 |
| 850 | 10,1 | 0,069 |
| 900 | 34,9 | 0,020 |

*Nhìn lại.* 200 độ làm phản ứng nhanh gấp 300 lần. Trong vùng làm việc của lò cracking, nóng thêm 10 độ thì chu kì bán huỷ ngắn đi khoảng một phần tư.
:::

::: figure fig:crk-half-life-ladder {fig=t4-09-half-life-ladder width=1}
Chu kì bán huỷ của ethane từ 600 đến 900 °C, trong mô hình. Mỗi vạch của lưới dài gấp mười lần vạch ngay dưới nó. Các dải cho biết những việc khác cũng mất chừng ấy thời gian.
:::

@fig:crk-half-life-ladder cho thấy nó rơi từ hàng phút xuống một cái chớp mắt. Ở 850 °C, bạn chưa chớp mắt xong thì một nửa ethane đã mất.

::: example ex:crk-time-in-the-tube (Chỗ định luật đơn giản hết hiệu lực)
*Câu hỏi.* Ở 850 °C, sau 0,1; 0,2 và 0,4 s thì bao nhiêu ethane đã phản ứng?

*Kế hoạch.* Phần đã phản ứng là $1 - \mathrm{e}^{-kt}$ với $k = 10{,}1$ s⁻¹.

*Các con số.* Các số mũ là 1,01; 2,02 và 4,03, nên 64, 87 và 98 phần trăm đã phản ứng.

*Có thể như thế không?* Không. @ex:crk-steam nói rằng ở 850 °C và 2 bar, ethane đi được đến 73 phần trăm, hoặc đến 80 khi có hơi nước. 87 và 98 phần trăm nằm quá điểm cuối của con đường.

*Nhìn lại.* Định luật trong @prop:crk-first-order có một điều kiện: đường quay lại phải không đáng kể. Ở 0,1 s điều đó gần đúng. Ở 0,2 s thì sai. Khi một con số tính ra vượt qua cân bằng thì công thức đã ra khỏi phạm vi của nó, và phép tính sẽ không báo cho bạn biết.
:::

## Ethene là một ga dọc đường {#sec:crk-station}

Bây giờ hãy đặt tất cả vào một hình: đường đi tới, đường quay lại, và con đường chậm đi tiếp đến muội. @fig:crk-stop-in-time làm việc đó cho một chất khí ở 850 °C.

::: figure fig:crk-stop-in-time {fig=t4-09-stop-in-time width=1 interactive=end-of-the-tube}
100 phân tử ethane ở 850 °C và 2 bar, với nửa phân tử hơi nước cho mỗi phân tử. Các đường cong là một mô hình: tốc độ của ethane là @eq:crk-model-rate, còn tốc độ tạo muội là tự nghĩ ra, sao cho hình có dáng đúng. Đường chấm là chỗ ống kết thúc.
:::

Hãy đọc đường của ethene (etilen) từ bên trái. Đầu tiên nó lên dốc đứng. Rồi ethane vơi dần, và đường quay lại làm nó lên chậm đi. Ở 0,21 s nó lên đến đỉnh, 65 trong 100. Sau đó nó *đi xuống*, vì lúc này ethene thành muội nhanh hơn ethane kịp bù vào. Sau nửa giây còn 54, và sau hai giây còn 22.

Vậy câu trả lời cho câu hỏi của chương là: **ít hơn.** Thời gian gấp đôi không cho ethene gấp đôi, và cũng không cho nhiều hơn một chút. Khí đã đi quá ga của nó.

> **Trên đỉnh đồi.** Lúc tốt nhất để dừng là khi ethene được tạo ra nhanh đúng bằng nó mất đi. Trước lúc ấy bạn phí ethane, sau lúc ấy bạn phí ethene.

Lò thật không chờ đến đỉnh. Ngay trước đỉnh vẫn còn nhiều ethane đi ra, nhưng số ethane này không mất. Nó đi thêm một vòng (@sec:crk-goes-back). Còn ethene đã thành muội thì mất hẳn. Vì thế nhà máy dừng sớm. Trong các ví dụ của chúng ta, nhà máy dừng khi 65 phần trăm ethane đã phản ứng.

Vậy sao không chạy ở nhiệt độ thấp hơn và lâu hơn? Hãy dời nhiệt độ trong hình. Ở 800 °C, lúc tốt nhất là 0,6 s và cho 53 trong 100. Ở 900 °C, lúc ấy là 0,07 s và cho 74. Trong mô hình, nóng lên thì cả hai phản ứng đều nhanh hơn, nhưng phản ứng tốt được lợi nhiều hơn, vì ngọn đồi của nó cao hơn. Vì vậy lò cracking nóng đến mức thép của nó cho phép, và ngắn đến mức thiết bị làm mát của nó cho phép.

## Dừng lại! {#sec:crk-quench}

Làm sao dừng được một phản ứng chỉ kéo dài vài phần mười giây? Không van nào đủ nhanh, và chẳng có gì để lấy đi. Chỉ có một cách: rút nhiệt ra.

::: definition def:crk-quench (Làm lạnh đột ngột) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Làm lạnh đột ngột** là làm nguội nhanh đến mức phản ứng dừng ngay tại chỗ, trước khi các sản phẩm của nó kịp đi tiếp.
:::

@fig:crk-line-of-temperature đi theo chất khí qua nhà máy. Khí vào ở khoảng 600 °C. Trong lò nó lên đến 840 đến 860 °C [@xu2024]. Sau lò, nó gặp những ống hẹp có nước bao quanh. Ở đó nhiệt độ của nó rơi hàng trăm độ trong vài phần trăm giây.

::: figure fig:crk-line-of-temperature {fig=t4-09-line-of-temperature width=1}
Nhiệt độ của khí trên đường đi. Nhiệt độ trước và sau lò lấy từ một mô hình nhà máy đã công bố. Dáng của các đường cong và các khoảng thời gian là của chúng tôi.
:::

Nguội đến đâu là đủ? Mô hình nói rằng ở 850 °C một nửa ethane vỡ trong 0,07 s. Ở 700 °C cần 6 s, và ở 600 °C cần gần năm phút. Vậy 200 độ đầu tiên làm gần hết công việc. Sau đó nhà máy có thể thong thả.

Nhiệt ấy không bị vứt đi. Nước quanh các ống hẹp sôi và thành hơi nước ở áp suất cao, và hơi nước này chạy những cỗ máy lớn của phần lạnh [@doeethylene2000]. Cái phanh của phản ứng là động cơ của nhà máy.

## Một cái ống bít dần từ bên trong {#sec:crk-soot}

Dù làm lạnh giỏi đến đâu cũng không cứu được tất cả. Ngày này qua ngày khác, một ít carbon bám lên thành ống. Người trong nhà máy gọi nó là *cốc*. Nó là một vị khách tồi. Nó chiếm chỗ, nên khí phải len qua. Và nó ngăn nhiệt đi vào, nên thép phải nóng hơn để làm cùng một việc (@fig:crk-soot-in-a-tube).

::: figure fig:crk-soot-in-a-tube {fig=t4-09-soot-in-a-tube width=1}
Một cái ống trong ngày đầu và sau vài tuần, cắt ngang. Lớp cốc được vẽ dày quá mức thật để bạn nhìn thấy nó.
:::

Sau vài tháng, lò phải ngừng để dọn lớp cốc ấy đi [@wikipediasteamcracking2026]. Đó là thêm một lí do để có hơi nước, để giữ thời gian ngắn, và để chọn nguyên liệu không quá nặng. Nó cũng giải thích điều bạn thấy ở một nhà máy lớn: một dãy lò đứng cạnh nhau. Một lò có thể nghỉ trong khi các lò kia làm việc.

::: figure fig:crk-check-stay-longer {fig=t4-09-check-stay-longer width=0.9}
Cho câu hỏi 3. Lượng ethene ra khỏi một ống theo thời gian ở trong ống, vẽ theo mô hình.
:::

::: check chk:a-quarter-of-a-second
1. Ở một nhiệt độ, chu kì bán huỷ là 0,10 s. Sau 0,3 s còn lại bao nhiêu ethane, nếu đường quay lại không đáng kể?
2. Công thức của bạn nói rằng 99 phần trăm ethane đã phản ứng. Cân bằng cho phép 73 phần trăm. Con số nào sai, và vì sao?
3. Một ống kết thúc ở A, B hoặc C trong @fig:crk-check-stay-longer. Ở đâu có nhiều ethene ra nhất? Một nhà máy đưa được ethane đi thêm một vòng sẽ dừng ở đâu?
4. Vì sao làm lạnh đột ngột có tác dụng, dù nó không lấy đi phân tử nào?
:::
