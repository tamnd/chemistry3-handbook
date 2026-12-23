---
title: Kém hăm hở bao nhiêu?
source: content/A1-quantitative-analysis/06-activity/03-how-much-less-eager.md
source_hash: 1e6eb5da
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có một bức hình và một con số cho đám đông. Bây giờ ion ở giữa đám đông được mời phản ứng. Nó mất gì khi rời đi?

## Một ion trong chỗ trũng {#sec:act-hollow}

Một điện tích âm ở gần một điện tích dương làm giảm năng lượng của cả hai. Tính trung bình, ion ở giữa có quanh mình một phần dư nhỏ điện tích âm, nên nó nằm thấp hơn một ion không có láng giềng. Nó ngồi trong một chỗ trũng mà các láng giềng đã tạo ra (@fig:act-less-eager). Muốn ra ngoài để phản ứng, nó phải trả giá cho đoạn đường đi lên.

::: figure fig:act-less-eager {fig=a1-06-less-eager width=1}
Năng lượng của một ion trong nước muối 0,1 mol/L, so với chính ion ấy trong nước không có ion nào khác. Tính bằng quy tắc Davies, cho một, hai và ba điện tích. Bên phải, để so sánh, là năng lượng của nhiệt, $RT$.
:::

Chỗ trũng sâu bao nhiêu? Với một ion có một điện tích trong 0,1 mol/L, nó là 0,6 kJ cho mỗi mol, một phần tư năng lượng $RT$ của nhiệt. Đó là một chỗ trũng nhỏ. Với hai điện tích, nó là 2,4 kJ, và với ba điện tích là 5,5 kJ. Ở đây điện tích lại được tính bằng bình phương, và cũng vì hai lí do ấy: ion tạo ra một đám mây có phần dư gấp đôi, và mỗi phần của phần dư này hút một điện tích gấp đôi.

Một năng lượng nhỏ có tác dụng lớn khi nó đứng trong một số mũ, và trong một hằng số thì nó đứng đúng ở đó. Chỗ trũng 5,5 kJ/mol cho một thừa số $e^{5{,}5/2{,}48} = 9$. @fig:act-three-views đặt chỗ trũng vào một kí hiệu.

::: figure fig:act-three-views {fig=a1-06-three-views-crowd width=1}
Một lít nước muối, ba cách nhìn. Bạn thấy một chất lỏng trong. Các hạt vi mô có một đám đông. Phương trình có một kí hiệu mới, γ.
:::

Thừa số cho biết một ion được tính ít đi bao nhiêu được viết là $\gamma$, chữ gamma của tiếng Hi Lạp. Nếu $c$ là nồng độ thì ion tác động như một ion đơn độc có nồng độ $\gamma c$. Tích này, chia cho 1 mol/L để không còn đơn vị, là hoạt độ của mục trước. Khi $\gamma = 1$, ion không có đám đông nào. Khi $\gamma = 0{,}78$, một trăm ion tác động như 78 ion.

Ta có đo được $\gamma$ cho ion sodium không? Không. Không ai có thể đổ đầy một cái chai chỉ bằng ion sodium. Thí nghiệm nào cũng có trong đó một ion dương và một ion âm, và cho một con số chung cho cả cặp.

::: definition def:act-mean-activity-coefficient (Hệ số hoạt độ trung bình) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số hoạt độ trung bình** $\gamma_\pm$ của một muối là thừa số chung cho các ion của nó, đúng như một thí nghiệm cho ta. Với một muối có một ion dương và một ion âm trong công thức, $\gamma_\pm = \sqrt{\gamma_+\gamma_-}$.
:::

Từng giá trị riêng $\gamma_+$ và $\gamma_-$ đến từ một lí thuyết. Với muối ăn, lí thuyết đơn giản nhất cho cả hai cùng một giá trị, vì nó chỉ nhìn thấy điện tích, và cả hai đều có một điện tích.

## Định luật giới hạn {#sec:act-limiting-law}

Năm 1923, Peter Debye và Erich Hückel tính được đám mây [@wikipediadebyehuckel2026]. Con đường dài đi qua bài báo của họ dành cho tập P7. Nhưng bạn có thể đoán dạng của kết quả từ hai điều bạn đã có:

- bề dày của đám mây đi theo $1/\sqrt I$ (@eq:act-thickness), và năng lượng của hai điện tích đi theo một chia cho khoảng cách giữa chúng, nên độ sâu của chỗ trũng đi theo $\sqrt I$;
- độ sâu đi theo bình phương của điện tích.

