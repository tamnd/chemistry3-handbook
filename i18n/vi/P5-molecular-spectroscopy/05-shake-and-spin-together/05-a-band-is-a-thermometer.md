---
title: Một dải là một nhiệt kế
source: content/P5-molecular-spectroscopy/05-shake-and-spin-together/05-a-band-is-a-thermometer.md
source_hash: f681f72b
translator: agent:vi-2026-12
reviewed_by: ""
---

Vị trí của các răng thuộc về phân tử. Độ cao của chúng thuộc về đám đông, và đám đông biết trong khí ấm đến đâu. Vậy chính bức hình đã cho bạn độ dài của một liên kết cũng cho bạn nhiệt độ của một chất khí, từ xa và không cần chạm vào nó.

## Những ngọn đồi ấm {#sec:hcl-warm-hills}

Hãy nghĩ đến một chất khí trong một không gian kín, để số phân tử giữ nguyên. Giờ nó không ở 298 K mà ở 1000 K. Bạn đã dự đoán gì?

Hai ngọn đồi *thấp xuống*, và chúng *đi ra xa nhau*. Trong ống nguội, vạch mạnh nhất của nhánh R là R(2), và của nhánh P là P(3). Trong ống nóng, đó là R(5) và P(5). Hai đỉnh trước kia cách nhau 123 cm⁻¹, bây giờ là 222. Cũng chừng ấy phân tử trải ra trên nhiều thanh ngang hơn, nên mỗi thanh ngang giữ ít phân tử hơn. Chiếc răng cao nhất chỉ còn cao bằng một nửa lúc trước. Không chiếc răng nào rời khỏi chỗ của nó.

::: figure fig:hcl-warm {fig=p5-05-warm-the-band width=1 interactive=warm-the-band}
Dải của hydrogen chloride ở hai nhiệt độ, với cùng số phân tử. Tính ra từ các hằng số của @sec:hcl-all-pairs. Những dải mờ của các phân tử đã dao động sẵn trước khi photon đến thì được bỏ qua.
:::

Còn các răng ở xa, vốn gần như không có gì ở 298 K, thì đã lớn lên. R(8) trước kia cao bằng một phần mười vạch mạnh nhất, bây giờ là bốn phần năm. Chúng là nhiệt kế tốt nhất. Một chiếc răng gần điểm giữa thay đổi ít, còn một chiếc răng ở tít ngoài thay đổi cả mười lần, trăm lần.

