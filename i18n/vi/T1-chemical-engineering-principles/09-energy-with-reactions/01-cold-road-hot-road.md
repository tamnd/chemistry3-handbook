---
title: Đường lạnh, đường nóng
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/01-cold-road-hot-road.md
source_hash: 0f2dd5d5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn biết một nồi hơi lấy được bao nhiêu nhiệt từ một ngọn lửa khí đốt. Thế là bạn tìm nhiệt của phản ứng. Bảng cho giá trị ở 25 °C. Nhưng có ngọn lửa nào 25 °C đâu! Khí cháy ở trên 1000 °C rất nhiều, rồi rời nồi hơi ở 200 °C. Vậy bây giờ phải có một bảng cho 1500 °C, và một bảng nữa cho 200 °C sao?

Không cần bảng nào trong hai bảng ấy. Bạn cần một bảng và một ý hay.

## Hãy đi con đường bạn biết {#sec:enr-cold-road}

Hãy nghĩ đến một ngọn núi. Bạn xuất phát từ một trạm nghỉ và kết thúc ở một trạm nghỉ khác, và bạn muốn biết trạm thứ hai cao hơn bao nhiêu. Có một con đường nóng và một con đường lạnh. Đường nóng leo tít lên vách đá rồi lại đi xuống. Đường lạnh chạy dọc bờ hồ rồi lên dốc một chút ở cuối. Cả hai đến cùng một trạm. Vậy cả hai lên thêm cùng một độ cao.

Enthalpy là một độ cao như thế. Nó phụ thuộc vào trạng thái của chất, không phụ thuộc vào con đường đã đi để đến trạng thái ấy. Đó là định luật Hess (@sec:hea-hess-law). Đó cũng là toàn bộ mẹo của chương này.

::: figure fig:enr-cold-road-hot-road {fig=t1-09-cold-road-hot-road width=1}
Hai con đường đi từ methane và không khí ở 25 °C đến khí trong ống khói ở 200 °C. Trên đường nóng, khí cháy, nóng lên rồi được làm nguội. Trên đường lạnh, nó phản ứng ở 25 °C rồi mới được làm ấm. Hiệu giữa độ cao đầu và độ cao cuối là như nhau.
:::

*Đường nóng* là điều thật sự xảy ra. Khí cháy, và lúc đầu toàn bộ nhiệt còn nằm trong nó, nên nó nóng lên. Sau đó nó truyền nhiệt cho nước của nồi hơi và nguội xuống 200 °C.

*Đường lạnh* là điều chúng ta tính. Ta cho các khí phản ứng ở 25 °C, như có một nhà ảo thuật giữ nguyên nhiệt độ. Việc này đã có bảng. Sau đó ta làm ấm các sản phẩm từ 25 lên 200 °C. Việc này cũng có bảng.

Trên đời chẳng có gì đi theo đường lạnh. Điều đó không sao. Một con đường không ai đi vẫn cho bạn biết độ cao của trạm nghỉ (@fig:enr-cold-road-hot-road).

::: example ex:enr-methane (Một mol methane)
*Câu hỏi.* Methane cháy, lúc đầu và lúc cuối tất cả đều ở 25 °C. Với một mol thì có bao nhiêu nhiệt?

*Phản ứng.* $\ce{CH4 + 2O2 -> CO2 + 2H2O}$.

*Bảng* cho nhiệt tạo thành theo kJ/mol: methane $-74{,}87$, carbon dioxide $-393{,}52$, nước ở thể hơi $-241{,}83$, và oxygen 0 [@nistmethane2026; @nistheats2026].

*Sản phẩm trừ chất phản ứng* (@eq:hea-formation), với nước ở thể hơi:
$$ \Delta_\mathrm{r}H = \qty{-393.52}{kJ/mol} + 2 \times (\qty{-241.83}{kJ/mol}) - (\qty{-74.87}{kJ/mol}) = \qty{-802.3}{kJ/mol} . $$

*Còn nếu nước thành chất lỏng?* Mỗi mol nước cho thêm 44,0 kJ khi hoá thành giọt ở 25 °C. Có hai mol như thế:
$$ \qty{-802.3}{kJ/mol} - 2 \times \qty{44.0}{kJ/mol} = \qty{-890.3}{kJ/mol} . $$

*Nhìn lại.* Cả hai số đều âm, nên nhiệt đi *ra*. Chúng hơn kém nhau $890{,}3/802{,}3 = 1{,}11$ lần. Con số nhỏ này đã làm nhiều người mua nồi hơi hiểu lầm, và Mục 9.2 nói về nó.
:::

## Các nguyên tố là mực nước biển {#sec:enr-sea-level}

Ở Chương 8, bạn được đặt mốc 0 của enthalpy ở đâu tuỳ ý. Nước có mốc 0 riêng, đường có một mốc 0 khác (@sec:enf-own-zero). Làm thế được là vì chất nào đi vào thì cũng đi ra. Mốc 0 của nó có mặt ở cả hai vế và triệt tiêu.

