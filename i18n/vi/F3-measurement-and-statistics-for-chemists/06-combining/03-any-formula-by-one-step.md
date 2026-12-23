---
title: Công thức nào cũng được, chỉ bằng một bước
source: content/F3-measurement-and-statistics-for-chemists/06-combining/03-any-formula-by-one-step.md
source_hash: d941cf23
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy đo pH của bạn hiện 4,30, và hãng làm máy ghi ±0,02. Bạn biết nồng độ ion hydrogen rõ đến đâu? Nó là $10^{-4{,}30} = \qty{5.01e-5}{mol/L}$. Đây không phải tổng, cũng không phải tích, nên cả hai quy tắc đều không dùng được.

Ta có nên đi tìm quy tắc thứ ba, cho luỹ thừa của mười không? Rồi quy tắc thứ tư cho logarit, thứ năm cho hàm sin? Nhiều cuốn sách có một bảng như vậy. Bạn không cần đến nó. Bạn hỏi được chính công thức.

## Hãy hỏi công thức {#sec:prp-one-step}

Nếu pH là 4,32 chứ không phải 4,30 thì ra bao nhiêu? Cứ bấm máy: $10^{-4{,}32} = \qty{4.79e-5}{mol/L}$. Còn với 4,28 thì được $\qty{5.25e-5}{mol/L}$. Vậy một bước 0,02 trong pH làm nồng độ dịch đi khoảng $\qty{0.23e-5}{mol/L}$, tức 4,6 phần trăm. Thế là xong.

Bạn không cần biết logarit làm gì. Bạn dịch đại lượng đầu vào đi một đoạn bằng độ không đảm bảo của nó, rồi xem kết quả dịch đi bao xa (@fig:prp-ph-step).

::: figure fig:prp-ph-step {fig=f3-06-ph-step width=0.9}
Từ pH đến nồng độ. Bước trên trục nằm ngang là độ không đảm bảo của máy, và bước ở bên cạnh là cái mà nó biến thành. Trên đoạn ngắn này đường cong gần như là đường thẳng.
:::

Nói theo lời của Tập F1, đường cong chuyển tiếp bước ấy bằng độ dốc của nó (@sec:slo-rise-over-run). Ở chỗ đường cong dốc, một bước nhỏ bên dưới thành một bước lớn ở bên cạnh. Ở chỗ nó phẳng, độ không đảm bảo gần như biến mất. Trong @fig:prp-slope-carries bạn có thể kéo điểm dọc theo một đường cong và xem điều đó.

::: figure fig:prp-slope-carries {fig=f3-06-slope-carries width=0.95 interactive=slope-carries}
Một đường cong, và cùng một bước ở hai chỗ. (a) Ở đoạn dốc, bước đi ra thật lớn. (b) Ở đoạn phẳng, hầu như chẳng còn lại gì.
:::

## Mỗi lần một đại lượng đầu vào {#sec:prp-one-at-a-time}

Nếu có nhiều đại lượng đầu vào hơn thì sao? Hãy hỏi cùng câu ấy cho từng đại lượng, còn mọi đại lượng khác giữ ở giá trị tốt nhất. Mỗi câu trả lời là phần góp của đại lượng ấy. Các phần góp có nguyên nhân riêng rẽ, nên bình phương của chúng cộng lại.