Có một cách nhanh cho dải mà bạn không nhìn thấy riêng từng chiếc răng. Đám đông lớn nhất ở gần $J + \tfrac12 = \sqrt{kT/2hc\tilde B}$, và một vạch xuất phát từ đó đứng cách điểm giữa khoảng $2\tilde B(J+\tfrac12)$. Vậy khoảng cách của hai đỉnh vào khoảng
$$ \Delta\tilde\nu_\text{đỉnh} = \sqrt{8\tilde B\,\frac{kT}{hc}}. $$ {#eq:hcl-tops}
Ở đây $kT/hc$ là nhiệt viết thành số sóng, 207 cm⁻¹ ở 298 K và 695 ở 1000 K. Với $\tilde B$ = 10,44, công thức cho 132 và 241 cm⁻¹. Kết quả lớn hơn thật vài phần trăm, nhưng không cần thấy riêng chiếc răng nào. Nhiệt độ gấp bốn thì khoảng cách gấp đôi.

## Từ diện tích đến nhiệt độ {#sec:hcl-area}

Một cách tốt hơn thì dùng từng chiếc răng. Độ mạnh của một vạch thuộc nhánh R là tích của ba thứ: có bao nhiêu phân tử ở $J$, bao nhiêu phần trong số đó đi vào R, và một photon của màu này đáng giá bao nhiêu.
$$ A_\mathrm{R}(J) \propto \underbrace{(2J+1)\,\mathrm{e}^{-hc\tilde F(J)/kT}}_\text{đám đông} \times \underbrace{\frac{J+1}{2J+1}}_\text{phần} \times\ \tilde\nu . $$
Thừa số $2J + 1$ triệt tiêu. Hãy đưa $J+1$ và $\tilde\nu$ sang vế kia rồi lấy logarit:
$$ \ln\frac{A_\mathrm{R}(J)}{(J+1)\,\tilde\nu} = \text{hằng số} - \frac{hc}{kT}\,\tilde F(J). $$ {#eq:hcl-boltzmann-plot}
Hãy vẽ vế trái theo độ cao của thanh ngang dưới. Nếu chất khí có một nhiệt độ duy nhất, các điểm nằm trên một đường thẳng đi xuống, và độ dốc của nó là $-hc/kT$. Hằng số $hc/k$ bằng 1,4388 K cm. Với nhánh P, hãy đặt $J$ vào chỗ của $J+1$.

::: figure fig:hcl-line-temperature {fig=p5-05-line-gives-the-temperature width=1}
Năm diện tích của nhánh R, mỗi diện tích chia cho $J+1$ và cho vị trí của nó, vẽ thành logarit theo độ cao của thanh ngang dưới. Đường càng dốc thì chất khí càng lạnh. Các điểm ứng với một ống ở 373 K, tính ra; nét đứt cho thấy chúng sẽ nằm ở đâu tại 298 K.
:::

::: example ex:hcl-warm-tube (Cái ống ấm đến đâu?)
Ai đó đưa cho bạn bốn diện tích của một dải hydrogen chloride mà không nói nhiệt độ: R(0) 39,7; R(2) 94,9; R(4) 91,2 và R(6) 53,4, cùng một đơn vị. (Chúng tôi đã tính ra chúng, nên có một câu trả lời đúng.) Các thanh ngang dưới có độ cao 0; 62,6; 208,6 và 437,6 cm⁻¹. Chất khí ấm đến đâu?

Trước hết là ước đoán. Trong một căn phòng, vạch mạnh nhất là R(2), còn R(4) cao bằng 0,83 vạch ấy. Ở đây R(4) gần mạnh bằng R(2). Vậy cái ống ấm hơn một căn phòng.

Phép tính, với diện tích đầu và diện tích cuối. Chia cho $J+1$: 39,7 và 7,63. Chia cho vị trí 2906 và 3014, và chỉ tỉ số của chúng là đáng kể: con số cuối trở thành $7{,}63 \times 2906/3014 = 7{,}36$. Khi ấy
$$ \ln\frac{\qty{39.7}{}}{\qty{7.36}{}} = \qty{1.685}{} = \frac{\qty{1.4388}{} \times \qty{437.6}{}}{T}, \qquad T = 374\ \mathrm{K}. $$

*Điều này nghĩa là:* khoảng 100 °C. Câu trả lời đúng là 373 K. Nếu quên các vị trí, bạn đã tìm ra 382 K. Nếu lấy diện tích trần, không có $J+1$, thì logarit thậm chí mang dấu sai, và nhiệt độ sẽ là số âm. Số hướng không phải là một phần hiệu chỉnh nhỏ.
:::

Một nhiệt độ như thế chắc chắn đến đâu? Giả sử mỗi diện tích sai 3 phần trăm. Khi ấy logarit của tỉ số sai khoảng 0,04, mà 0,04 trên 1,685 là 2,5 phần trăm của $T$, tức là 9 K. Với một vạch xa hơn, đòn bẩy dài hơn và sai số nhỏ hơn, miễn là vạch ấy còn đủ mạnh để đo. Đó cũng là bài học của độ dài: *hãy đi ra xa*.

## Độ cao nói dối {#sec:hcl-height-lies}

Vì sao lại dùng diện tích mà không dùng độ cao? Độ cao dễ đọc hơn mà.

Vạch của một chất khí loãng rất hẹp, thường chỉ rộng một phần trăm xentimét trừ một hoặc hẹp hơn nữa. Nhiều máy không nhìn được mảnh đến thế. Một máy như vậy lấy trung bình trên một khung cửa sổ, chẳng hạn 0,5 hay 1 cm⁻¹. Một chỗ khuyết sâu và hẹp trở thành một chỗ khuyết nông và rộng (@fig:hcl-height-lies). Độ cao của nó nhỏ đi, mười lần hay một trăm lần. Nhưng mất bao nhiêu ở độ cao thì được bấy nhiêu ở bề rộng, và *diện tích* giữ nguyên.

::: figure fig:hcl-height-lies {fig=p5-05-height-lies-area-does-not width=1}
Một vạch, do hai máy nhìn thấy. Bề rộng của chính vạch là 0,1 cm⁻¹. Máy thô có cửa sổ 1 cm⁻¹ và chỉ cho thấy một phần mười độ cao. Hai diện tích bằng nhau. Tính ra.
:::

Nếu mọi vạch rộng bằng nhau, mọi độ cao nhỏ đi theo cùng một thừa số, và tỉ số các độ cao vẫn đúng. Nhưng các bề rộng không phải lúc nào cũng bằng nhau, và Chương 10 cho biết vì sao.

Còn một cái bẫy thứ hai, và với nó thì diện tích cũng không giúp được. Một vạch đã nuốt gần hết ánh sáng của màu mình thì không thể lớn thêm. Tăng gấp đôi lượng khí, chiếc răng mạnh vẫn như cũ trong khi các răng yếu tăng gấp đôi. Nhiệt độ tính từ những chiếc răng như thế thì quá cao, vì các vạch mạnh ở gần đỉnh trông yếu hơn thật. Vì vậy chúng tôi không đọc nhiệt độ từ bản ghi năm 1960: các vạch mạnh nhất của nó gần như đã đầy. Nhà hoá học muốn biết nhiệt độ thì lấy *ít* khí hơn.

::: check chk:hcl-hotter
@fig:hcl-check-hotter cho thấy hai dải của carbon monoxide, G và H. (Carbon monoxide là chất độc mà không ai nhìn thấy hay ngửi thấy. Ở đây nó chỉ là một hình vẽ.) Một máy thô đã nhìn chúng, nên các răng nhoè vào nhau.

1. Chất khí nào nóng hơn?
2. Nó nóng gấp mấy lần, nếu bạn dùng khoảng cách của hai đỉnh?
3. Liên kết của chất khí nóng hơn có độ dài khác không? Bạn nhận ra điều đó bằng cách nào?
:::

::: figure fig:hcl-check-hotter {fig=p5-05-check-hotter width=1}
Cho @chk:hcl-hotter. Hai dải tính ra, vẽ như một máy có cửa sổ 8 cm⁻¹ sẽ cho thấy. Mỗi dải được chỉnh về cùng một độ cao.
:::
