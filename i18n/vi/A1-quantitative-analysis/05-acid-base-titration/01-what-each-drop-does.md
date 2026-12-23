---
title: Mỗi giọt làm gì
source: content/A1-quantitative-analysis/05-acid-base-titration/01-what-each-drop-does.md
source_hash: 5bb69497
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bốn mươi chín giọt lười biếng? {#sec:abt-lazy}

Ta hãy ghi sổ cho cái bình đỏ. Lúc đầu nó có $25 \times 0{,}0099 = 0{,}2475$ mmol $\ce{H3O+}$, tức là 247,5 µmol. Mỗi giọt mang đến $0{,}05 \times 0{,}10 = 0{,}005$ mmol, hay 5,0 µmol, $\ce{OH-}$. Trong bình có một phản ứng và không có phản ứng nào khác:

$$ \ce{H3O+ + OH- -> 2 H2O} . $$ {#eq:abt-one-reaction}

Trong thực tế có thể coi nó là hoàn toàn, và nó xong ngay khi giọt được trộn đều. @fig:abt-three-views đi theo một giọt.

::: figure fig:abt-three-views {fig=a1-05-three-views-one-drop width=1}
Một giọt với ba cách nhìn. Trong một mẩu nhỏ của bình, mỗi ion hydroxide tìm được một ion oxonium và trở thành nước. Sodium và chloride không làm gì.
:::

Vậy giọt thứ nhất lấy đi 5 µmol $\ce{H3O+}$. Giọt thứ mười lấy đi 5 µmol, và giọt thứ bốn mươi chín cũng thế. Các giọt lười biếng đã làm việc chăm đúng bằng giọt nổi tiếng. Đây là cuốn sổ.

| Số giọt | $\ce{H3O+}$ còn lại, µmol | pH |
| --- | --- | --- |
| 0 | 247,5 | 2,00 |
| 1 | 242,5 | 2,01 |
| 10 | 197,5 | 2,11 |
| 20 | 147,5 | 2,25 |
| 30 | 97,5 | 2,43 |
| 40 | 47,5 | 2,75 |
| 45 | 22,5 | 3,08 |
| 48 | 7,5 | 3,56 |
| 49 | 2,5 | 4,04 |
| 50 | không còn, và thừa 2,5 $\ce{OH-}$ | 9,96 |
| 51 | không còn, và thừa 7,5 $\ce{OH-}$ | 10,43 |

Hãy đọc cột giữa. Nó đi xuống như một cầu thang, bậc nào cũng bằng nhau. Bây giờ hãy đọc cột cuối. Nó ngủ suốt bốn mươi lăm giọt, rồi bỏ chạy. Sự khác nhau ấy từ đâu ra?

Nó từ chính pH mà ra. pH là một logarit (@def:pro-ph). Nó không hỏi bạn lấy đi bao nhiêu. Nó hỏi nồng độ giảm *bao nhiêu lần*. Giọt thứ nhất lấy 5 trong 247,5, tức là giảm 1,02 lần. Giọt thứ bốn mươi chín lấy 5 trong 7,5, và còn lại một phần ba: giảm 3 lần. Cùng 5 µmol ấy chẳng là gì với một cái bình giàu, còn với một cái bình nghèo thì gần như là tất cả. Và giọt thứ năm mươi làm nồng độ của $\ce{H3O+}$ giảm 830 000 lần. Trong @fig:abt-same-work, công việc của các giọt và pH của chúng đứng cạnh nhau.

::: figure fig:abt-same-work {fig=a1-05-each-drop-the-same-work width=1}
Các cột cho thấy mỗi giọt làm gì: lúc nào cũng 5 µmol proton. Đường nối là pH sau giọt ấy. Tính cho cái bình ở phần mở đầu.
:::

Vậy chỗ dốc đứng, mà chương này gọi là *vách đứng*, không do một phản ứng nhanh, một giọt mạnh hơn hay chất màu tạo ra. Nó do cách ta viết kết quả tạo ra. Nếu bạn vẽ lượng $\ce{H3O+}$ theo số giọt thì bạn được một đường thẳng đi xuống đến không rồi dừng, và không có vách đứng ở đâu cả.

Thế thì vách đứng có phải là trò của tờ giấy không? Không chỉ thế. Chất màu cũng cảm thấy nó. Quỳ là một acid có hai màu, và một phân tử chất màu còn proton hay không là tuỳ vào tỉ số của $[\ce{H3O+}]$ với hằng số của chất màu (@eq:buf-indicator). Mà tỉ số chính là thứ logarit cho thấy. Một phân tử chất màu không để ý xem cái bình có mất 5 µmol hay không. Nó để ý rằng bây giờ có ít hơn trước 830 000 lần.

## Ba cái tên {#sec:abt-names}

Bây giờ ta cần ba từ, và hai trong số đó hay bị lẫn với nhau.

::: definition def:abt-titration (Chuẩn độ) {lean="none: định nghĩa một phương pháp"}
Trong một phép **chuẩn độ**, một dung dịch có nồng độ đã biết, gọi là chất chuẩn độ, được thêm từng bước nhỏ vào chất phân tích cho đến khi hai bên phản ứng hết với nhau. Lượng chất chuẩn độ cho biết lượng chất phân tích.
:::

::: definition def:abt-equivalence-point (Điểm tương đương) {lean="none: một định nghĩa; các lượng là lượng của phương trình đã cân bằng"}
Ở **điểm tương đương**, lượng chất chuẩn độ đã thêm vào đúng bằng lượng mà phương trình đã cân bằng đòi hỏi, không hơn và không kém. Thể tích của nó là $V_\mathrm{e}$.
:::

::: definition def:abt-end-point (Điểm cuối) {lean="none: một định nghĩa; nó gọi tên một điều quan sát được"}
**Điểm cuối** là điểm mà ở đó có người dừng tay, vì một dấu hiệu đã hiện ra: một màu, một bước nhảy trên máy đo, một đám đục trong chất lỏng.
:::

Điểm tương đương là một sự thật về phản ứng. Chưa ai từng nhìn thấy nó. Điểm cuối là một sự kiện đối với một con mắt hay một cái máy, nó có thời điểm và có người chứng kiến. Một phép chuẩn độ tốt đưa hai điểm lại gần nhau đến mức chỗ khác nhau không còn quan trọng. Nhưng chúng không phải là một, và phần lớn chương này nói về khoảng ở giữa chúng.

Trong cái bình đỏ, điểm tương đương ở $247{,}5/100 = 2{,}475$ mL. Đó là 49,5 giọt, nên nó nằm ở giữa giọt thứ 50. Điểm cuối ở 50 giọt, 2,500 mL. Hai điểm cách nhau nửa giọt, một phần trăm của tất cả. Với giọt to chừng này, không ai làm tốt hơn được với một thể tích nhỏ như thế. Có hai lối ra: để phép chuẩn độ cần nhiều chất chuẩn độ hơn, hoặc làm cho giọt nhỏ đi. @fig:abt-burette-balance có lối thứ ba.

::: figure fig:abt-burette-balance {fig=a1-05-burette-and-balance width=1}
Một phép chuẩn độ, đọc theo hai cách. Burette cho một thể tích với độ không đảm bảo khoảng 0,02 mL. Cái cân cho khối lượng đã rời khỏi chai, và nó không để tâm đến những giọt bám trên thành hay đến nhiệt độ. Các số đọc do chúng tôi đặt ra.
:::

Lối thứ ba ở bên phải của hình. Đừng đọc thể tích nữa. Hãy cân chất chuẩn độ trước và sau. Một giọt có khối lượng khoảng 0,05 g, và một cái cân hiện đến 0,01 g thấy được một phần năm giọt. Ta sẽ dùng cách này cho quả chanh.

## Năm chỗ trong bình {#sec:abt-five-places}

Một acid mạnh là một cái bình đơn giản, vì chỉ có một thứ để đếm. Phần lớn acid trong thức ăn, trong sông và trong thuốc là acid yếu. Vậy đây là cái bình của chương này, và bạn sẽ gặp nó nhiều lần: 25,00 mL acetic acid (ethanoic acid) 0,100 mol/L, và sodium hydroxide 0,100 mol/L. Tập P2 đã cho bạn đường cong cùng vài quy tắc ngắn cho nó (@fig:buf-titration-weak). Ở đây ta nhìn vào đám đông.

::: definition def:abt-titration-curve (Đường cong chuẩn độ) {lean="none: một định nghĩa"}
Một **đường cong chuẩn độ** cho thấy pH trong bình theo thể tích chất chuẩn độ đã thêm vào.
:::

::: example ex:abt-ethanoic (Năm chỗ)
Trong bình có 2,500 mmol acetic acid, $\ce{CH3COOH}$, với $\mathrm{p}K_\mathrm{a} = 4{,}757$ [@harveyacpka2026]. Ở năm chỗ, trong bình có gì?

| Chất chuẩn độ, mL | pH | $\ce{CH3COOH}$, mmol | $\ce{CH3COO-}$, mmol | $\ce{OH-}$ tự do, mmol |
| --- | --- | --- | --- | --- |
| 0 | 2,88 | 2,467 | 0,033 | 0,000 |
| 12,50 | 4,76 | 1,249 | 1,251 | 0,000 |
| 24,90 | 7,15 | 0,010 | 2,490 | 0,000 |
| 25,00 | 8,73 | 0,0003 | 2,4997 | 0,0003 |
| 25,10 | 10,30 | 0,000 | 2,500 | 0,010 |

*Lúc đầu*, 1,3 phần trăm số phân tử đã mất proton.

*Ở nửa đường*, số phân tử bằng số ion. pH là hằng số của acid.

*Ngay trước khi kết thúc*, cứ 250 phân tử thì còn lại một. 0,1 mL tiếp theo sẽ lấy nó đi.

*Ở điểm tương đương*, gần như tất cả là acetate. Một ít ion, khoảng một trong 9000, đã lấy một proton của nước, và mỗi ion như thế để lại một ion hydroxide. Vì vậy dung dịch hơi có tính base, tuy không ai cho quá tay.

*Quá điểm ấy*, acid đã hết. 0,10 mL thừa ra có 0,010 mmol hydroxide, và nó ở lại.
:::

@fig:abt-five-places đếm các hạt ở mỗi chỗ trong năm chỗ này.

::: figure fig:abt-five-places {fig=a1-05-five-places-in-the-flask width=1}
Đám đông ở năm chỗ. Mỗi hình có 250 hạt của acid, ở hai dạng của nó, và hình cuối có thêm một ion hydroxide không tìm được bạn. Nước và sodium không được vẽ.
:::

Hãy nhìn ba hình cuối. Chúng gần như giống hệt nhau! Một hạt trong 250 hạt đã thay đổi. Đó là toàn bộ nội dung của vách đứng: pH đi từ 7,15 đến 10,30, mà trong bình hầu như không có gì xảy ra. Một tấm ảnh chụp các phân tử sẽ chẳng cho bạn thấy gì. pH cho thấy điều ấy, vì nó chỉ nhìn những hạt hiếm.

Đó là tin tốt cho phương pháp. Chỗ nhạy nhất của đường cong là chỗ dấu vết cuối cùng của chất phân tích biến mất, và đó chính là chỗ ta muốn tìm.

Trong @fig:abt-one-drop bạn có thể tự đi dọc theo đường cong.

::: figure fig:abt-one-drop {fig=a1-05-one-drop-one-point interactive=one-drop-one-point width=1}
Cái bình của @ex:abt-ethanoic và đường cong của nó. Trên giấy bạn thấy ba chỗ dừng. Trong bản web bạn dịch thể tích từng bước 0,1 mL.
:::

::: check chk:abt-in-the-flask
@fig:abt-check-flask cho thấy bốn đám đông của cùng một phép chuẩn độ, một acid yếu với một base mạnh.

1. Hãy xếp chúng theo thứ tự chúng xuất hiện.
2. Ở đám nào trong bốn đám, pH bằng $\mathrm{p}K_\mathrm{a}$ của acid?
3. Trong cái bình đỏ ở phần mở đầu, người ta làm cho giọt nhỏ đi một nửa. Hãy tính pH sau các giọt 98, 99 và 100. Giọt nào trong ba giọt là điểm tương đương, và giọt nhỏ hơn có làm vách đứng cao hơn không?
:::

::: figure fig:abt-check-flask {fig=a1-05-check-what-is-in-the-flask width=1}
Cho phần tự kiểm tra. Vòng tròn đặc là phân tử acid, vòng tròn rỗng là ion của nó, và chấm nhỏ sẫm màu là ion hydroxide.
:::
