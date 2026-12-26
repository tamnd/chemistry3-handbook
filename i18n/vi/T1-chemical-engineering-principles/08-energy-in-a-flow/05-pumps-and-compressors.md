---
title: Bơm và máy nén
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/05-pumps-and-compressors.md
source_hash: c85b91a8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại với hai cái bơm ở đầu chương. Cả hai đều làm tăng áp suất. Một cái nóng lên, cái kia thì không. Bây giờ bạn đã có mọi thứ cần thiết, chỉ thiếu một câu về công.

## Công của một cái trục {#sec:enf-shaft}

::: definition def:enf-shaft-work (Công trên trục) {lean="none: gọi tên một loại năng lượng đi qua đường bao"}
Công đi qua đường bao nhờ một vật quay hoặc đẩy, hoặc qua dây điện, được gọi là **công trên trục**. Công đẩy một dòng qua đường bao không thuộc về nó, vì enthalpy đã tính công ấy rồi. Kí hiệu là $\dot W_\mathrm{s}$, và nó mang dấu dương khi công đi vào hộp.
:::

Hãy đặt đường bao quanh một cái bơm không cho nhiệt đi ra. @eq:enf-flow nói $\dot W_\mathrm{s} = \dot m\,(h_2 - h_1)$. Vậy biết $h_2$ là biết ngay công. Nhưng lấy $h_2$ ở đâu ra?

