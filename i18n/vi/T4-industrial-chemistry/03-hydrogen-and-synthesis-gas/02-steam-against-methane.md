---
title: Hơi nước và methane
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/02-steam-against-methane.md
source_hash: a9e4522b
translator: agent:vi-2026-12
reviewed_by: ""
---

Methane là một phân tử trầm lặng. Nó có bốn liên kết bền và không có chỗ nào yếu. Hơi nước cũng trầm lặng. Đặt hai chất cạnh nhau, chất nào vẫn là chất ấy. Thế mà chính phản ứng này làm ra một nửa lượng hydrogen của thế giới.

## Hai cái dấu {#sec:rfm-two-signs}

::: definition def:rfm-steam-reforming (Reforming hơi nước) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Reforming hơi nước** là phản ứng của một hydrocarbon với hơi nước, cho hydrogen và carbon monoxide. Với methane, đó là
$$ \ce{CH4 + H2O <=> CO + 3 H2} , \qquad \Delta H^\circ = \qty{+206.1}{kJ/mol} , \quad \Delta S^\circ = \qty{+214.6}{J/(K.mol)} . $$ {#eq:rfm-reforming}
:::

Hãy nhìn hai cái dấu, vì cả mục này nằm ở đó.

Nhiệt có dấu cộng. Sáu liên kết của methane và nước bị bẻ, và các liên kết mới không trả đủ cho chúng. Vì thế mỗi mol lấy 206 kJ từ bên ngoài.

Entropy cũng có dấu cộng. Hai phân tử đi vào, bốn phân tử đi ra. Càng nhiều phân tử khí thì càng có nhiều cách tản ra.

Hai thứ này kéo về hai phía ngược nhau. Nhiệt bỏ phiếu "ở lại", còn entropy bỏ phiếu "đi". Trong $\Delta G^\circ = \Delta H^\circ - T\,\Delta S^\circ$, lá phiếu của entropy được nhân với nhiệt độ. Khi lạnh, nó hầu như không đáng kể. Khi nóng, nó thắng.

::: figure fig:rfm-two-signs {fig=t4-03-two-signs-two-lines width=1}
Năng lượng Gibbs của hai phản ứng theo nhiệt độ. Trong phần màu xám, các sản phẩm thắng khi mỗi chất khí có 1 bar. Đường của phản ứng chuyển hoá thuộc về Mục 3.3.
:::

Trong @fig:rfm-two-signs, đường của reforming bắt đầu ở $+142$ kJ/mol rồi đi xuống, cứ 100 độ thì giảm 21 kJ. Nó phải cắt số không ở đâu đó. Ở đâu?

::: proposition prop:rfm-turning (Nhiệt độ đổi chiều) {lean="none: một bước đi từ định nghĩa của năng lượng Gibbs; nhiệt và entropy không đổi là một giả thiết"}
Giả sử $\Delta H^\circ$ và $\Delta S^\circ$ của một phản ứng không đổi theo nhiệt độ, và giả sử chúng cùng dấu. Khi ấy $K = 1$ tại
$$ T_1 = \frac{\Delta H^\circ}{\Delta S^\circ} . $$ {#eq:rfm-turning}
Nếu cả hai đều dương, các sản phẩm thắng ở trên $T_1$. Nếu cả hai đều âm, chúng thắng ở dưới nhiệt độ ấy. Nếu hai dấu khác nhau thì không có nhiệt độ nào như thế.
:::

Chứng minh chỉ có một dòng. $K = 1$ nghĩa là $\ln K = 0$, nên $\Delta G^\circ = 0$, và $\Delta H^\circ = T\,\Delta S^\circ$.

::: example ex:rfm-where-it-turns (Nó đổi chiều ở đâu?) {assume="constant-H-S"}
*Câu hỏi.* Phản ứng này đổi chiều ở nhiệt độ nào?
$$ \ce{CH4(g) + H2O(g) <=> CO(g) + 3 H2(g)} $$

*Các con số.* $\Delta H^\circ = 206{,}1$ kJ/mol $= 206{\,}100$ J/mol, và $\Delta S^\circ = 214{,}6$ J/(K mol).

*Phép chia.*
$$ T_1 = \frac{\qty{206100}{}}{\qty{214.6}{}} \ \text{K} = \qty{960}{K} = \qty{687}{\degree C} . $$

*Phản ứng kia.* Phản ứng chuyển hoá ở mục sau có $-41{,}2$ kJ/mol và $-42{,}1$ J/(K mol). Kết quả là 979 K hay 705 °C, và nó thắng ở *dưới* nhiệt độ này.

*Nhìn lại.* Hai con số từ một bảng, một phép chia, và bạn biết nhà máy này cần một ngọn lửa. Chẳng cần thí nghiệm nào. Hãy cẩn thận với đơn vị: nhiệt cho bằng kJ còn entropy cho bằng J, và lỡ quên điều đó thì bạn ra một kelvin.
:::

::: figure fig:rfm-where-it-turns {fig=t4-03-where-it-turns width=1 interactive=rfm-where-it-turns}
Bốn cặp dấu. Hai cặp có nhiệt độ đổi chiều. Trong bản chuyển động, bạn đặt nhiệt và entropy, và đường thẳng quay theo.
:::

Con số này tin được đến đâu? Nó là một chỉ dẫn thô. Nhiệt và entropy thay đổi đôi chút theo nhiệt độ, vì khí nóng lên thì nhận nhiệt, và ba hydrogen cùng một carbon monoxide nhận nhiều hơn methane và hơi nước. Tính cả điều đó thì $K = 1$ đến ở khoảng 619 °C, sớm hơn gần 70 độ. Giờ thực hành với số liệu ở cuối chương sẽ cùng bạn đi một phần con đường này. Chiều thì vẫn thế, và bài học cũng vậy: trong căn phòng ấm thì không có gì, trong cái ống nóng đỏ thì gần như tất cả. Từ đây trở đi, mọi đường cong đều tính đến các nhiệt dung, và cả việc chúng thay đổi theo nhiệt độ [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026].

## Còn lại bao nhiêu? {#sec:rfm-left}

$K = 1$ không có nghĩa là "một nửa". Bao nhiêu methane phản ứng còn tuỳ vào áp suất và lượng hơi nước. Định luật là thế này:
$$ K = \frac{p_{\mathrm{CO}}\; p_{\mathrm{H_2}}^3}{p_{\mathrm{CH_4}}\; p_{\mathrm{H_2O}}} \cdot \frac{1}{(p^\circ)^2} , \qquad p^\circ = \qty{1}{bar} . $$ {#eq:rfm-law}
Bốn áp suất đứng trên vạch và hai áp suất đứng dưới. Nếu bạn nén cả khối khí đến áp suất gấp đôi, phần trên tăng 16 lần và phần dưới tăng 4 lần. Phân số đã lớn gấp bốn lần mức cho phép, và phản ứng phải chạy lùi cho đến khi khớp trở lại. *Áp suất làm hại reforming.*

::: figure fig:rfm-methane-left {fig=t4-03-methane-left width=1}
Phần methane đã phản ứng khi khí đã đạt cân bằng, ở ba áp suất. Ba ô vuông là các con số của ví dụ.
:::

Vậy trong câu hỏi ở đầu chương, chính ống 25 bar còn lại nhiều methane hơn. Ở 1 bar và 850 °C, bạn tìm chỗ methane còn sót cũng uổng công: nó chưa đến một phần nghìn. Ở 25 bar vẫn còn 20 phần trăm (@fig:rfm-methane-left).

Nếu bạn trả lời "bằng nhau, vì $K$ bằng nhau" thì bạn đúng một nửa. $K$ *đúng là* bằng nhau trong cả hai ống. Nó tuỳ vào nhiệt độ và không tuỳ vào gì khác. Nhưng cùng một $K$ cho phép nhiều hỗn hợp khác nhau, và áp suất chọn trong số đó.

::: example ex:rfm-tube-at-25-bar (Một ống ở 25 bar)
*Câu hỏi.* Một mol methane và ba mol hơi nước đạt cân bằng ở 850 °C và 25 bar. Một chương trình đã giải @eq:rfm-law cùng với định luật của phản ứng chuyển hoá: 0,802 mol methane đã phản ứng, và có 0,311 mol carbon dioxide. Trong khí có những gì? Có khớp với $K = 524$ không?

*Số mol.* Methane: $1 - 0{,}802 = 0{,}198$. Số nguyên tử carbon đã phản ứng là 0,802, trong đó 0,311 nằm ở carbon dioxide, vậy carbon monoxide là 0,491. Mỗi methane đã phản ứng cho 3 hydrogen, và mỗi carbon dioxide cho thêm một: $3 \times 0{,}802 + 0{,}311 = 2{,}717$. Hơi nước: $3 - 0{,}802 - 0{,}311 = 1{,}887$. Tổng là 5,604 mol.

*Các áp suất* là tỉ phần nhân với 25 bar: 0,883 bar methane, 8,418 bar hơi nước, 2,190 bar carbon monoxide và 12,12 bar hydrogen.

*Định luật.*
$$ \frac{\qty{2.190}{} \times \qty{12.12}{}^3}{\qty{0.883}{} \times \qty{8.418}{}} = 525 . $$
Khớp.

*Các nhiệt độ khác.* Cũng phép tính ấy cho 56 phần trăm ở 750 °C, 80 phần trăm ở 850 °C và 89 phần trăm ở 900 °C.

*Nhìn lại.* Một hỗn hợp mà bạn không tự tính ra thì bạn vẫn kiểm tra được, với bốn con số và một dòng. Hãy làm thế với mọi chương trình.
:::

Nếu áp suất phải giữ nguyên thì cái gì giúp được? Có hai thứ. Thứ nhất là nhiệt, như các đường cong cho thấy. Thứ hai là hơi nước. Nó đứng dưới vạch trong @eq:rfm-law, nên thêm hơi nước thì thêm methane được đẩy sang bên kia.

::: figure fig:rfm-steam-helps {fig=t4-03-steam-helps width=1 interactive=rfm-steam-helps}
Cũng phần ấy, theo số mol hơi nước cho một mol methane, ở 25 bar. Trong bản chuyển động, bạn đặt lượng hơi nước, nhiệt độ và áp suất.
:::

Con số trên trục dưới gọi là *tỉ lệ hơi nước trên carbon*, S/C. Từ 1 lên 2, nó giành thêm 19 phần trăm methane, từ 4 lên 5 chỉ được 5 (@fig:rfm-steam-helps, đường 850 °C). Mỗi mol hơi nước đều phải đun sôi và làm nóng, nên người ta dừng ở chỗ mol tiếp theo tốn nhiều hơn phần nó mang lại. Các nhà máy lấy từ 2,5 đến 3 [@wikipediasteamreforming2026].

## Những cái ống giữa lửa {#sec:rfm-tubes}

Bây giờ bạn đoán được cỗ máy. Nó phải đưa 206 kJ đến từng mol methane, ở 850 °C, mà không để ngọn lửa chạm vào khí. Một bách khoa toàn thư cho 800 đến 900 °C và 20 đến 30 bar là khoảng thường gặp [@wikipediasteamreforming2026].

::: figure fig:rfm-tubes {fig=t4-03-tubes-in-a-furnace width=1}
Một cái lò cắt đôi, và một cái ống vẽ to hơn. Khí bên trong không bao giờ gặp ngọn lửa bên ngoài. Hình chỉ cho thấy ý tưởng và không theo tỉ lệ.
:::

Khí đi qua nhiều ống hẹp, và giữa các ống là những ngọn lửa (@fig:rfm-tubes). Vì sao phải hẹp? Nhiệt phải vào qua thành ống. Ống mảnh có nhiều thành cho ít khí. Thành ống là chỗ khó: nó nóng hơn khí, mặt trong của nó chịu 25 bar, và ngay cả thép tốt ở đó cũng từ từ giãn ra theo năm tháng. *Chính kim loại của ống, chứ không phải cân bằng, định ra lò reforming được phép nóng đến đâu.*

Trong ống có những vòng gốm nhỏ mang nickel (niken). Các vòng có lỗ để khí đi qua được và gặp nhiều bề mặt.

::: figure fig:rfm-ring-of-nickel {fig=t4-03-ring-of-nickel width=1}
Việc nickel làm, chỉ vẽ phỏng. Từng nguyên tử hydrogen rời khỏi carbon, rồi một nguyên tử oxygen từ nước đến mang carbon đi.
:::

Methane không thể vỡ thành từng phần trong một bước nhảy, ngay cả ở 850 °C. Trên nickel, nó rời ra từng bước nhỏ (@fig:rfm-ring-of-nickel). Một nguyên tử hydrogen chuyển sang kim loại, rồi nguyên tử tiếp theo, cho đến khi nguyên tử carbon ngồi trơ trọi ở đó. Rồi một nguyên tử oxygen từ nước đón lấy nó, và carbon monoxide bay đi. Nickel lại trống. Một bề mặt như thế làm việc ra sao trong từng chi tiết là chuyện của tập T5.

Nhưng nếu không có nguyên tử oxygen nào đến thì sao? Khi ấy carbon trơ trọi ở lại. Một nguyên tử thứ hai ngồi xuống cạnh nó, rồi thứ ba.

::: figure fig:rfm-carbon-on-ring {fig=t4-03-carbon-on-the-ring width=1}
Một vòng có đủ hơi nước và một vòng có quá ít. Lớp áo đen phủ lên nickel, và khí không tìm được đường qua.
:::

Đây là lí do thứ hai để có hơi nước. Nó giữ cho nickel sạch (@fig:rfm-carbon-on-ring). Khi hơi nước quá ít, một lớp carbon mọc lên và ống bị tắc [@wikipediasteamreforming2026]. Ống tắc thì không có khí mới vào làm mát, và thành ống nóng quá mức. Vậy đồ thị của @fig:rfm-steam-helps chưa kể hết câu chuyện. Tỉ lệ 1,5 trông có vẻ rẻ ở đó, nhưng có thể phải trả giá bằng một cái ống.

## Sao lại phải nén? {#sec:rfm-press}

Đây là điều lạ. Áp suất làm hại phản ứng, thế mà nhà máy nào cũng nén. Các kĩ sư sai chăng?

::: figure fig:rfm-why-pressure {fig=t4-03-why-high-pressure width=1}
Hai con đường đến một thứ khí ở 25 bar. Các thanh trên là công ít nhất cho một mol methane, các thanh dưới là phần phản ứng ở 850 °C.
:::

Hãy hỏi xem ai đến sau. Ammonia, methanol và nhà máy lọc dầu đều muốn hydrogen có áp suất. Phải có người nén, nên câu hỏi chỉ là nén *lúc nào*. Trước phản ứng có 1 mol methane, và đường ống thường đã đưa nó đến với áp suất sẵn. Nước thì được nén khi còn lỏng, và việc này gần như không tốn gì. Sau phản ứng có 4 mol hydrogen. Nén một mol khí từ 1 lên 25 bar cần ít nhất $RT \ln 25 = 8{,}0$ kJ ở 25 °C, dù là khí nào. Vậy nén trước phản ứng tốn 8 kJ, còn nén sau thì 32 (@fig:rfm-why-pressure).

Còn một lí do thứ hai: khí ở 25 bar chỉ cần một phần hai mươi lăm chỗ chứa. Các ống, các bình và các đường dẫn đều nhỏ đi.

Phần bị mất được bù lại bằng nhiệt và hơi nước. *Nhà máy không tìm cân bằng tốt nhất. Nó tìm tổng tốt nhất.* Bạn sẽ gặp lại ý này ở Chương 4, với dấu ngược lại.

::: check chk:rfm-reforming
1. Một phản ứng có $\Delta H^\circ = +120$ kJ/mol và $\Delta S^\circ = +150$ J/(K mol). Nó đổi chiều ở nhiệt độ nào, và các sản phẩm thắng ở phía nào?
2. Đọc từ @fig:rfm-methane-left: bao nhiêu methane phản ứng ở 700 °C và 25 bar? Ở 1 bar, nhiệt độ nào cho cùng phần ấy?
3. Một người bạn nói: "Chất xúc tác tốt hơn sẽ làm cho nhiều methane phản ứng hơn ở 850 °C." Bạn trả lời thế nào?
4. Kể tên hai việc mà hơi nước làm trong ống.
:::