::: law law:act-limiting-law (Định luật giới hạn của Debye và Hückel) {evidence=lab:act-salt-that-turns lean="none: một định luật tự nhiên với một khoảng áp dụng đã được đo"}
Trong các dung dịch loãng, hệ số hoạt độ của một ion có điện tích $z$ là
$$ \log_{10}\gamma = -A z^2 \sqrt{I/(\qty{1}{mol/L})}, \qquad A = \qty{0.509}{} \text{ trong nước ở 25 °C.} $$ {#eq:act-limiting}
:::

Trong đó không có gì nói về loại ion. Sodium, potassium, nitrate: chỉ điện tích là đáng kể. Chính điều đó làm cho định luật này rất có ích, và nó không thể cứ thế mà đi mãi (@fig:act-limiting-line). Nó được gọi là định luật giới hạn vì nó trở nên đúng khi $I$ tiến về không. Với muối ăn, nó đúng đến 1 phần trăm cho tới khoảng 0,006 mol/L, và không xa hơn.

::: figure fig:act-limiting-line {fig=a1-06-limiting-line width=0.98}
Định luật giới hạn cho các ion có 1, 2 và 3 điện tích, theo căn bậc hai của lực ion. Ba đường thẳng, và độ dốc của chúng theo tỉ lệ 1, 4, 9. Các chấm là giá trị đo được của muối ăn. Số liệu: [@hamer1972].
:::

## Quy tắc Davies {#sec:act-davies}

Cecil W. Davies muốn có một quy tắc cho những dung dịch của phòng thí nghiệm thật. Năm 1938 ông công bố một quy tắc tìm được bằng cách thử, và năm 1962 ông cho nó dạng ngày nay [@wikipediadavies2026]:
$$ \log_{10}\gamma = -A z^2 \left( \frac{\sqrt I}{1+\sqrt I} - \qty{0.30}{}\, I \right), \qquad I \text{ tính bằng mol/L.} $$ {#eq:act-davies}

Quy tắc này có hai phần hiệu chỉnh. Số $1 + \sqrt I$ dưới vạch phân số đến từ lí thuyết: ion có kích thước, nên đám mây không thể đến gần hơn lớp da của chúng. Số $0{,}30\,I$ không đến từ lí thuyết nào. Nó uốn đường cong đi lên trở lại, như các phép đo vẫn cho thấy (@fig:act-davies), và 0,30 là con số hợp với nhiều muối một cách không đến nỗi tệ.

::: figure fig:act-davies {fig=a1-06-davies-bends interactive=gamma-slider width=0.98}
Nét liền: quy tắc Davies cho 1, 2 và 3 điện tích. Nét đứt: định luật giới hạn. Các chấm: muối ăn, đo được. Trong bản web bạn chọn điện tích và lực ion. Số liệu: [@hamer1972].
:::

| $I$, mol/L | dấu ngoặc nhân với $A$ | $\gamma$, một điện tích | hai điện tích | ba điện tích |
| --- | --- | --- | --- | --- |
| 0,001 | 0,015 | 0,965 | 0,867 | 0,726 |
| 0,01 | 0,045 | 0,902 | 0,662 | 0,396 |
| 0,05 | 0,085 | 0,822 | 0,455 | 0,170 |
| 0,1 | 0,107 | 0,782 | 0,373 | 0,109 |
| 0,2 | 0,127 | 0,747 | 0,311 | 0,072 |
| 0,5 | 0,134 | 0,734 | 0,290 | 0,062 |

Hãy nhìn hàng 0,1 mol/L. Một ion có ba điện tích chỉ được tính bằng một phần chín của chính nó. Và hãy nhớ con số 0,107. Ta gọi nó là một *bậc*, và với nó bạn có thể hiệu chỉnh phần lớn các hằng số của cuốn sách này mà không cần máy tính.

::: example ex:act-limiting-law-fails (Ba con số cho một muối)
$\gamma_\pm$ của muối ăn ở 0,1 mol/L là bao nhiêu?

*Định luật giới hạn:* $10^{-0{,}509 \times 0{,}316} = 10^{-0{,}161} = 0{,}690$.

*Davies:* $0{,}316/1{,}316 - 0{,}030 = 0{,}210$, và $10^{-0{,}509 \times 0{,}210} = 10^{-0{,}107} = 0{,}782$.

*Đo được:* 0,779 [@hamer1972].

Định luật giới hạn sai 11 phần trăm, còn Davies sai chưa đến 1 phần trăm. Trong một bảng loại này, lượng muối được cho theo mỗi kilôgam nước chứ không theo mỗi lít. Ở 0,1 hai cách khác nhau chưa đến 1 phần trăm.
:::

## Hiệu chỉnh một hằng số {#sec:act-correct}

Lấy một acid HA bất kì. Ta viết hằng số của bảng bằng các hoạt độ rồi sắp xếp lại các chữ:
$$ K = \frac{a_{\ce{H3O+}}\, a_{\ce{A}}}{a_{\ce{HA}}} = 10^{-\mathrm{pH}} \cdot \frac{[\ce{A}]}{[\ce{HA}]} \cdot \frac{\gamma_{\ce{A}}}{\gamma_{\ce{HA}}}. $$

Ở nửa đường, hai nồng độ bằng nhau và triệt tiêu. Máy đo đọc $10^{-\mathrm{pH}}$ như một hoạt độ, nên chỗ ấy không cần hiệu chỉnh. Cái còn lại là thừa số cuối. Viết bằng logarit, với một bậc $s = 0{,}107$ ở 0,1 mol/L cho mỗi đơn vị của $z^2$:
$$ \mathrm{pH}_\text{nửa đường} = \mathrm{p}K_\mathrm{a} - s\,(z_{\ce{A}}^2 - z_{\ce{HA}}^2). $$ {#eq:act-half-way}

Vậy hãy đếm điện tích, lấy bình phương, rồi trừ. Với phthalate, dạng acid có một điện tích và dạng base có hai: $4 - 1 = 3$ bậc.

::: example ex:act-phthalate (Khoảng lệch của năm 1955)
Ở nửa đường, trong bình có 25 mmol/L dạng acid, 25 mmol/L dạng base và 75 mmol/L ion dương, vì các điện tích dương phải cân bằng $25 + 2 \times 25$. Vậy $I = \tfrac12(0{,}025 + 4 \times 0{,}025 + 0{,}075) = 0{,}100$ mol/L, và một bậc là 0,107.

$$ \mathrm{pH} = \qty{5.41}{} - 3 \times \qty{0.107}{} = \qty{5.09}{}. $$

Bower và Bates tìm được 5,08.
:::

Hãy thử nó trên cả đường cong chứ không chỉ ở một điểm: @fig:act-repaired lại có mười chín điểm đo được. Đường vẽ được tính với lực ion của từng điểm. Lực ion thay đổi từ 0,055 đến 0,137 mol/L, vì ngày càng nhiều ion có hai điện tích đi vào bình. Không điểm đo nào cách đường quá 0,02. Thế là tốt ngang với chính phép đo của họ.

::: figure fig:act-repaired {fig=a1-06-curve-repaired width=0.98}
Các điểm của năm 1955 với hai đường cong tính được. Đường trên dùng hằng số của bảng nguyên như thế. Đường dưới dùng cũng hằng số ấy, đã hiệu chỉnh cho đám đông ở từng điểm. Số liệu: [@bower1955].
:::

Còn trang đầu? Dung dịch đệm loãng có $I = 0{,}004$ mol/L và một bậc là 0,030, nên máy đo chỉ $7{,}20 - 3 \times 0{,}030 = 7{,}11$. Với muối, $I = 0{,}104$, một bậc là 0,108, và máy đo chỉ $7{,}20 - 3 \times 0{,}108 = 6{,}88$. Chính muối đã làm điều đó, và máy đo lúc nào cũng đúng. @fig:act-correct vẽ con đường ấy thành bốn trạm.

::: figure fig:act-correct {fig=a1-06-correct-a-constant width=1}
Từ cái bảng đến cái cốc: bốn trạm của một lần hiệu chỉnh, với các con số của phthalate.
:::

## Máy đo đọc cái gì {#sec:act-ph}

Trong P2, pH là logarit của một nồng độ, và một ghi chú nói rằng đó là một phép gần đúng (@def:pro-ph). Đây là câu tốt hơn: *pH là số đối của logarit hoạt độ của ion oxonium*, $\mathrm{pH} = -\log_{10} a_{\ce{H3O+}}$. Trong bình của năm 1955, hoạt độ ấy là $10^{-5{,}08} = 8{,}3 \times 10^{-6}$. Nồng độ thì lớn hơn, $8{,}3 \times 10^{-6}/0{,}782 = 1{,}06 \times 10^{-5}$ mol/L (@fig:act-ph).

::: figure fig:act-ph {fig=a1-06-ph-is-activity width=1}
Hai câu hỏi về cùng một bình. Máy đo trả lời câu thứ nhất. Cho cân bằng điện tích của Chương 4, bạn cần câu thứ hai.
:::

Vì thế mà các bảng có hai loại "hằng số trong 0,1 mol/L muối". Có loại tính ion oxonium bằng hoạt độ, như máy đo cho ta. Có loại tính nó bằng nồng độ, và khi đó $\mathrm{p}K'$ thấp hơn thêm một bậc. Các hàng cho citric acid trong @sec:act-three-rows thuộc loại thứ hai. Nếu lẫn hai loại, bạn sai 0,1, và không bảng nào báo cho bạn biết.

## Tan nhiều hơn {#sec:act-solubility}

Bây giờ đến điều dự đoán ở những trang đầu. Một chất rắn cho ion vào nước, và các ion quay về với chất rắn. Trong một đám đông, các ion trong nước được tính ít hơn, nên số quay về ít hơn (@fig:act-why-more). Chất rắn đi vào nước nhiều hơn, cho đến khi tích của các *hoạt độ* lại bằng $K_\mathrm{sp}$.

::: figure fig:act-why-more {fig=a1-06-why-more-dissolves width=1}
Một chất rắn trong nước tinh khiết và trong nước muối. Muối không có ion nào chung với chất rắn. Hình vẽ, số các ion không theo đúng tỉ lệ.
:::

::: example ex:act-silver-chloride (Silver chloride trong potassium nitrate)
Với silver chloride, $K_\mathrm{sp} = 1{,}8 \times 10^{-10}$. Bao nhiêu tan trong nước, và bao nhiêu trong potassium nitrate 0,1 mol/L?

Trong nước: $s = \sqrt{1{,}8 \times 10^{-10}} = 1{,}342 \times 10^{-5}$ mol/L (@ex:sto-agcl).

Trong dung dịch muối: $\gamma s \cdot \gamma s = K_\mathrm{sp}$, nên $s = 1{,}342 \times 10^{-5}/0{,}782 = 1{,}72 \times 10^{-5}$ mol/L. Tức là nhiều gấp 1,3 lần.
:::

::: example ex:act-barium-sulfate (Barium sulfate, với hai điện tích)
Ở đây $K_\mathrm{sp} = 1{,}1 \times 10^{-10}$, và phép tính đơn giản cho $1{,}049 \times 10^{-5}$ mol/L trong nước. Trong potassium nitrate 0,1 mol/L, mỗi ion trong hai ion có $\gamma = 0{,}373$:
$$ s = \frac{\qty{1.049}{} \times 10^{-5}}{\qty{0.373}{}} = \qty{2.81}{} \times 10^{-5} \text{ mol/L.} $$

Vậy chất rắn tan nhiều gấp 2,7 lần. Bạn đã viết ra điều gì?
:::

@fig:act-more-dissolves có trọn các đường cong. Với barium sulfate, ở 0,1 mol/L nó cho thấy 2,6 chứ không phải 2,7. Trong nước tinh khiết, số ít ion từ chất rắn tự chúng cũng là một đám đông nhỏ, và hình có tính đến điều này, còn ví dụ thì bỏ qua. Trong các đường cong có một lời cảnh báo cho mọi người cân một chất kết tủa, như bạn sẽ làm ở Chương 9: một dung dịch đầy những muối khác giữ lại nhiều chất rắn của bạn hơn. Và khi muối có một ion chung với chất rắn, hai hiệu ứng kéo về hai phía ngược nhau. Ion chung đẩy phần lớn chất rắn đã tan ra ngoài, còn đám đông cho một ít quay vào.

::: figure fig:act-more-dissolves {fig=a1-06-more-dissolves width=0.98}
Hai chất rắn tan nhiều hơn bao nhiêu khi trong nước có potassium nitrate. Độ tan trong nước tinh khiết là 1. Tính bằng quy tắc Davies.
:::

::: check chk:act-correct-it
1. Đọc $\gamma$ cho một điện tích và cho hai điện tích ở 0,05 mol/L từ @fig:act-check-correct.
2. $\mathrm{p}K_\mathrm{a}$ của acetic acid là 4,76. Máy đo sẽ chỉ bao nhiêu ở nửa đường khi lực ion là 0,05 mol/L?
3. Ammonium, $\ce{NH4+}$, là một acid mang điện tích dương, còn ammonia không có điện tích. Ở nửa đường, khi bạn thêm muối thì số của máy đo dịch về phía nào?
4. Một người bạn hiệu chỉnh cho silver chloride và được độ tan *nhỏ hơn* trong nước muối. Bước nào đã sai?
:::

::: figure fig:act-check-correct {fig=a1-06-check-correct-it width=0.98}
Cho phần tự kiểm tra. Quy tắc Davies cho một và hai điện tích.
:::