Hãy nghĩ đến một bước nhỏ nhất. Một cái máy nâng áp suất của một kilôgam lên một chút xíu $\Delta p$. Kilôgam ấy có thể tích $v$. Bước này tốn bao nhiêu? Hãy nhìn lại đoạn nước trong @fig:enf-pushing-in-pushing-out. Đẩy nó vào thì tốn $pv$. Đẩy nó ra ở phía bên kia thì tốn $(p + \Delta p)\,v$, vì áp suất ở đó cao hơn. Cái máy phải trả phần chênh lệch:
$$ \Delta w = v\,\Delta p . $$ {#eq:enf-small-step}

Đó là chìa khoá của mục này: *muốn tăng áp suất thì phải trả theo thể tích mà bạn phải đẩy qua*. Điều này đúng với cái máy tốt nhất có thể có, một cái máy không ma sát. Máy thật thì cần nhiều hơn.

::: figure fig:enf-squeeze-gas-or-water {fig=t1-08-squeeze-gas-or-water width=1}
Một cái vách tiến lại gần. Trong chất khí, các phân tử bay đập vào vách rồi bật ra nhanh hơn lúc đến. Trong chất lỏng, chúng vốn đã đứng sát nhau, và cái vách hầu như không nhích được.
:::

Một kilôgam nước có thể tích 0,0010 m³. Một kilôgam không khí ở 20 °C và 1 bar có 0,841 m³. Như vậy là gấp 841 lần. Bạn đã thấy lời giải của câu đố đang đến gần.

## Thêm bảy bar, hai lần {#sec:enf-two-pumps}

::: example ex:enf-two-pumps (Nước và không khí từ 1 lên 8 bar)
*Câu hỏi.* Một kilôgam cần bao nhiêu công, và nó ấm lên bao nhiêu? Không có nhiệt đi qua vách, và không có ma sát. Bắt đầu ở 20 °C.

*Nước.* Thể tích giữ nguyên. Vậy mọi bước nhỏ đều tốn như nhau, và ta có thể gộp chúng lại:
$$ w = \qty{0.0010}{m^3/kg} \times \qty{700}{kPa} = \qty{0.70}{kJ/kg} . $$
Gần như tất cả đi vào áp suất, hầu như không có gì thành nhiệt. Nước vẫn ở 20 °C.

*Không khí, lần thử đầu.* Nếu tính 700 kPa trong *một* bước, bạn được $0{,}841 \times 700 = 589$ kJ/kg. Nhưng như thế là quá nhiều, vì dọc đường không khí nhỏ lại, và các bước sau tốn ít hơn. Nó cũng nóng lên, và điều đó lại làm nó phình ra. Vậy hãy đi từng bước nhỏ. Sau mỗi bước, tính enthalpy mới, từ đó tính nhiệt độ mới, rồi từ đó tính thể tích mới:

| Số bước | Công, kJ/kg | Nhiệt độ cuối, °C |
| ---: | ---: | ---: |
| 1 | 588,9 | 606 |
| 7 | 290,8 | 309 |
| 70 | 243,8 | 263 |
| 700 | 239,4 | 258,3 |
| 7000 | 239,0 | 257,9 |

*Trả lời.* Không khí cần 239 kJ/kg và đi ra ở 258 °C. Công ấy gấp 340 lần công cho nước.
:::

Trong bảng, bạn thấy các con số dần dần đứng yên. Người có máy tính có thể dừng ở đây. Người có công thức thì đến nơi ngay lập tức. Nếu các bước nhỏ vô cùng, chúng cộng lại thành
$$ \frac{T_2}{T_1} = \left( \frac{p_2}{p_1} \right)^{R/(M c_p)} . $$ {#eq:enf-power-law}

::: derivation der:enf-power-law (Từ những bước nhỏ đến một luỹ thừa)
Trong một bước nhỏ, enthalpy tăng một lượng $\mathrm{d}h = v\,\mathrm{d}p$. Với một chất khí mà các phân tử không hút nhau, có hai điều đúng: $\mathrm{d}h = c_p\,\mathrm{d}T$, và $v = RT/(Mp)$. Vậy
$$ c_p\,\mathrm{d}T = \frac{RT}{M}\,\frac{\mathrm{d}p}{p} , \qquad \frac{\mathrm{d}T}{T} = \frac{R}{M c_p}\,\frac{\mathrm{d}p}{p} . $$
Ở cả hai vế là một thay đổi nhỏ chia cho chính đại lượng ấy. Cộng các mẩu như thế lại thì được một logarit (Tập F1). Vậy $\ln(T_2/T_1) = \frac{R}{M c_p}\,\ln(p_2/p_1)$, và đó là @eq:enf-power-law. Nhiệt độ phải tính bằng kelvin.
:::

::: lean der:enf-power-law
**Máy tính đã kiểm tra điều này.** Lean kiểm tra cả hai chiều. Nếu bước nhỏ đúng ở mọi áp suất lớn hơn không thì nhiệt độ đi theo @eq:enf-power-law, và một chất khí đi trên đường cong này thì tuân theo bước nhỏ. Chính bước nhỏ thì đưa vào làm giả thiết. Nó cần bốn điều: không có nhiệt ra đi, không có ma sát, các phân tử không hút nhau, và $c_p$ không thay đổi theo nhiệt độ.
:::

Với không khí, số mũ là $8{,}314/(28{,}97 \times 1{,}0045) = 0{,}286$, với $c_p$ tính bằng J/(g K). Hãy thử: $293{,}15 \times 8^{0{,}286} = 531$ K, tức là 258 °C. Bảng cũng nói như thế, vậy hai con đường khác nhau đã dẫn đến cùng một con số.

::: figure fig:enf-end-temperature-of-air {fig=t1-08-end-temperature-of-air width=1}
Không khí ở 20 °C bị nén mà không có nhiệt nào đi ra, theo mô hình không ma sát. Mới ở áp suất gấp đôi, nó đã nóng đến 84 °C.
:::

Bây giờ bạn trả lời được câu hỏi ở đầu chương. *Công đi đâu?* Trong bơm nước, công cho một kilôgam gần như không có, nên cũng gần như chẳng có gì để tìm. Trong bơm khí, công nằm trong không khí: cái vách tiến lại gần đã làm các phân tử nhanh hơn (@fig:enf-squeeze-gas-or-water). Không khí nóng làm ấm cái bơm từ bên trong, và cái bơm làm ấm tay bạn. Ở bơm xe đạp, một phần hơi ấm còn đến từ ma sát, vì pít-tông cọ vào thành ống. Mô hình của ta không có phần này.

Còn nếu tay bơm chậm thì sao? Khi bơm chậm, nhiệt có đủ thời gian đi ra qua vách, và không khí nguội hơn. Vì thế mô hình "không có nhiệt đi ra" cho nhiệt độ cao nhất của một cái bơm không ma sát. Bơm thật thì có ma sát, và ma sát làm không khí nóng thêm. Nhiệt đi ra làm nó nguội bớt. Bên nào thắng thì tuỳ cái bơm.

## Nén, làm nguội, rồi lại nén {#sec:enf-in-steps}

Một nhà máy cần không khí 8 bar cho các dụng cụ của mình. Nhưng nhà máy không cần không khí *nóng*, và đằng nào thì nó cũng nguội lại trong đường ống. Thế là mất cả 239 kJ/kg. Có cách nào rẻ hơn không?

Hãy nhìn lại @eq:enf-small-step. Cái giá là thể tích. Không khí nóng có thể tích lớn hơn không khí lạnh. Vậy hãy làm nguội nó *dọc đường*: nén lên 2 bar, làm nguội về 20 °C, nén lên 4 bar, lại làm nguội, và cứ thế.

::: figure fig:enf-compress-in-steps {fig=t1-08-compress-in-steps width=1}
Áp suất theo thể tích của một kilôgam không khí. Diện tích bên cạnh đường cong là công. Ba chặng có làm nguội ở giữa cắt bớt đi một phần.
:::

| Đường đi từ 1 lên 8 bar | Công, kJ/kg | Lúc nóng nhất, °C |
| ---------------------------- | ---: | ---: |
| một mạch | 239 | 258 |
| hai chặng, có làm nguội | 204 | 121 |
| ba chặng, có làm nguội | 193 | 84 |
| luôn ở 20 °C, là giới hạn | 175 | 20 |

Ba chặng tiết kiệm được một phần năm công (@fig:enf-compress-in-steps). Chúng còn đem lại một điều mà nhiều nhà máy coi trọng hơn: cái máy không bao giờ nóng quá 84 °C. Dầu, gioăng và một số chất khí không chịu được 258 °C.

Và đây là một điều lạ. Sau lần làm nguội cuối cùng, không khí lại ở 20 °C, y như lúc đầu. Với một chất khí như thế, $h$ chỉ phụ thuộc vào nhiệt độ. Vậy không khí đi ra có *cùng* enthalpy với không khí đi vào. Thế 193 kJ kia đâu? Hãy đặt đường bao quanh tất cả, kể cả các bộ làm nguội: chúng đã đi ra qua các bộ làm nguội, không sót chút nào. Máy nén là một cái lò sưởi, tiện thể làm ra áp suất. Nhà máy nào khôn khéo thì dùng nó để sưởi ấm phòng.

Vậy bạn đã trả tiền cho cái gì? Không phải cho năng lượng, vì cuốn sổ nói rằng không khí không có thêm chút năng lượng nào. Bạn trả tiền cho thứ không khí *làm được việc*: khi giãn ra, nó đẩy được một cái pít-tông. Cuốn sổ năng lượng không có cột nào cho điều này. Tập P3 sẽ mở cột ấy.

::: figure fig:enf-check-two-pumps {fig=t1-08-check-two-pumps width=1}
Câu hỏi tự kiểm tra. Trong nhà máy có hai cái hộp. Một cái nâng 1 kg/s nước từ 1 lên 80 bar, cái kia nâng 1 kg/s không khí từ 1 lên 1,1 bar. Cái nào có dây điện to hơn?
:::

::: check chk:enf-pumps
1. Hãy trả lời câu hỏi của @fig:enf-check-two-pumps. Với không khí, bạn được phép tính một bước. Vì sao ở đây được phép?
2. Một cái bơm nâng áp suất của nước thêm 7 bar, và cuối cùng cả 0,70 kJ/kg đều biến thành nhiệt vì ma sát. Nước ấm lên bao nhiêu?
3. Vì sao người ta làm hơi nước ngưng thành nước *trước* khi đưa nó trở lại nồi hơi có áp suất cao, mà không nén thẳng hơi nước?
4. Không khí được nén từ 1 lên 8 bar vào buổi tối, khi trời lạnh, và vào buổi trưa, khi trời nóng. Lúc nào một kilôgam cần nhiều công hơn? @eq:enf-small-step nói gì?
:::
