---
title: Hai độ dài từ hai chiếc lược
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/03-two-lengths-from-two-combs.md
source_hash: 3cd20418
translator: agent:vi-2026-12
reviewed_by: ""
---

Với hai nguyên tử thì mọi chuyện đều dễ: một con số vào, một con số ra. Bây giờ hãy lấy ba nguyên tử xếp thành hàng: oxygen, carbon và lưu huỳnh. Phân tử $\ce{OCS}$ thẳng và có lưỡng cực, nên nó có một chiếc lược sạch sẽ như của carbon monoxide. (Carbonyl sulfide là một chất khí độc và cháy được. Chúng ta chỉ cần những con số của nó.)

## Một con số cho hai câu hỏi {#sec:rgd-one-for-two}

Chiếc lược của $\ce{^{16}O^{12}C^{32}S}$ cho $B$ = 6081,492 MHz [@nisttriatomic]. Vậy là chúng ta biết moment quán tính của nó. Nhưng có hai liên kết, O-C và C-S. Một phương trình không cho được hai độ dài chưa biết (@fig:rgd-ocs-unknown).

::: figure fig:rgd-ocs-unknown {fig=p5-03-ocs-one-comb-two-lengths width=1}
Ba nguyên tử xếp thành hàng, hai độ dài chưa biết, và một con số đã biết. Cái dấu là khối tâm, cách carbon 52 pm. Các khoảng cách được vẽ theo cùng một tỉ lệ.
:::

