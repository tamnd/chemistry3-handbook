---
title: Nơi cái thang chấm dứt
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/04-where-the-ladder-ends.md
source_hash: c7ef6dc3
translator: agent:vi-2026-12
reviewed_by: ""
---

Các dải của iodine lại gần nhau, mỗi lúc một gần, rồi chúng biến mất. Một dãy có chỗ chấm dứt là một món quà. Nó nói cần bao nhiêu năng lượng để cắt đứt một liên kết, mà không ai phải cắt nó.

## Các bậc ngắn dần đến hết {#sec:fcp-shrinking-steps}

Khoảng cách giữa hai dải láng giềng trong dãy là một bậc của thung lũng trên. Từ $v' = 18$ đến 19, bậc là 94,5 cm⁻¹. Từ 49 đến 50, bậc là 31 cm⁻¹. Mỗi bậc nhỏ hơn bậc trước khoảng 2 cm⁻¹ (@fig:fcp-steps).

::: figure fig:fcp-steps {fig=p5-08-steps-that-shrink-to-nothing width=1}
Cái thang của thung lũng trên của iodine, từ $v' = 0$ đến chỗ chấm dứt. Tính từ các hằng số trong bảng. Các mức từ 18 đến 50 là những mức mà chúng ta thấy thành dải. Phía trên chỗ chấm dứt, hai nguyên tử tự do.
:::

Bạn đã biết lí do (@law:vib-anharmonic). Một thung lũng thật mở ra phía ngoài. Ở trên cao, liên kết đung đưa ra rất xa, nơi lực kéo yếu, và một lượt đung đưa cần nhiều thời gian hơn. Nhiều thời gian hơn nghĩa là bậc nhỏ hơn. Ở chỗ chấm dứt, lực kéo không còn. Lượt đung đưa ra ngoài không có đường về, và bậc bằng 0.

Quyển Q1 đã một lần đi đến chỗ chấm dứt của một cái thang, cho $\ce{H2}$, từ hai con số ở gần đáy (@sec:vib-last-rung). Kết quả cao hơn 4 phần trăm. Với iodine, chúng ta có ba mươi con số, và chúng ở gần *đỉnh*. Xuất phát từ đây tốt hơn nhiều. Cách làm này cũng lâu đời như mũi tên: Raymond Birge và Hertha Sponer viết về nó năm 1926, cho những phân tử như phân tử của chúng ta [@birge1926].

## Một đường thẳng và diện tích của nó {#sec:fcp-line-and-area}

Hãy vẽ mỗi bậc theo số của mức trên của nó. Trong chừng mực mắt đọc được, các điểm trong @fig:fcp-step-line nằm trên một đường thẳng. Hãy kéo đường ấy tiếp về bên phải cho đến khi nó gặp trục.

::: figure fig:fcp-step-line {fig=p5-08-step-against-number width=1 interactive=step-against-number}
32 bậc của dãy đã đo, và đường thẳng đi qua chúng. Diện tích tô bóng ở bên phải là năng lượng giữa dải cuối cùng và chỗ chấm dứt của cái thang. Trong hình chuyển động, chính bạn xoay đường thẳng.
:::

::: law law:fcp-end-of-the-ladder (Chỗ chấm dứt của một cái thang) {evidence=lab:fcp-last-step-of-iodine lean="none: một tổng các bậc, đọc như một diện tích; đường thẳng là điều tìm thấy, không phải một chứng minh"}
Nếu các bậc của một cái thang, vẽ theo số của chúng, nằm trên một đường thẳng, thì cái thang chấm dứt ở chỗ đường thẳng ấy gặp số 0. Diện tích dưới đường thẳng, từ một mức đến điểm này, là năng lượng từ mức ấy đến chỗ chấm dứt.
:::

Vì sao lại là một diện tích? Năng lượng từ một mức đến một mức cao hơn nhiều là tổng của mọi bậc ở giữa. Hãy vẽ mỗi bậc thành một cột rộng 1. Tổng các cột là diện tích của chúng (@def:are-integral).

::: example ex:fcp-end-of-iodine (Dãy của iodine chấm dứt ở đâu?)
*Đường thẳng.* Đường thẳng tốt nhất qua 32 bậc là
$$ \text{bậc} = \qty{132.5}{cm^{-1}} - \qty{2.041}{cm^{-1}} \times v', $$
trong đó $v'$ là số của mức cao hơn trong hai mức. Nó gặp số 0 ở $v' = 132{,}5/2{,}041 = 64{,}9$.

*Phần còn lại.* Dải cuối cùng đo được là $v' = 50$, ở 19 689 cm⁻¹. Bậc kế tiếp thuộc về $v' = 51$, và cột của nó bắt đầu ở 50,5. Ở đó đường thẳng có độ cao 29,4 cm⁻¹. Phần còn lại là một tam giác:
$$ \tfrac12 \times (\qty{64.9}{} - \qty{50.5}{}) \times \qty{29.4}{cm^{-1}} = \qty{212}{cm^{-1}}. $$

*Chỗ chấm dứt.* $19\,689 + 212 = 19\,901$ cm⁻¹, tức là ánh sáng 502,5 nm.

*Nhìn lại.* Tam giác chỉ là 1 phần trăm của toàn bộ. Dù ở phần cuối này đường thẳng có sai đến một phần ba, chỗ chấm dứt cũng chỉ dời đi 70 cm⁻¹. Sức mạnh của phương pháp nằm ở đó: gần như mọi thứ đều đo được, và chỉ phần còn lại nhỏ bé là ước đoán.
:::

## Hai nguyên tử, và một trong hai bị kích thích {#sec:fcp-two-atoms}

