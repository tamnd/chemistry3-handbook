---
title: Cuộc đánh cuộc về một cây sào
source: content/M3-materials-chemistry/05-choosing-by-numbers/01-a-bet-about-a-pole.md
source_hash: c8430be4
translator: agent:vi-2026-12
reviewed_by: ""
---
Hai người bạn chưa cắt gì thì một người hàng xóm ghé qua và hỏi câu duy nhất đáng hỏi. "Các cậu bảo *nhẹ hơn* là nghĩa thế nào?"

Hai người nhìn nhau. Cây sào nào mà chẳng làm nhẹ đi được. Chỉ cần lấy một cây mảnh hơn. Que đan len nhẹ hơn cả hai cây sào của họ, và nó chẳng được việc gì. Vậy câu "sào của ai nhẹ hơn" chỉ là nửa câu. Nửa kia là: *mà vẫn làm được việc*.

## Bốn dòng {#sec:idx-four-lines}

Công việc ấy là gì? Viết nó ra mất bốn dòng, và với chi tiết nào của máy móc nào cũng là bốn dòng ấy.

*Chức năng.* Chi tiết làm gì? Cây sào nằm trên hai giá đỡ và mang một tải ở giữa.

*Điều kiện.* Dù thế nào cũng phải giữ được điều gì? Hai giá đỡ cách nhau 50 cm, tải là 100 N, và sào được võng nhiều nhất 10 mm. Ở đây không vật liệu nào được châm chước. Sào võng 12 mm thì bị loại, kể cả khi nó chẳng nặng gì.

*Mục đích.* Bạn muốn cái gì càng nhiều càng tốt, hoặc càng ít càng tốt? Khối lượng, càng nhỏ càng tốt.

*Tự chọn.* Bạn còn được chọn điều gì? Vật liệu. Và thêm một điều nữa rất dễ quên: *bề dày*. Chưa ai nói cây sào dày bao nhiêu.

::: figure fig:idx-four-lines {fig=m3-05-what-may-change width=1}
Công việc trong bốn dòng. Ba điều đã cố định. Một kích thước còn tự do, và cả chương này sống nhờ nó.
:::

Bạn có thấy điều kiện khác mục đích ở đâu không? Điều kiện là một cánh cửa. Hoặc bạn đã qua, hoặc bạn chưa qua. Mục đích là một ngọn đồi. Lúc nào bạn cũng có thể bước lên thêm một bước. Ai trộn hai thứ này thì viết "càng nhẹ và càng cứng vững càng tốt", và không ai làm được thứ đó, vì hai điều kéo về hai phía khác nhau. Hãy nói nó phải cứng vững bao nhiêu. *Sau đó* mới hỏi cái nào nhẹ nhất.

## Kích thước tự chọn làm được gì {#sec:idx-free-size}

Bây giờ hãy nhìn lại cuộc đánh cuộc, với dòng thứ tư trong tay. Người bạn thứ nhất đã so thép với gỗ thông như thể hai thanh dày bằng nhau. Nếu thế thì thép võng ít hơn, ít hơn hẳn. Nhưng có ai đòi hai thanh dày bằng nhau đâu. Cây sào gỗ thông được phép dày hơn, và nó sẽ dày hơn. Câu hỏi là nó có phải dày đến mức mất hết cái lợi của một vật liệu nhẹ hay không.

Vậy có hai điều chống lại nhau. Gỗ thông cần *nhiều thể tích hơn*. Còn mỗi xentimét khối gỗ thông thì nhẹ hơn thép mười bảy lần. Điều nào lớn hơn? Nhìn vào các con số thì chưa thấy được. Bạn phải biết khi dày lên thì cây sào cứng vững thêm nhanh đến đâu.

Ta hãy cho độ cứng vững này một con số. Khi tải $F$ làm một chi tiết võng một đoạn $\delta$, *độ cứng vững của chi tiết* là

$$
S = \frac{F}{\delta}.
$$ {#eq:idx-stiffness}

Với cây sào của ta, nó phải đạt ít nhất $S = \qty{100}{N}/\qty{0.010}{m} = \qty{1.0e4}{N/m}$.

Xin bạn giữ hai thứ này tách nhau. Môđun $E$ thuộc về thép. Độ cứng vững $S$ thuộc về *cây sào này*, với chiều dài và bề dày của nó. Một khối cao su dày có thể cứng vững hơn một sợi dây thép mảnh.

::: example ex:idx-lamp (Bốn dòng cho một sợi dây)
*Một chiếc đèn treo trên sợi dây dài 2 m. Đèn có khối lượng 3 kg, và dây được dài thêm nhiều nhất 0,2 mm, để chiếc đèn vẫn ngang hàng với những chiếc bên cạnh. Hãy viết bốn dòng và tính $S$.*

*Những gì đã biết.* Dây bị kéo theo chiều dài. Không có gì bị uốn.

*Cách làm.* Đi qua từng dòng một. Rồi chia lực cho độ dãn.

*Thực hiện.*

- Chức năng: giữ một chiếc đèn bằng cách chịu kéo.
- Điều kiện: chiều dài 2 m, tải $3 \times 9{,}81 = 29{,}4$ N, độ dãn nhiều nhất 0,2 mm.
- Mục đích: chỗ này phải hỏi chủ chiếc đèn. Muốn ít khối lượng? Thế thì ta làm tiếp như trong cuộc đánh cuộc. Muốn ít tiền? Thế thì giá mỗi kilôgam bước vào cuộc (@sec:idx-price).
- Tự chọn: vật liệu và tiết diện của dây.

$$S = \frac{\qty{29.4}{N}}{\qty{2e-4}{m}} = \qty{1.5e5}{N/m}$$

*Nhìn lại.* Sợi dây cần độ cứng vững gấp mười lăm lần cây sào của ta. Vậy nó có phải là một thứ rất dày không? Không. Khi chịu kéo, dây mảnh đã cứng vững rồi, còn uốn mới là thứ làm một vật mảnh thành yếu. Bạn biết điều này từ cây thước kẻ: hãy thử kéo nó dài ra, rồi thử uốn nó.
:::

::: check chk:idx-lines
1. "Chiếc xe đạp phải càng nhẹ càng tốt và càng bền càng tốt." Trong hai điều, bạn sẽ biến điều nào thành điều kiện, và muốn thế thì bạn cần gì?
2. Một người bạn nói: "Kim cương có môđun lớn nhất. Vậy sào kim cương là cây sào cứng vững nhất." Bạn ấy đã quên nói điều gì?
3. Một cái kệ quá dày so với căn phòng. Người thợ mộc không được đổi bề dày, nhưng được đổi chiều sâu. Bây giờ kích thước tự chọn là gì?
4. Hai cây sào dài bằng nhau cùng võng 10 mm. Một cây mang 100 N, cây kia mang 300 N. Độ cứng vững của chúng là bao nhiêu?
:::
