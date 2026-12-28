---
title: Vì sao là một vòng
source: content/B2-metabolism-and-bioenergetics/07-the-citric-acid-cycle/02-why-a-circle.md
source_hash: d70f579e
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là bức tường. Một nhóm acetyl có một liên kết C−C, và liên kết ấy phải đứt, nếu không thì chẳng bao giờ có hai phân tử $\ce{CO2}$. Ta hãy thử làm nó đứt.

## Liên kết không đứt được {#sec:cit-closed-road}

Một phân tử $\ce{CO2}$ rời đi thì mang theo nguyên tử carbon của mình và hai nguyên tử oxygen. Nó *không* mang theo hai electron của liên kết C−C. Chúng ở lại trên nguyên tử carbon láng giềng cũ. Một cặp electron riêng trên một nguyên tử carbon là một thứ đắt đỏ, trừ khi nó tìm được ngay một chỗ tốt hơn.

Nhóm C=O là một chỗ như thế, nếu nó đứng cách đúng một khoảng. Hãy đếm từ nguyên tử carbon sắp rời đi. Nguyên tử kế tiếp nhận cặp electron. Nếu nguyên tử *sau* nguyên tử ấy thuộc về một nhóm C=O thì cặp electron có thể trượt vào đó và ngồi trên oxygen. Trong hoá học hữu cơ, bạn đã gặp việc này: một acid có nhóm C=O ở vị trí beta thì mất $\ce{CO2}$.

::: figure fig:cit-where-break {fig=b2-07-where-it-can-break width=1}
Cùng một câu hỏi cho ba phân tử: khi $\ce{CO2}$ rời đi thì cặp electron đi đâu? Trong acetate, nó không có chỗ. Trong phân tử ở giữa, có một nhóm C=O đứng cách đúng khoảng. Trong pyruvate, nhóm ấy đứng quá gần một nguyên tử, nên cần có phụ tá.
:::

Bây giờ hãy nhìn acetate trong @fig:cit-where-break. Khi nhóm carboxylate của nó rời đi, cặp electron ở lại trên một nhóm $\ce{CH3}$ trơ trọi. Không còn nguyên tử nào khác, không có C=O, chẳng có gì. *Đây là bức tường.* Hai nguyên tử carbon này khó đốt không phải vì trong chúng có quá ít thứ để đốt. Chúng khó đốt vì giữa chúng không có chỗ cho một cặp electron đứng đợi.

Quy tắc chỉ nói rằng cặp electron cần *một* chỗ nào đó. Vài loài vi khuẩn sống không cần oxygen đã tìm ra một chỗ khác, trong một enzyme có nickel. Enzyme ấy tách thẳng nhóm acetyl ra, và chúng biến acetate thành $\ce{CO2}$ mà không cần cái vòng của chúng ta [@wikipediawoodljungdahl2026; @wikipediaacetylcoasynthase2026]. Tế bào của bạn không có enzyme nào như vậy. Với chúng, tường là tường.

Bạn sẽ làm gì? Bạn không đổi được quy tắc. Nhưng bạn đổi được phân tử. Hãy treo hai nguyên tử carbon lên một thứ lớn hơn, dựng một nhóm C=O cách đúng khoảng, để $\ce{CO2}$ đi, rồi lấy lại cái thứ lớn hơn ấy.

Đó là toàn bộ ý tưởng của chu trình citric acid. Nó là một vòng vì cái thứ lớn hơn phải trở về. Tế bào có quá ít thứ ấy nên không thể dùng hết nó.

## Hai nối vào bốn {#sec:cit-join}

Cái thứ lớn hơn là *oxaloacetate*. Nó có bốn nguyên tử carbon, và một trong số đó là nhóm C=O đang đói một cặp electron. Acetyl coenzyme A là bên cho. Trong túi bạn đang có món quà thứ hai của lưu huỳnh: nhờ nó, một base lấy được một H⁺ của nhóm $\ce{CH3}$.

::: figure fig:cit-two-on-four {fig=b2-07-two-on-four width=1}
Hai nguyên tử carbon nối vào bốn. Trước hết một base của enzyme lấy một H⁺ của $\ce{CH3}$. Rồi cặp electron tấn công nhóm C=O của oxaloacetate. Cuối cùng nước đến và coenzyme A rời đi. Liên kết mới là liên kết đậm. (Histidine được lược đi. Vì thế bạn thấy O⁻ ở hai chỗ mà nó cho H⁺, nơi văn bản nói là OH.)
:::

Hãy lấy ngón tay đi theo các mũi tên trong @fig:cit-two-on-four.

1. Một nhóm carboxylate của enzyme, thuộc một aspartate, lấy một H⁺ của $\ce{CH3}$. Cặp electron của liên kết này dời vào giữa hai nguyên tử carbon, và cặp của C=O đi lên oxygen, nơi một histidine đợi sẵn với một H⁺ [@murphy2015]. Bây giờ hai nguyên tử carbon ấy là một enol.
2. Enol trao cặp electron của mình cho nhóm C=O của oxaloacetate. Một liên kết C−C ra đời, và nguyên tử oxygen cũ của C=O trở thành OH.
3. Nước tấn công thioester. Coenzyme A ra về với H của nó, và ở lại là một nhóm carboxylate.