::: derivation der:prp-step (Cách làm từng bước) {lean="none: một phép gần đúng, vì nó coi một đoạn ngắn của đường cong là đường thẳng"}
1. Ở gần một điểm, một đường cong trơn gần như là đường thẳng. Vậy nếu đại lượng đầu vào $x_1$ lệch một sai số nhỏ $e_1$ thì kết quả lệch $c_1 e_1$, với $c_1$ là độ dốc.
2. Nếu nhiều đại lượng đầu vào cùng lệch thì các phần góp cộng lại: $e = c_1 e_1 + c_2 e_2 + \dots$ Mỗi phần nhỏ đến mức độ dốc theo $x_1$ không cảm thấy sai số của $x_2$. Đó lại là góc $ab$ của @fig:prp-area.
3. Giờ đây là một tổng của những sai số riêng rẽ. Theo @law:prp-squares, các bình phương cộng lại:
$$ u^2 = \left(c_1 u_1\right)^2 + \left(c_2 u_2\right)^2 + \dots $$ {#eq:prp-general}
4. Ta không cần biết độ dốc. Phần góp $c_1 u_1$ là quãng mà kết quả dịch đi khi $x_1$ dịch đi $u_1$:
$$ c_1 u_1 = f(x_1 + u_1,\ x_2,\ \dots) - f(x_1,\ x_2,\ \dots). $$ {#eq:prp-step}
:::

Đây là **sự lan truyền độ không đảm bảo** ở dạng tổng quát. Bản hướng dẫn in @eq:prp-general bằng kí hiệu của phép tính vi phân [@jcgm2008, 5.1.2]. Rồi trong một ghi chú, nó nói thêm rằng bạn có thể tìm các phần góp bằng những bước, một bước lên và một bước xuống [@jcgm2008, 5.1.3]. Trong phòng thí nghiệm, máy tính làm việc này, và tài liệu hướng dẫn cho các phòng thí nghiệm hoá học lập bảng tính theo đúng cách ấy [@ellison2012, E.2].

Cách này có khớp với các quy tắc cũ không? Hãy thử với một hiệu: dịch $x$ đi $u(x)$, và $x - y$ dịch đi $u(x)$. Với một tích, dịch $x$ đi 1 phần trăm, và $xy$ dịch đi 1 phần trăm. Hai quy tắc ở các mục trước chính là thứ bạn nhận được khi nhẩm các bước trong đầu.

## Một bảng tính không bao giờ đổi {#sec:prp-sheet}

Vậy đây là cái bảng cuối cùng bạn phải học cho việc này, và bạn tự tay lập nó. @fig:prp-sheet cho thấy bảng ấy với cái ca nước.

::: figure fig:prp-sheet {fig=f3-06-sheet width=1}
Cách làm từng bước trong một bảng tính, cho khối lượng riêng của nước trong ca. Cột nào cũng chép lại mọi đại lượng đầu vào, và chỉ một đại lượng, có tô màu, được dịch đi một đoạn bằng độ không đảm bảo của nó. Dòng "kết quả" có cùng một công thức ở mọi cột.
:::

1. Viết các đại lượng đầu vào vào một cột, với giá trị tốt nhất của chúng, và ghi các độ không đảm bảo ở bên cạnh.
2. Dưới cột ấy là công thức. Đó là kết quả.
3. Chép cột ấy ra, mỗi đại lượng đầu vào một bản. Trong mỗi bản, dịch một đại lượng đi một đoạn $u$ của nó.
4. Lấy mỗi bản trừ đi kết quả. Đó là các phần góp.
5. Bình phương các phần góp, cộng lại, rồi lấy căn.

Trong @fig:prp-sheet, phần góp của ca đầy là 0,0006 g/mL, của ca rỗng là $-0{,}0006$ g/mL, và của thể tích là $-0{,}0146$ g/mL. Dấu không quan trọng, vì ta bình phương lên. Tất cả là 0,015 g/mL, như trong @ex:prp-order. Phần góp lớn nhất tự lộ ra, và bạn được bảng thành phần mà chẳng tốn gì thêm.

Bảng tính cũng tránh được cái bẫy ở mục trước. Nếu $x$ đứng cả trên lẫn dưới gạch phân số, bảng tính dịch cả hai cùng lúc, vì $x$ chỉ có một ô.

## Có bao nhiêu argon? {#sec:prp-argon}

Bây giờ ta làm nốt việc đã bắt đầu ở đầu chương. Ở cùng áp suất và nhiệt độ, một quả cầu chứa cùng một số phân tử, dù khí bên trong là khí gì. Nếu một phần $X$ số phân tử là argon chứ không phải nitơ thì khối lượng tăng. Với hai khối lượng $m_1$ (từ không khí) và $m_2$ (từ hợp chất), điều này cho
$$ \frac{m_1}{m_2} = \frac{(1 - X)M_{\ce{N2}} + X M_{\ce{Ar}}}{M_{\ce{N2}}} = 1 + X\,\frac{M_{\ce{Ar}} - M_{\ce{N2}}}{M_{\ce{N2}}}, $$
và do đó
$$ X = \left(\frac{m_1}{m_2} - 1\right)\frac{M_{\ce{N2}}}{M_{\ce{Ar}} - M_{\ce{N2}}}. $$ {#eq:prp-argon}

::: example ex:prp-argon (Phần của argon)
Với $M_{\ce{N2}} = \qty{28.014}{g/mol}$ và $M_{\ce{Ar}} = \qty{39.95}{g/mol}$, thừa số thứ hai là 2,347. Hai khối lượng lấy từ @ex:prp-difference.

*Giá trị.* $X = (2{,}31017/2{,}29947 - 1) \times 2{,}347 = 0{,}0109$, tức 1,09 phần trăm.

*Các bước.*

| Ta dịch | đi | $X$ thành, phần trăm | phần góp, phần trăm |
| -------------------- | -------------- | ------ | ------ |
| không gì cả | | 1,092 | |
| $m_1$, từ không khí | +0,00004 g | 1,096 | +0,004 |
| $m_2$, từ hợp chất | +0,00049 g | 1,042 | −0,050 |

*Tất cả.* $\sqrt{0{,}004^2 + 0{,}050^2} = 0{,}050$. Phần của argon là $1{,}09 \pm 0{,}05$ phần trăm.
:::

Các khối lượng mol được biết rõ hơn thế nhiều, nên bước của chúng chẳng làm dịch gì ở chữ số thứ ba.

Có đúng thế không? Không khí khô có 0,934 phần trăm argon và 78,08 phần trăm nitơ [@noaa1976, Table 3]. Lấy oxygen đi, và argon là $0{,}934/(78{,}08 + 0{,}934) = 1{,}18$ phần trăm của phần còn lại. Chỗ chênh của Rayleigh cho 1,09 ± 0,05. Con số ấy gần đúng, và thấp hơn gần hai độ không đảm bảo đo chuẩn (@fig:prp-argon-result).

::: figure fig:prp-argon-result {fig=f3-06-argon-result width=0.85}
Phần của argon trong "nitơ lấy từ không khí", tính từ hai khối lượng trung bình của một quả cầu, và giá trị ngày nay. Số liệu: [@rayleigh1894], [@noaa1976, Table 3].
:::

Hãy nhìn nó một lúc. Khi Rayleigh cân những chất khí này, chưa ai biết là có argon. Các lần cân của ông, và một phép chia, cho ta biết trong không khí có bao nhiêu argon, sai không quá một phần mười. Cả kết quả treo vào nửa miligam trong khối lượng thứ hai. Vậy nếu muốn có một giá trị tốt hơn, bạn biết phải đi đâu: không phải đến với không khí, mà đến với nitơ lấy từ hợp chất. @exr:prp-argon-four đi theo hướng ấy.

## Một cái đồng hồ chạy theo nhiệt độ {#sec:prp-arrhenius}

Thêm một công thức nữa, vì nó nằm khuất trong rất nhiều chuyện hoá học. Tốc độ của một phản ứng phụ thuộc vào nhiệt độ, và Tập P2 có định luật cho điều đó, @eq:fas-arrhenius:
$$ k = A\, e^{-\frac{E_\mathrm{a}}{RT}}. $$

::: example ex:prp-arrhenius (Một kelvin)
Một phản ứng có $E_\mathrm{a} = \qty{50}{kJ/mol}$. Tốc độ của nó thay đổi bao nhiêu nếu bể nước ấm hơn 25 °C một kelvin?

*Một bước.* Thừa số $A$ triệt tiêu khi ta chia:
$$ \frac{k(\qty{299.15}{K})}{k(\qty{298.15}{K})} = \exp\left[\frac{\qty{50000}{}}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{299.15}{}}\right)\right] = \qty{1.070}{}. $$
Một kelvin làm phản ứng nhanh hơn 7 phần trăm.
:::

Một kelvin chỉ là một phần ba phần trăm của 298 K. Số mũ làm nó lớn lên hai mươi lần (@fig:prp-rate-step). Vì thế một bể nước tốt đến 0,3 K để lại 2 phần trăm không chắc chắn trong mỗi tốc độ, và đồng hồ có tốt hơn cũng chẳng giúp được. Nếu ai đó đưa cho bạn xem những tốc độ tốt đến 0,5 phần trăm, hãy hỏi về cái nhiệt kế.

::: figure fig:prp-rate-step {fig=f3-06-rate-step width=0.85}
Tốc độ của một phản ứng có 50 kJ/mol, tính theo số lần tốc độ ở 25 °C. Một kelvin trên trục nằm ngang là 7 phần trăm ở bên cạnh.
:::

::: check chk:any-formula-by-one-step
1. Hãy dùng một bước để tìm độ không đảm bảo của $x^2$ khi $x = 10{,}0 \pm 0{,}1$. So với quy tắc cho luỹ thừa.
2. Một máy hiện pH 7,00 ± 0,02, và một máy khác hiện pH 2,00 ± 0,02. Nồng độ ion hydrogen nào được biết rõ hơn, tính theo phần trăm?
3. Trong một bảng tính có năm đại lượng đầu vào, công thức được tính bao nhiêu lần?
4. Với một đại lượng đầu vào, cách làm từng bước cho phần góp đúng bằng không. Điều này nói gì về công thức, và không nói gì về đại lượng ấy?
:::
