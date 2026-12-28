---
title: Nhỏ thì mất, lớn thì lớn thêm
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/04-small-die-big-grow.md
source_hash: 458260e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong cái hộp có ao, giọt nước không có cơ hội nào. Bây giờ hãy bỏ cái ao đi. Trong hộp chỉ còn các giọt, có giọt nhỏ hơn và có giọt lớn hơn. Không khí đầy hơi từ tất cả các giọt ấy. Ai cho, và ai nhận?

## Một cái chợ không có ao {#sec:crv-without-a-pond}

Mỗi giọt đòi một áp suất tương đối của riêng nó, $e^{l_\mathrm{K}/r}$. Không khí chỉ có một áp suất, và nó nằm đâu đó giữa mức mà giọt nhỏ nhất cần và mức mà giọt lớn nhất cần. Vậy có một bán kính vừa khớp với không khí này. Những giọt nhỏ hơn bán kính ấy thấy không khí quá khô, và chúng mất nước. Những giọt lớn hơn thấy không khí quá ẩm, và chúng nhận nước. Nước đi qua không khí từ giọt nhỏ sang giọt lớn.

::: figure fig:crv-ripening-in-steps {fig=p8-02-ripening-in-steps width=1}
Bốn mươi giọt lúc đầu và ở ba thời điểm về sau. Tổng lượng nước như nhau trong cả bốn hình. Mô phỏng theo định luật của mục này, với các giọt ở xa nhau và ở những chỗ ngẫu nhiên. Thời gian ở đây không có đơn vị.
:::

Khi một giọt nhỏ đã mất, không khí khô đi một chút, vì bớt đi một giọt đẩy nước vào nó. Bán kính vừa khớp dịch lên. Một giọt hôm qua còn thắng thì hôm nay có thể ở bên thua. Ở @fig:crv-ripening-in-steps, bốn mươi giọt còn hai mươi, rồi mười một, rồi năm. Bán kính trung bình tăng, dù không có nước nào đi vào.

::: definition def:crv-ripening (Sự chín Ostwald) {lean="none: tên của một quá trình"}
**Sự chín Ostwald** là việc những giọt, bọt hay hạt to lớn thêm nhờ những cái nhỏ. Chất đi qua khoảng không gian ở giữa, từng phân tử một. Không giọt nào phải chạm vào giọt nào.
:::

Wilhelm Ostwald mô tả nó năm 1896 [@wikipediaostwaldripening2026]. Câu "không giọt nào phải chạm vào giọt nào" rất quan trọng. Hai giọt gặp nhau và nhập vào nhau thì cũng thành một giọt lớn hơn. Đó là một quá trình khác, và Chương 11 cùng Chương 12 giữ hai quá trình này tách nhau.

Vì sao thiên nhiên thích ít giọt lớn? Hãy lấy @eq:crv-extra-g, hoặc đơn giản là đếm bề mặt. Cùng một lượng nước có ít bề mặt hơn khi nó nằm trong ít giọt hơn. Sự chín là một con đường xuống dốc không cần ai đẩy từ bên ngoài.

## Nhanh bao nhiêu? {#sec:crv-how-fast}

::: derivation
Chúng ta muốn biết bán kính trung bình $r$ lớn lên thế nào, và chỉ hỏi nó phụ thuộc vào $r$ ra sao, không hỏi thừa số chính xác.

*Điều gì thúc nó.* Hơi ở gần một giọt nhiều hơn mức trung bình khoảng $l_\mathrm{K}/r$, vì $e^{l_\mathrm{K}/r}-1\approx l_\mathrm{K}/r$ với những giọt không quá nhỏ. Vậy độ chênh lệch tỉ lệ với $1/r$.

*Điều gì làm nó chậm.* Các phân tử phải lang thang qua khoảng không gian giữa các giọt. Đoạn đường có tác dụng dài gần bằng bề rộng của giọt, nên độ dốc của nồng độ lại có thêm một thừa số $1/r$.