Moment ấy phụ thuộc hai độ dài ra sao? Với các nguyên tử xếp thành hàng, có một công thức không cần đến khối tâm. Lấy từng *cặp* nguyên tử, nhân hai khối lượng với bình phương khoảng cách của chúng, cộng lại, rồi chia cho toàn bộ khối lượng $M$:
$$ I = \frac{m_\mathrm{O}m_\mathrm{C}\,r_1^2 + m_\mathrm{C}m_\mathrm{S}\,r_2^2 + m_\mathrm{O}m_\mathrm{S}\,(r_1+r_2)^2}{M} . $$ {#eq:rgd-three-in-a-row}
Hãy thử nó với hai nguyên tử. Khi ấy chỉ có một cặp, và $m_1m_2r^2/(m_1+m_2)$ chính là $m_\mathrm{r}r^2$, đúng như mong muốn.

Nếu $I$ đã cố định, O-C dài hơn thì phải trả bằng C-S ngắn hơn. Mọi cặp độ dài được phép nằm trên một đường cong. Phân tử thật là một điểm của đường ấy, và một chiếc lược không nói được là điểm nào.

## Đổi nguyên tử, giữ liên kết {#sec:rgd-change-an-atom}

Cứ một trăm nguyên tử lưu huỳnh thì có vài nguyên tử là ³⁴S. Trong một phân tử có nguyên tử này, các electron vẫn như cũ, nên cả hai liên kết dài như cũ. Nhưng moment quán tính thì khác. Điều đó cho đường cong thứ hai, và hai đường cong cắt nhau (@fig:rgd-crossing).

::: figure fig:rgd-crossing {fig=p5-03-crossing-lines-of-ocs width=1}
Mỗi đồng vị cho một đường cong gồm các cặp độ dài có thể có. Bên trái, đường cong của phân tử thường gặp và của phân tử có ³⁴S nằm chồng lên nhau. Bên phải, đường này trừ đường kia, phóng to nhiều lần: chúng cắt nhau ở 116,3 pm cho O-C, và khi ấy C-S là 156,0 pm. Hai độ dốc gần bằng nhau, nên chỉ cần một đường xê dịch một chút là chỗ cắt dời đi xa. Tính từ các hằng số đo được [@nisttriatomic].
:::

Bạn có thể tìm chỗ cắt bằng bút chì. Có một con đường ngắn cho thấy nhiều hơn bản thân chỗ cắt: thay một nguyên tử tức là hỏi *chính nguyên tử ấy* xem nó đứng ở đâu.

Giả sử nguyên tử được thay đứng cách khối tâm một khoảng $z$, và khối lượng của nó tăng thêm $\Delta m$. Khối tâm dời một chút về phía nó. Moment quán tính tăng thêm
$$ \Delta I = \frac{M\,\Delta m}{M + \Delta m}\,z^2 . $$ {#eq:rgd-where-is-it}
Đây lại là một cặp có khối lượng rút gọn: phân tử cũ, dồn cả vào khối tâm của nó, và phần khối lượng nhỏ thêm vào ở khoảng cách $z$.

::: example ex:rgd-ocs-two-lengths (Cả hai liên kết của OCS)
Phân tử thường gặp có $B$ = 6081,492 MHz. Với ³⁴S, con số là 5932,838 MHz [@nisttriatomic]. Hai liên kết dài bao nhiêu?

Trước hết là ước đoán. Liên kết đôi carbon-oxygen trong carbon dioxide dài 116 pm. Lưu huỳnh lớn hơn oxygen.

*Các moment quán tính.* Tính bằng đơn vị khối lượng nguyên tử, picômét và megahéc thì $I = 5{,}053790\times 10^{9}/B$. Vậy hai moment là 831 011 và 851 834 u pm², và $\Delta I$ = 20 822 u pm².

*Lưu huỳnh ở đâu?* $M$ = 59,967 u và $\Delta m$ = 1,99580 u, nên khối lượng rút gọn của phần thêm vào là 1,93151 u. Khi ấy $z_\mathrm{S}^2 = 20\,822/1{,}93151 = 10\,780$, và $z_\mathrm{S}$ = 103,83 pm.

*Hai nguyên tử kia ở đâu?* Chúng đứng ở phía bên kia, phải giữ thăng bằng và phải góp phần còn lại của moment quán tính:
$$ \qty{15.9949}{}\,z_\mathrm{O} + 12\,z_\mathrm{C} = \qty{31.9721}{} \times \qty{103.83}{} = \qty{3319.6}{}, $$
$$ \qty{15.9949}{}\,z_\mathrm{O}^2 + 12\,z_\mathrm{C}^2 = \qty{831011}{} - \qty{31.9721}{} \times \qty{10780}{} = \qty{486350}{} . $$
Rút $z_\mathrm{O}$ từ phương trình thứ nhất rồi đưa vào phương trình thứ hai. Kết quả là $z_\mathrm{C}$ = 52,1 pm và $z_\mathrm{O}$ = 168,4 pm.

*Các liên kết:* O-C là $168{,}4 - 52{,}1 = 116{,}3$ pm, và C-S là $52{,}1 + 103{,}8 = 156{,}0$ pm, nếu bạn giữ thêm một chữ số khi tính.

*Điều này nghĩa là:* hai vạch vô tuyến và ba khối lượng cho cả hai độ dài. Phương trình có các bình phương còn một nghiệm thứ hai, với một độ dài âm, và chúng ta bỏ nó.
:::

Mẹo này là công việc hằng ngày của những người đo hình dạng phân tử. Muốn tìm chỗ của nguyên tử nào, bạn cần một lần thay nguyên tử ấy.

## Vì sao một cặp khác lại cho kết quả khác {#sec:rgd-pairs-disagree}

Bây giờ là phép thử. Vẫn lấy phân tử thường gặp ấy, nhưng thay một nguyên tử khác.

| Nguyên tử được thay | $B$, MHz [@nisttriatomic] | O-C, pm | C-S, pm |
| --- | ---: | ---: | ---: |
| ³⁴S thay ³²S | 5932,838 | 116,29 | 155,96 |
| ¹³C thay ¹²C | 6061,925 | 116,29 | 155,96 |
| ³³S thay ³²S | 6004,922 | 116,31 | 155,95 |
| ¹⁸O thay ¹⁶O | 5704,861 | 115,51 | 156,59 |

Ba dòng đầu khớp nhau trong vòng 0,02 pm. Dòng cuối lệch 0,8 pm. Các tần số chính xác đến bảy chữ số hoặc hơn, nên đó không phải lỗi của máy (@fig:rgd-crossings).

::: figure fig:rgd-crossings {fig=p5-03-crossings-that-miss width=1}
Các chỗ cắt, phóng to nhiều lần. Đường nằm ngang là đường cong của phân tử thường gặp, và bốn đường kia được vẽ bằng khoảng cách của chúng đến đường ấy, tính bằng phần nghìn picômét. Chúng không cắt nó ở cùng một điểm. Cả hình chỉ rộng 2 pm. Tính từ các hằng số đo được [@nisttriatomic].
:::

Lỗi nằm trong câu "cả hai liên kết dài như cũ". *Thung lũng* thì như cũ, vì các electron không để ý đến một neutron. Nhưng các nguyên tử dao động trong thung lũng, và phân tử nặng hơn thì dao động ít hơn. Nó nằm sâu hơn, ở chỗ thung lũng ít lệch hơn, và độ dài trung bình của nó ngắn hơn một chút (@fig:rgd-deeper). Ở carbon monoxide, chênh lệch này là 0,006 pm.

::: figure fig:rgd-deeper {fig=p5-03-why-the-crossings-miss width=1}
Một thung lũng, hai phân tử. Phân tử nặng hơn nằm sâu hơn, và điểm giữa của chuyển động nằm lệch sang trái một chút. Chênh lệch được vẽ to hơn thật rất nhiều.
:::

Chừng ấy có đủ gây ra 0,8 pm không? Đủ, vì cách tính của chúng ta biến một thứ nhỏ thành lớn. Chúng ta tìm chỗ đứng từ một *hiệu* nhỏ của hai moment lớn. Moment quán tính của phân tử có ¹⁸O chỉ cần tăng thêm một phần hai mươi nghìn là kết quả đã dời từ 115,51 sang 115,74 pm. Làm như thế với ³⁴S thì O-C dời cả một picômét.

Vậy "độ dài của liên kết" là gì? Mỗi phân tử có một độ dài trung bình ở trạng thái thấp nhất, và các giá trị trung bình này khác nhau ở chữ số thứ năm hoặc thứ sáu. Nằm dưới tất cả là một điểm thấp nhất của thung lũng. Một độ dài có sáu chữ số không có nghĩa gì cho đến khi có người nói đó là độ dài nào.

::: check chk:rgd-which-isotope
@fig:rgd-check-isotope cho thấy một phân tử thẳng tự nghĩ ra, có ba nguyên tử X, Y và Z. Khối tâm được đánh dấu.

1. Thay nguyên tử nào thì chiếc lược thay đổi nhiều nhất?
2. Thay nguyên tử nào thì bạn hầu như không biết thêm gì về các độ dài, và vì sao?
3. Có người thay Y, và $B$ không đổi chút nào, kể cả ở chữ số cuối cùng. Y đứng ở đâu?
:::

::: figure fig:rgd-check-isotope {fig=p5-03-check-which-isotope width=1}
Cho @chk:rgd-which-isotope. Một phân tử thẳng có ba nguyên tử, và khoảng cách từ các nguyên tử đến khối tâm. Mọi con số đều tự nghĩ ra.
:::