Bây giờ thì hết rồi. Methane đi vào mà không đi ra. Nếu methane có mốc 0 của riêng nó và carbon dioxide có một mốc 0 khác thì hiệu giữa chúng chẳng có nghĩa gì. Khác nào đo trạm nghỉ này từ mặt biển, còn đo trạm nghỉ kia từ sàn của một tầng hầm.

Vậy mọi chất cần *cùng một* mực nước biển. Methane, oxygen, carbon dioxide và nước có gì chung? Các nguyên tử. Ta lấy các nguyên tố ở dạng thường gặp, ở 25 °C, làm mực nước biển, và nhiệt tạo thành là độ cao của một chất so với mặt biển, ở trên hay ở dưới (@fig:enr-elements-as-sea-level).

::: figure fig:enr-elements-as-sea-level {fig=t1-09-elements-as-sea-level width=1}
Nhiệt tạo thành vẽ thành độ cao. Các nguyên tố là mực nước biển. Phần lớn các chất ở đây nằm dưới mặt nước, và một phản ứng đi xuống thì toả nhiệt.
:::

Nếu chất ấm hơn 25 °C thì nó nằm cao hơn một chút. Đó là phần làm ấm, và với một mol ta viết là $\Delta h(T)$. Vậy độ cao của một mol ở nhiệt độ $T$ là
$$ h(T) = \Delta_\mathrm{f}H^\circ + \Delta h(T) , \qquad \Delta h(\qty{25}{\degree C}) = 0 . $$ {#eq:enr-height}

Bảng này cho phần làm ấm của bốn chất khí trong ống khói. Trang của NIST về mỗi chất khí có một phương trình cho nó, và chúng tôi đã thay các nhiệt độ vào [@nistheats2026].

| Làm ấm một mol từ 25 °C, kJ | 100 °C | 150 °C | 200 °C | 500 °C | 1000 °C | 1500 °C | 2000 °C |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| carbon dioxide | 2,91 | 4,97 | 7,12 | 21,4 | 48,6 | 77,8 | 108,0 |
| hơi nước | 2,53 | 4,25 | 5,98 | 17,0 | 37,7 | 61,4 | 87,0 |
| oxygen | 2,22 | 3,73 | 5,25 | 14,9 | 32,4 | 50,7 | 69,6 |
| nitơ | 2,19 | 3,65 | 5,12 | 14,2 | 30,6 | 48,0 | 66,0 |

Table: Phần làm ấm $\Delta h(T)$ của một mol khí.

Hãy so nó với 802 kJ của phản ứng. Làm ấm một mol nitơ thêm 175 độ chỉ mất 5 kJ. *Phản ứng chuyển nhiều năng lượng hơn hẳn so với thay đổi nhiệt độ.* Vì thế chỉ một ít khí đốt đã làm nóng được rất nhiều nước.

## Sổ của một cái hộp có phản ứng {#sec:enr-account}

Bây giờ ta có đủ mọi thứ. Hãy đặt các độ cao của @eq:enr-height vào phép cân bằng của Chương 8, và đếm bằng mol thay cho kilôgam.

::: theorem thm:enr-reaction-in-a-flow (Phép cân bằng năng lượng của một cái hộp ở trạng thái dừng có phản ứng) {lean="none: điều này suy ra từ định luật tự nhiên của Chương 8, và trang sách trình bày cách suy ra"}
Các dòng đi qua một cái hộp, và bên trong không có gì thay đổi theo thời gian. Trong hộp có một phản ứng với độ tiến triển $\dot\xi$ trong mỗi giây. $\Delta_\mathrm{r}H$ là biến thiên enthalpy của phản ứng ở 25 °C, và $\Delta h_i(T)$ là phần làm ấm một mol chất $i$ từ 25 °C lên $T$. Khi đó
$$ \dot Q + \dot W_\mathrm{s} = \dot\xi\,\Delta_\mathrm{r}H + \sum_\mathrm{out} \dot n_i\,\Delta h_i(T_\mathrm{out}) - \sum_\mathrm{in} \dot n_i\,\Delta h_i(T_\mathrm{in}) . $$ {#eq:enr-flow}
:::

Chữ "out" ở dưới chỉ dòng ra, chữ "in" chỉ dòng vào.

*Vì sao?* @thm:enf-flow nói rằng nhiệt và công bằng enthalpy của mọi thứ đi ra trừ enthalpy của mọi thứ đi vào. Mỗi mol có độ cao $\Delta_\mathrm{f}H^\circ_i + \Delta h_i$. Các phần có $\Delta h_i$ đã nằm trong phương trình. Còn lại các phần có $\Delta_\mathrm{f}H^\circ_i$. Với mỗi chất, chúng được nhân với "số mol ra trừ số mol vào", và đó là $\nu_i\,\dot\xi$ (@def:eqp-extent). Vậy tổng của chúng là $\dot\xi \sum \nu_i\,\Delta_\mathrm{f}H^\circ_i$, tức là $\dot\xi\,\Delta_\mathrm{r}H$ (@eq:hea-formation).

Nói bằng lời: *làm nguội mọi thứ đi vào về 25 °C, cho chúng phản ứng ở đó, rồi làm ấm mọi thứ đi ra.* Ba phần của phương trình là ba phần của đường lạnh, xếp theo thứ tự khác.

::: figure fig:enr-look-here-first {fig=t1-09-look-here-first width=1}
Hãy nhìn vào đây trước. Nhiên liệu và không khí đi vào với một nhiệt độ, khói đi ra với một nhiệt độ khác. Độ cao của mỗi dòng gồm hai phần. Mũi tên đỏ là thứ bạn muốn biết.
:::

Trước khi tính, hãy vẽ cái hộp và ghi nhiệt độ vào từng mũi tên (@fig:enr-look-here-first). Sau đó chẳng ai cần đến phương trình nữa. Bạn chỉ cần một bảng ba hàng (@fig:enr-steps-of-the-account).

::: figure fig:enr-steps-of-the-account {fig=t1-09-steps-of-the-account width=1}
Sổ của nồi hơi viết thành bảng ba bước, cho một mol methane, 20 phần trăm không khí dư và khói 200 °C.
:::

::: example ex:enr-boiler (Nước của nồi hơi nhận được gì)
*Câu hỏi.* Một mol methane cháy với 20 phần trăm không khí dư. Khí đốt và không khí đi vào ở 25 °C. Khói rời nồi hơi ở 200 °C. Nước nhận được bao nhiêu nhiệt?

*Bước 1, đi vào.* Tất cả đã ở 25 °C sẵn, nên phần này bằng 0.

*Bước 2, phản ứng ở 25 °C.* $1 \times (-802{,}3) = -802{,}3$ kJ. Nước đi ra ở thể hơi, nên ta lấy số này chứ không lấy số kia.

*Bước 3, đi ra.* Ta làm ấm 1 mol carbon dioxide, 2 mol nước, 0,40 mol oxygen và 9,03 mol nitơ lên 200 °C, theo bảng ở @sec:enr-sea-level:
$$ 1 \times \qty{7.12}{} + 2 \times \qty{5.98}{} + \qty{0.40}{} \times \qty{5.25}{} + \qty{9.03}{} \times \qty{5.12}{} = \qty{67.4}{kJ} . $$

*Tổng* là $-802{,}3 + 67{,}4 = -734{,}9$ kJ. Nó âm, nên 734,9 kJ đi *ra* khỏi hộp, vào nước.

*Nhìn lại.* Trong 802,3 kJ có 67,4 kJ đi ra theo ống khói. Đó là 8,4 phần trăm, và hơn hai phần ba số ấy nằm trong nitơ, chất chẳng làm gì cả.
:::

## Tự tay vặn phản ứng {#sec:enr-by-hand}

Trong phương trình, độ tiến triển chỉ là một thừa số bình thường. Một nửa lượng khí đốt cho một nửa lượng nhiệt. Nghe thì tẻ nhạt, nhưng đó lại là điều hữu ích nhất ở nó. Ai vặn van khí đốt là vặn được nhiệt, và không cần gì khác.

::: figure fig:enr-reaction-turned-by-hand {fig=t1-09-reaction-turned-by-hand width=1 interactive=enr-reaction-by-hand}
Mỗi giây một mol methane, tất cả ở 25 °C. Phần phản ứng càng lớn thì dòng đi ra nằm càng thấp, và càng nhiều nhiệt thoát ra. Trong bản chuyển động, bạn tự đặt phần phản ứng.
:::

Còn chiều ngược lại? Trong lò nung vôi, đá vôi phân huỷ, $\ce{CaCO3 -> CaO + CO2}$. Ở đây các sản phẩm nằm *cao hơn* đá vôi, 178,3 kJ cho mỗi mol (@sec:hea-the-table). Vậy $\dot\xi\,\Delta_\mathrm{r}H$ dương, và nhiệt phải đi *vào* hộp. Nếu không ai đưa nhiệt vào thì lò nguội dần và phản ứng dừng lại. Phản ứng toả nhiệt có thể tự duy trì. Phản ứng thu nhiệt thì phải được cấp nhiệt.

::: figure fig:enr-check-sign {fig=t1-09-check-sign width=1}
Câu hỏi tự kiểm tra. Ba phản ứng ở 25 °C, với độ cao trước và sau. Ở hộp nào nhiệt đi vào?
:::

::: check chk:enr-sign
1. Trả lời câu hỏi của @fig:enr-check-sign.
2. Khí đốt và không khí của @ex:enr-boiler đi vào ở 150 °C, vì khói đã làm ấm chúng trong một bộ trao đổi nhiệt. Hàng nào của bảng thay đổi, và nước nhận nhiều nhiệt hơn hay ít hơn?
3. Một sinh viên lấy mốc 0 của mỗi chất ở 25 °C, "như trong Chương 8", và tính ra 67,4 kJ cho nồi hơi của @ex:enr-boiler, với dấu cộng. Sinh viên ấy bỏ sót gì, và dấu nói lên điều gì?
4. Vì sao ta không cần nhiệt phản ứng ở 1500 °C?
:::