*Gộp lại.* Dòng phân tử đến mỗi mét vuông tỉ lệ với $1/r^2$, và đó là tốc độ mà bán kính tăng:
$$ \frac{\mathrm{d}r}{\mathrm{d}t} = \frac{\text{hằng số}}{r^2} \qquad\text{nên}\qquad r^3 = r_0^3 + k_3 t. $$ {#eq:crv-third-root}

*Con đường khác.* Trong một đám bọt khô, các bong bóng chạm nhau, và giữa chúng chỉ có một vách chất lỏng mỏng. Khí đi thẳng qua vách, và vách không dày lên khi bong bóng lớn lên. Vậy thừa số $1/r$ thứ hai không có:
$$ \frac{\mathrm{d}r}{\mathrm{d}t} = \frac{\text{hằng số}}{r} \qquad\text{nên}\qquad r^2 = r_0^2 + k_2 t. $$ {#eq:crv-square-root}
:::

Trên Trái Đất khó thử điều này với bọt, vì chất lỏng chảy hết xuống đáy trong vài phút. Vì thế một nhóm đã gửi bọt lên Trạm Vũ trụ Quốc tế, nơi không có gì chảy xuống. Họ quan sát những đám bọt có từ 15 đến 50 phần trăm chất lỏng. Bọt khô đi theo căn bậc hai, bọt ướt đi theo căn bậc ba. Chỗ chuyển nằm gần 38 phần trăm, nơi các bong bóng không còn ép vào nhau nữa [@pasquet2023].

::: figure fig:crv-mean-size-with-time {fig=p8-02-mean-size-with-time width=1}
Bán kính trung bình của các bong bóng lớn lên trong hai đám bọt không trọng lượng, tính từ lúc nó là 60 µm. Các đường được tính với các tốc độ đo trong vũ trụ: 55 µm²/s cho 15 phần trăm chất lỏng và 219 µm³/s cho 50 phần trăm. Các đường đi xa hơn những bức ảnh từ vũ trụ, nên phần cuối của chúng là lời đoán.
:::

::: example ex:crv-foam-in-space (Bọt khô và bọt ướt)
Cả hai đám bọt ở @fig:crv-mean-size-with-time bắt đầu với bán kính trung bình 60 µm. Sau một giờ các bong bóng lớn bao nhiêu? Bao lâu thì trung bình đạt 1,0 mm?

*Khô, một giờ.* $r^2 = 60^2 + 55\times3600 = \qty{2.02e5}{µm^2}$, nên $r = \qty{450}{µm}$.

*Ướt, một giờ.* $r^3 = 60^3 + 219\times3600 = \qty{1.00e6}{µm^3}$, nên $r = \qty{100}{µm}$.

*Đến 1,0 mm.* Khô: $t = (1000^2 - 60^2)/55 = \qty{1.8e4}{s}$, năm giờ. Ướt: $t = (1000^3-60^3)/219 = \qty{4.6e6}{s}$, khoảng 53 ngày, nếu định luật đúng được lâu đến thế.

*Thử lại bằng tốc độ ban đầu.* Độ dốc của $r^2 = r_0^2+k_2t$ là $\mathrm{d}r/\mathrm{d}t = k_2/(2r)$. Với bọt khô ở 60 µm, nó là $55/120 = \qty{0.46}{µm/s}$. Với bọt ướt, nó là $k_3/(3r^2) = 219/10\,800 = \qty{0.020}{µm/s}$. Lúc đầu bọt khô nhanh gấp 23 lần. Nhiều chất lỏng hơn giữa các bong bóng nghĩa là đường đi dài hơn cho khí.
:::

Hãy nhìn dáng của các đường. Sự chín lúc đầu nhanh, rồi chậm dần, chậm dần. Bong bóng càng lớn thì độ chênh lệch thúc chúng càng nhỏ. Một đám bọt không đi đến điểm cuối như nước đã chảy hết xuống dốc. Nó lười dần.

## Làm nó chậm lại {#sec:crv-slow-it-down}

::: figure fig:crv-slow-it-down {fig=p8-02-slow-it-down width=1}
Ba cách làm sự chín chậm lại. Một lớp áo cho rất ít thứ đi qua. Một thứ ở bên trong không ra được. Và những giọt lúc đầu đều cùng một cỡ.
:::

Ai làm kem bôi, kem lạnh hay sơn cũng phải chống lại việc này. @fig:crv-slow-it-down có ba cách.

*Một lớp áo.* Các phân tử ở bề mặt có thể tạo thành một lớp khó đi qua. Chúng còn hạ $\gamma$, và cùng với nó là độ chênh lệch thúc mọi việc.

*Một tù nhân bên trong.* Hãy để mỗi giọt giữ một ít chất không đi qua được khoảng không gian ở giữa. Khi giọt co lại, tù nhân đậm đặc hơn. Nó giữ phần chất lỏng còn lại, và ở một kích thước nào đó sự co dừng lại. Trong bọt, một chất khí tan kém có thể làm việc này. Trong một giọt ở không khí, đó là muối.

*Một cỡ.* Nếu mọi giọt có cùng bán kính, mọi giọt cần cùng một lượng hơi, và không có chênh lệch. Nhưng cân bằng này đứng trên đầu một cây kim. Giọt đầu tiên nhỏ hơn một chút sẽ tụt lại và không bao giờ đuổi kịp. Vậy cùng một cỡ thì được thêm thời gian, và không hơn.

Cách thứ tư là cái lạnh. Trong kem lạnh, các hạt là tinh thể nước đá có trung bình từ 35 đến 67 µm [@wu2025icecream], và giữa chúng là một chất lỏng nhiều đường. Ở kích thước này độ cong có rất ít tác dụng: $l_\mathrm{K}/r$ chỉ là vài phần trăm nghìn. Thứ làm kem lạo xạo phần lớn là một chuyện khác. Mỗi lần ngăn đá ấm lên trong một giờ, một ít nước đá tan chảy, và những tinh thể nhỏ nhất mất đi. Khi lạnh trở lại, nước không tạo tinh thể mới. Nó đông vào những tinh thể còn lại. Vậy mọi việc đi cùng chiều với sự chín, và mỗi giờ ấm đẩy nó đi thêm. Hãy để kem ở phía trong cùng của ngăn đá, nơi nhiệt độ thay đổi ít nhất.

::: check chk:crv-ripening
1. Hai giọt cùng kích thước ở trong một cái hộp. Đây có phải là cân bằng không? Nó có bền lâu không?
2. Bán kính trung bình của các giọt trong một nhũ tương tăng từ 1 lên 2 µm trong một ngày, và định luật căn bậc ba đúng. Từ 2 đến 4 µm mất bao lâu?
3. Một đám bọt được làm bằng chất khí tan tốt trong nước, đám thứ hai bằng chất khí tan kém. Đám nào thô trước?
4. Sự chín khác với việc hai giọt gặp nhau và nhập làm một ở chỗ nào?
:::