Vậy 19 901 cm⁻¹ tách rời một phân tử iodine. Đó là 238 kJ/mol. Nhưng các bảng về nhiệt nói rằng liên kết của $\ce{I2}$ cần 149 kJ/mol. Ai sai?

Không ai cả. Hai con số thuộc về hai chỗ chấm dứt khác nhau. Thung lũng *trên* không chấm dứt ở hai nguyên tử trong trạng thái thấp nhất của chúng. Nó chấm dứt ở một nguyên tử trong trạng thái thấp nhất và một nguyên tử bị kích thích (@fig:fcp-two-floors). Nguyên tử iodine có một mức thứ hai, cao hơn mức thấp nhất 7603 cm⁻¹ [@sansonetti2005]. Ở cả hai mức, nguyên tử có cùng những orbital đã đầy. Spin và quỹ đạo của lỗ trống duy nhất trong nó đứng với nhau theo cách khác.

::: figure fig:fcp-two-floors {fig=p5-08-two-atoms-one-excited width=1}
Hai thung lũng của iodine ở tít ngoài xa. Thung lũng dưới chấm dứt ở hai nguyên tử trong trạng thái thấp nhất, thung lũng trên chấm dứt ở một nguyên tử trong trạng thái thấp nhất và một nguyên tử có thêm 7603 cm⁻¹. Các độ cao vẽ đúng tỉ lệ.
:::

::: example ex:fcp-bond-of-iodine (Liên kết của iodine)
*Hãy trừ đi phần mà nguyên tử bị kích thích giữ lại:*
$$ D_0 = \qty{19901}{} - \qty{7603}{} = \qty{12298}{cm^{-1}}. $$
*Theo đơn vị của nhà hoá học:* 1 cm⁻¹ là 0,0119627 kJ/mol, nên $D_0 = \qty{147.1}{kJ.mol^{-1}}$.

*Nhìn lại.* Các bảng về nhiệt cho 148,8 kJ/mol ở 0 K [@janaf2026]. Chúng ta thấp hơn 1 phần trăm. Chỗ chấm dứt thật của dãy ở 20 044 cm⁻¹, và đường thẳng của chúng ta dừng trước nó 143 cm⁻¹. Gần chỗ chấm dứt, các bậc không theo đường thẳng nữa. Chúng nhỏ đi chậm hơn, và cái thang có nhiều mức hơn con số 64 của chúng ta. Người ta đã đo được các mức đến tận $v' = 77$ [@huberherzberg2026].
:::

$D_0$ tính từ *mức* thấp nhất, không phải từ điểm thấp nhất của đường cong. Ở đây như thế là đúng, vì các phân tử bắt đầu ở mức ấy.

Chính dãy này còn cho độ sâu của thung lũng trên. Đáy của nó nằm cao hơn đáy của thung lũng dưới 15 769 cm⁻¹ [@huberherzberg2026], và mức thấp nhất của thung lũng dưới nằm cao hơn đáy của mình 107 cm⁻¹. Vậy với chỗ chấm dứt của chúng ta, độ sâu là $19\,901 + 107 - 15\,769 = 4239$ cm⁻¹, tức là 51 kJ/mol. Với chỗ chấm dứt thật, nó là 4382 cm⁻¹. Electron đã nhảy mang theo mình hai phần ba của liên kết.

## Sau chỗ chấm dứt là một ngọn đồi {#sec:fcp-after-the-end}

Điều gì xảy ra với ánh sáng có *nhiều* năng lượng hơn chỗ chấm dứt? Mũi tên đi lên như trước, và electron nhảy như trước. Nhưng không còn mức nào nữa. Hai hạt nhân bay ra xa nhau và không trở về. Phần mà ánh sáng cho thừa trở thành tốc độ, và tốc độ có thể mang giá trị bất kì. Vì vậy năng lượng nào cũng được, và phổ trơn nhẵn (@fig:fcp-after-the-end).

::: figure fig:fcp-after-the-end {fig=p5-08-after-the-end-a-hill width=1}
Hơi iodine từ 520 đến 480 nm. Đo được [@saizlopez2004]. Các dải chấm dứt gần 500 nm, và phổ đi tiếp không còn bậc nào. Vạch bằng nét đứt là chỗ chấm dứt của cái thang.
:::

Đường cong không nhảy ở chỗ chấm dứt. Các trọng số đi tiếp êm ả từ những dải cuối cùng sang ngọn đồi, vì bức tường của thung lũng trên cũng đi tiếp. Với một phân tử iodine lạnh, phép tính của chúng tôi cho tất cả các mức gộp lại 87 phần trăm trọng số, và cho ngọn đồi 13 phần trăm. Vậy cứ khoảng tám bước nhảy thì có một bước làm phân tử vỡ ngay.

Đây là một phản ứng quang hoá, phản ứng ngắn nhất có thể có: một photon đi vào, và hai nguyên tử đi ra. Liên kết đã mất trước khi nó kịp đung đưa một lượt. Quyển P9 đi theo những phân tử như thế trên đường của chúng.

::: check chk:fcp-bond-from-end
@fig:fcp-check-end có sáu con số thuộc về một phân tử $\ce{X2}$ do chúng tôi tự nghĩ ra.

1. Bạn cần hai số nào trong sáu số để có năng lượng liên kết tính bằng cm⁻¹? Hãy tính nó.
2. Năng lượng ấy là bao nhiêu kJ/mol?
3. Có người dùng dải mạnh nhất thay cho chỗ chấm dứt. Kết quả quá cao hay quá thấp?
:::

::: figure fig:fcp-check-end {fig=p5-08-check-bond-from-end width=0.9}
Dành cho câu hỏi. Các con số là do chúng tôi tự nghĩ ra.
:::
