---
title: Khi cái vòng quá đông
source: content/B2-metabolism-and-bioenergetics/08-fats-and-ketones/04-when-the-circle-is-crowded.md
source_hash: f973a1d2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nhiều khách mà ít phụ tá {#sec:ket-crowded}

Trời vừa sáng. Bữa ăn gần nhất đã lâu rồi, và gan có hai việc cùng lúc. Nó đốt chất béo cho chính mình, và nó gửi glucose vào máu cho những tế bào không thể thiếu glucose.

Nó làm ra glucose ấy từ các phân tử nhỏ, và con đường này đi qua oxaloacetate. Vì thế oxaloacetate rời khỏi vòng. Từ @sec:cit-dry bạn biết điều đó nghĩa là gì: *ít phụ tá hơn.* Cùng lúc ấy, β-oxi hoá mang các nhóm acetyl đến, hết nhóm này đến nhóm khác. Mỗi nhóm cần một oxaloacetate, mà oxaloacetate thì không đủ.

::: figure fig:ket-crowded {fig=b2-08-crowded-circle width=1}
Gan sau một đêm. Các nhóm acetyl đi vào từ chất béo, còn oxaloacetate đi ra để làm glucose. Những nhóm acetyl không tìm được phụ tá thì nối với nhau.
:::

Một nhóm acetyl không rời ti thể được khi còn gắn trên coenzyme A, và bản thân coenzyme A cũng khan hiếm. Nếu toàn bộ coenzyme A đều có hàng thì β-oxi hoá dừng lại, vì động tác 4 cần một coenzyme A rảnh. Gan cần một lối thoát.

## Ba lữ khách nhỏ {#sec:ket-travellers}

Lối thoát ấy là mẹo cũ nhất của tập này. Hai nhóm acetyl nối vào nhau, đầu với đuôi, như trong mọi phản ứng ngưng tụ Claisen. Tổng cộng là:

$$ \text{2 acetyl-CoA} + \ce{H2O} \longrightarrow \text{acetoacetate} + \text{2 CoA-SH} + \ce{H+} $$ {#eq:ket-make}

(Gan đi một đoạn vòng nhỏ. Một nhóm acetyl thứ ba giúp sức, và đến cuối nó lại trở ra [@wikipediaketogenesis2026].)

Acetoacetate có bốn nguyên tử carbon, một điện tích, và không có coenzyme A. Nó tan trong nước và đi được trong máu. Từ nó có thêm hai phân tử nữa. Nếu nó lấy hai H từ NADH thì C=O của nó trở thành OH, và ta có *3-hydroxybutyrate*. Còn nếu nó mất một $\ce{CO2}$ thì còn lại *acetone*. Hãy nhìn @fig:ket-travellers và tìm xem vì sao việc này tự xảy ra: C=O đứng cách đúng khoảng với nhóm carboxylate.

::: definition def:ket-ketone-body (Thể ketone) {lean="none: một định nghĩa"}
**Thể ketone** là một trong ba phân tử nhỏ mà gan làm ra từ acetyl coenzyme A: acetoacetate, 3-hydroxybutyrate và acetone. Hai chất đầu là nhiên liệu cho các cơ quan khác.
:::

::: figure fig:ket-travellers {fig=b2-08-three-small-travellers width=1}
Ba lữ khách. Acetoacetate là chất đầu tiên. Hai chất kia làm ra từ nó, một chất thêm hai electron và một chất bớt một $\ce{CO2}$.
:::

Cái tên này đã cũ và không hay. Chúng không phải là "thể" gì cả mà là các phân tử trong dung dịch, và 3-hydroxybutyrate thậm chí không phải là một ketone. Chúng tôi giữ cái tên vì ai cũng dùng nó.

Ai ăn chúng? Tim, cơ và não ăn. *Gan* thì không. Nó thiếu một enzyme, enzyme gắn lại coenzyme A lên acetoacetate [@wikipediaketonebodies2026]. Nghe như một lỗi của tự nhiên, mà đó lại chính là chỗ mấu chốt. Một người nấu bếp mà ăn hết mọi món mình nấu thì chẳng gửi được gì ra bàn.

::: figure fig:ket-liver-brain {fig=b2-08-liver-makes-brain-uses width=1}
Một cơ quan làm ra, các cơ quan khác dùng. Gan biến chất béo thành những phân tử nhỏ tan được. Não biến chúng trở lại thành các nhóm acetyl.
:::

Với não, đây là một sự giúp đỡ lớn. Não hầu như không lấy được năng lượng từ các acid béo dài. Khi glucose thiếu, thể ketone cho não một phần những gì nó cần, và sau một thời gian dài thì là một phần lớn. Còn một ít glucose thì lúc nào nó cũng cần [@wikipediaketonebodies2026].

::: example ex:ket-one-ketone (Một lữ khách đáng giá bao nhiêu?)
Một tế bào não được bao nhiêu ATP từ một 3-hydroxybutyrate?

*Trở lại thành ketone:* hai H sang NAD⁺. Một khay tròn, 2,5 ATP.

*Tay cầm:* coenzyme A đến từ succinyl coenzyme A. Trong cái vòng, thioester này lẽ ra đã trả cho một GTP (@sec:cit-around). Vậy nó tốn 1.

*Cắt:* động tác 4 làm nó thành hai nhóm acetyl, và đó là $2 \times 10 = 20$ ATP.

*Cộng lại:* $20 + 2{,}5 - 1 = 21{,}5$ ATP. Với acetoacetate thì là $20 - 1 = 19$.

*Có hợp lí không?* Nửa acetoacetate thay cho một nhóm acetyl và cho 9,5 thay vì 10 ATP. Đoạn đường vòng tốn 5 phần trăm.
:::

Với cả một palmitic acid thì đoạn đường vòng tốn bao nhiêu? Tám nhóm acetyl của nó làm thành bốn acetoacetate. Mỗi chất tốn một ATP ở đầu bên kia. Vậy có 102 ATP đến nơi chứ không phải 106.

## Thể ketone lúc khoẻ và lúc bệnh {#sec:ket-health}

Có thể ketone không phải là dấu hiệu rằng có gì đó sai. Một lá gan khoẻ làm ra chúng mỗi khi glycogen của nó sắp cạn, và các cơ quan khoẻ đốt chúng. Một hormone đứng canh. *Insulin* bảo các tế bào mỡ thả ra ít chất béo hơn, và nó làm chậm cánh cửa dành cho các mạch dài (@sec:ket-handle) [@wikipediaketogenesis2026]. Nhờ thế dòng chảy vẫn nhỏ.

Có một căn bệnh trong đó tín hiệu này bị thiếu. Ở bệnh tiểu đường loại 1 (cũng gọi là đái tháo đường), cơ thể không làm ra insulin, hoặc hầu như không. Khi không được điều trị thì không có gì giữ dòng chảy lại. Lúc ấy thể ketone dồn lên. Hãy nhìn @eq:ket-make: mỗi acetoacetate kéo theo một H⁺. Máu trở nên có tính acid, và điều này đe doạ tính mạng. *Đó là một ca cấp cứu và cần bác sĩ ngay lập tức* [@medlineplusketoacidosis2026]. Cuốn sách này không đưa ra con số nào về việc đó, và không ai xét đoán được nó từ một trang sách.

Vậy một từ dùng cho hai chuyện khác nhau. Trong một cơ thể khoẻ, thể ketone là nhiên liệu có vòi khoá. Trong căn bệnh kia, cái vòi không còn nữa.

## Một tỉ số cho thấy một cái khay {#sec:ket-ratio}

Acetoacetate và 3-hydroxybutyrate khác nhau hai electron, và một enzyme trong ti thể chuyển các electron ấy qua lại:

$$ \text{acetoacetate} + \ce{NADH} + \ce{H+} \rightleftharpoons \text{3-hydroxybutyrate} + \ce{NAD+} $$ {#eq:ket-ratio}

Giả sử bước này ở gần cân bằng, và pH không đổi. Khi ấy định luật tác dụng khối lượng nói rằng

$$ \frac{[\text{3-hydroxybutyrate}]}{[\text{acetoacetate}]} = K' \times \frac{[\ce{NADH}]}{[\ce{NAD+}]}. $$

Bạn không nhìn vào trong một ti thể của gan được. Nhưng hai acid này đi ra máu, và ở đó người ta đo được chúng. *Tỉ số ở bên ngoài kể về tỉ số ở bên trong.* Nếu tỉ số khay đầy trên khay rỗng tăng gấp đôi thì tỉ số này cũng tăng gấp đôi (@fig:ket-ratio).

::: figure fig:ket-ratio {fig=b2-08-ratio-shows-the-tray width=1}
Tỉ số của hai acid theo tỉ số khay đầy trên khay rỗng. Cả hai tính so với một trạng thái ban đầu bằng 1. Tính ra từ định luật tác dụng khối lượng.
:::

Bạn đã làm một việc tương tự ở Chương 6, nơi lactate và pyruvate cho thấy các khay ở bên ngoài ti thể.

::: check chk:ket-travellers
@fig:ket-check-travellers cho thấy một sơ đồ có bốn mũi tên. Một trong số đó không có trong cơ thể.

1. Mũi tên nào, và ở đó thiếu cái gì?
2. Ở mũi tên nào có một H⁺ đi ra máu?
3. Hồng cầu không có ti thể. Nó có đốt được thể ketone không?
:::

::: figure fig:ket-check-travellers {fig=b2-08-check-travellers width=1}
Cho @chk:ket-travellers. Bốn mũi tên, và một mũi tên sai.
:::