Hai với bốn là sáu. Phân tử mới là *citrate*, ion của thứ acid làm quả chanh chua:

$$ \text{acetyl-CoA} + \text{oxaloacetate} + \ce{H2O} \longrightarrow \text{citrate} + \ce{CoA-SH} + \ce{H+} $$ {#eq:cit-join}

Nhà hoá học hữu cơ nhìn bước 2 và nói: một bên cho có hydrogen alpha, một ketone làm bên nhận, một nhóm OH ở vị trí beta. Đây là phản ứng aldol. Phần còn lại là bước 3, và nó làm đúng việc mà lưu huỳnh có mặt để làm. Khi thioester bị cắt, nhiều năng lượng Gibbs được giải phóng, nên phản ứng nối này chỉ chạy một chiều [@wikipediacitratesynthase2026]. Lát nữa bạn sẽ thấy cái vòng cần cú đẩy này đến mức nào.

## Enzyme nắm tay lại {#sec:cit-closing}

Trong nước, một thioester còn có số phận thứ hai, và số phận ấy đáng buồn. Nước có thể tấn công nó *trước khi* nó gặp oxaloacetate. Khi ấy nhóm acetyl lại thành acetate, và cú đẩy bị phí mất. Enzyme citrate synthase làm thế nào để giữ nước ở ngoài cho đến đúng lúc?

Nó khép lại. Oxaloacetate gắn vào trước. Điều đó làm enzyme đổi hình dạng, và chỉ khi ấy mới có chỗ cho acetyl coenzyme A [@wikipediacitratesynthase2026]. Chúng ta có hai tinh thể của enzyme này từ tim lợn, và trong đó bạn thấy được hai hình dạng (@fig:cit-synthase).

::: figure fig:cit-synthase {fig=b2-07-synthase-closes width=1 interactive=synthase-closes}
Citrate synthase, mỗi quả cầu là một amino acid. Bên trái: mở, có citrate và không có coenzyme A. Bên phải: khép, có citrate và coenzyme A. Phần có màu đã quay 19 độ. Chúng tôi đo điều này trong các mục 1CTS và 2CTS của Protein Data Bank [@pdb1cts; @pdb2cts].
:::

Chúng tôi đặt hai tinh thể chồng lên nhau và đo. Với 292 trong 437 amino acid thì gần như không có gì xảy ra: vị trí của chúng lệch nhau trung bình 0,5 Å. Các amino acid từ 276 đến 378 làm thành một mảnh riêng. Chúng quay 19 độ, và amino acid dời xa nhất đi 12 Å. Ở dạng mở, 4 amino acid của chuỗi chạm vào citrate. Ở dạng khép thì có 10.

Hãy cẩn thận với bức hình này. Nó cho thấy hai trạng thái có sẵn sản phẩm bên trong, cả hai đông lạnh trong tinh thể. Nó không cho thấy chuyển động, và cũng không cho thấy phản ứng. Rằng bàn tay ấy khép lại *đúng lúc* thì do các thí nghiệm khác nói ra.

## Và bây giờ hai nguyên tử được rời đi {#sec:cit-two-leave}

Citrate có một nhóm OH. OH là một nhóm C=O chưa làm xong: lấy đi hai electron và hai H thì nó thành C=O. Nhưng nhóm OH của citrate ngồi trên một nguyên tử carbon không có H nào để cho. Vì thế enzyme kế tiếp dời nó sang nguyên tử carbon bên cạnh, và phân tử lúc ấy có tên là isocitrate. Bây giờ NAD⁺ lấy được các electron, và nhóm C=O mới đã có. *Nó đứng cách một nhóm carboxylate đúng khoảng.* $\ce{CO2}$ rơi ra, và cặp electron có chỗ.

Còn lại năm nguyên tử carbon. Nguyên tử kế tiếp ngồi giống như trong pyruvate, ngay cạnh một nhóm C=O. Tế bào biết trường hợp này. Nó dùng cùng loại máy với cùng phụ tá ấy, và lần này lưu huỳnh lại giữ phần còn lại. $\ce{CO2}$ thứ hai đã đi.

Còn lại bốn nguyên tử carbon, và chúng ta đã bắt đầu từ bốn. Đến lúc này, tế bào đã làm được điều nó không làm được với acetate: *hai phân tử $\ce{CO2}$ đã rời đi, và lần nào liên kết cũng đứt bên cạnh một nhóm C=O.*

::: check chk:cit-where-it-breaks
@fig:cit-check-break cho thấy bốn ion.

1. Ion nào mất được một $\ce{CO2}$ mà không cần phụ tá? Hãy đánh dấu liên kết bị đứt.
2. Trong ion nào nhóm C=O đứng quá gần một nguyên tử?
3. Một ion có OH ở chỗ cần có C=O. Trước hết phải có chuyện gì xảy ra?
4. Một người bạn nói: "Acetate không mất được $\ce{CO2}$ vì liên kết C−C của nó quá bền." Có phải lí do là thế không?
:::

::: figure fig:cit-check-break {fig=b2-07-check-where-it-breaks width=1}
Cho @chk:cit-where-it-breaks. Mỗi ion có một nhóm carboxylate ở đầu bên phải.
:::
