---
title: Đường về
source: content/O3-physical-organic-chemistry/01-what-counts-as-evidence/05-the-way-back.md
source_hash: b3a4b3cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đi bộ qua một dãy núi, theo ngọn đèo thấp nhất. Chiều tối bạn muốn về nhà. Bạn đi qua ngọn đèo nào? Ngọn thấp nhất, và đó vẫn là ngọn đèo lúc đi. Nhìn dãy núi từ phía nào thì cũng vậy.

Các phân tử không có bản đồ, nhưng rồi cũng đi đến kết quả ấy.

## Cả đi lẫn về đều qua một ngọn đèo {#sec:evi-same-pass}

Ở trạng thái cân bằng, mỗi giai đoạn chạy theo chiều thuận bao nhiêu lần thì chạy theo chiều nghịch bấy nhiêu lần. Bạn đã biết điều này với tên cân bằng chi tiết (@def:ste-detailed-balance), và nó đúng cho *từng* giai đoạn, chứ không phải chỉ cho tổng. Vậy hãy lấy một phản ứng có hai ngọn đèo, và cho mỗi giây 100 phân tử đi qua ngọn thứ nhất, 1 phân tử đi qua ngọn thứ hai. Khi ấy cũng có 100 phân tử quay về qua ngọn thứ nhất, và 1 phân tử qua ngọn thứ hai.

::: law law:evi-way-back (Tính thuận nghịch vi mô) {evidence=lab:ste-the-iodide-of-1899 lean="none: suy ra trong một dòng từ cân bằng chi tiết, cho một hỗn hợp ở một nhiệt độ"}
Ở trạng thái cân bằng, một phản ứng quay về qua chính những ngọn đèo mà nó đã đi qua, từng giai đoạn một theo thứ tự ngược lại, và mỗi ngọn đèo cho số phân tử đi chiều này bằng số phân tử đi chiều kia. Đó là **tính thuận nghịch vi mô (microscopic reversibility)**. Đường đi chính cũng là đường về chính.
:::

::: figure fig:evi-same-pass-both-ways {fig=o3-01-same-pass-both-ways width=1}
Hai ngọn đèo giữa hai thung lũng. Nhìn từ bên trái, ngọn đèo nét liền thấp hơn, và nhìn từ bên phải cũng vậy. Nếu nó thấp hơn 20 kJ/mol, thì cứ một phân tử đi qua ngọn đèo nét gạch lại có khoảng 3200 phân tử đi qua ngọn đèo nét liền, theo cả hai chiều.
:::

Ý tưởng này đã lâu đời. Năm 1901, Rudolf Wegscheider cho thấy các hằng số của một vòng phản ứng phụ thuộc lẫn nhau, và năm 1925 Gilbert Lewis phát biểu nguyên lí ở dạng tổng quát [@wikipediamicroscopic2026; @lewis1925].

## Một cái vòng không thể có {#sec:evi-loop}

Định luật này cấm điều gì? Nó cấm một cơ chế đi đến đó bằng một con đường rồi về nhà bằng con đường khác.

::: figure fig:evi-forbidden-loop {fig=o3-01-forbidden-loop width=1}
Đi qua ngọn đèo này, về qua ngọn đèo kia. Ở trạng thái cân bằng, các phân tử sẽ đi vòng quanh mãi mãi. Không có gì đẩy chúng cả, nên cái vòng bị gạch chéo.
:::

Đây là một trường hợp trông có vẻ vô hại. Nhờ một acid mạnh giúp sức, một ester và nước biến thành một acid và một alcohol. Cũng chính acid giúp sức ấy lại làm cho acid và alcohol tạo thành ester trở lại (@sec:acy-with-acid). Có người viết hai cơ chế:

- *Đi:* nước đến nguyên tử carbon của C=O, và alcohol rời đi.
- *Về:* nguyên tử oxygen của acid đến $\ce{CH2}$ của alcohol từ phía sau, và nước rời đi từ chỗ ấy.

Cả hai hàng mũi tên đều đúng quy cách, và cả hai đều cho đúng sản phẩm. Nhưng hãy cho chúng vào chung một bình ở trạng thái cân bằng. Trên đường đi, liên kết giữa C=O và nguyên tử oxygen bị cắt. Trên đường về, một liên kết khác được tạo ra, liên kết giữa oxygen và $\ce{CH2}$. Đó chính là cái vòng ở @fig:evi-forbidden-loop. Phải bỏ một trong hai hàng, hoặc bỏ cả hai. Cặp ấy không thể giữ.

::: example ex:evi-back-with-a-mark (Một thí nghiệm, hai câu trả lời)
*Câu hỏi.* Trong nước có oxygen nặng và một ít acid mạnh, ester cho một acid mang dấu, còn alcohol thì không mang dấu. Bạn dự đoán gì cho đường về, khi acid thường và một alcohol có oxygen nặng tạo thành ester?

*Đọc đường đi.* Alcohol rời đi cùng với nguyên tử oxygen của chính nó. Vậy liên kết bị cắt là liên kết giữa nguyên tử oxygen ấy và C=O.

*Quay ngược cuốn phim.* Trên đường về, chính liên kết ấy được tạo ra. Alcohol đi đến C=O cùng với nguyên tử oxygen của nó.

*Trả lời.* Oxygen nặng của alcohol nằm trong ester, và nước sinh ra là nước thường. Nếu trong ester không có oxygen nặng thì đó sẽ là một tin động trời: hoặc một trong hai thí nghiệm sai, hoặc chúng không diễn ra trong cùng điều kiện.
:::

Năm 1938, Irving Roberts và Harold Urey đã làm loại thí nghiệm này với benzoic acid, methanol và oxygen nặng. Chúng tôi mới chỉ thấy tên bài báo của họ [@roberts1938], nên chúng tôi không kể cho bạn các con số.

## Định luật dừng lại ở đâu {#sec:evi-where-it-stops}

Nó có ba giới hạn, và giới hạn nào cũng dễ bị quên.

- *Một hỗn hợp, một nhiệt độ.* Một ester bị cắt trong base và được tạo ra trong acid. Đó là hai cái bình, và định luật không buộc chúng vào nhau.
- *Được phép có nhiều con đường.* Một phản ứng có thể dùng mười ngọn đèo cùng một lúc. Định luật chỉ nói rằng mỗi ngọn đèo cho số phân tử đi và về bằng nhau.
- *Ánh sáng là chuyện khác.* Nếu một ngọn đèn nâng các phân tử lên, hỗn hợp không ở trạng thái cân bằng, và có thể có một cái vòng, vì ngọn đèn trả tiền cho nó.

## Cái thang bằng chứng {#sec:evi-ladder}

Bây giờ bạn có bốn nhân chứng: cái đồng hồ, cái dấu, thí nghiệm trao đổi chéo và đường về. Sẽ còn thêm nữa. @fig:evi-ladder-of-evidence xếp chúng theo thứ tự những gì chúng loại bỏ được, và bảng dưới đây nói điều đó bằng lời. Chương 14 sẽ cần đến từng dòng.

::: figure fig:evi-ladder-of-evidence {fig=o3-01-ladder-of-evidence width=1}
Các nhân chứng của tập sách này. Bậc thang cao hơn hỏi một câu tinh hơn. Không bậc nào là bậc cuối cùng, và một bậc cao chẳng có giá trị gì nếu một bậc thấp đã gãy.
:::

| Điều quan sát được | Nó có thể loại bỏ | Nó không nói được | Chương |
| --- | --- | --- | --- |
| bậc phản ứng | mọi cơ chế mà giai đoạn chậm, cùng với những gì đứng trước nó, có thành phần khác | mọi việc xảy ra theo thứ tự nào trước giai đoạn chậm | 1, 5 |
| một nguyên tử đánh dấu trong sản phẩm | liên kết không bị cắt | phản ứng nhanh chừng nào | 1 |
| các cặp lẫn trong một thí nghiệm trao đổi chéo | một giai đoạn giữ hai phần ở bên nhau | vì sao chúng rời nhau | 1 |
| entropy hoạt hoá và thể tích hoạt hoá | một ngọn đèo lỏng lẻo nếu cả hai đều âm rõ rệt, một ngọn đèo chặt nếu cả hai đều dương rõ rệt | một cấu trúc duy nhất; dung môi cũng góp phần | 6 |
| độ dốc cho một dãy nhóm thế | dấu sai của điện tích | có bao nhiêu điện tích, khi chưa có thang đo | 7 |
| hiệu ứng đồng vị bằng 6 hoặc 7 | một giai đoạn chậm để nguyên liên kết này | rằng hiệu ứng bằng 1 nghĩa là "không cắt" | 8 |
| tỉ số của hai sản phẩm | hai ngọn đèo cao bằng nhau, nếu tỉ số khác xa 1 | hình dạng nào phổ biến, nếu các hình dạng đổi qua lại nhanh | 9 |

Dòng thứ hai cần một lời giải thích. Một nguyên tử đánh dấu loại bỏ khả năng đã cắt một liên kết *khác* với liên kết mà bạn tìm ra.

## Một cái cây cho một phản ứng {#sec:evi-tree}

Hãy gom tất cả lại cho ester trên bàn. Ở @fig:evi-decision-tree, bạn trả lời ba câu hỏi, lần lượt từng câu, và theo dõi xem còn lại gì. Hãy thử cả thứ tự khác. Vẫn những mô hình ấy bị loại, nhưng có thứ tự tốn ít ngày hơn.

Cái cây có một quy tắc: mỗi mô hình khẳng định rằng ngoài nó ra không có gì khác xảy ra. Không có quy tắc này, một cái dấu bị mất sẽ không loại được cơ chế một giai đoạn, vì sự đổi chỗ ấy có thể là một ngõ cụt bên cạnh (@sec:evi-mark-silent). Và hãy nhìn câu trả lời "không" ở câu hỏi thứ ba. Nó để lại A1 và A2, nên trong những gì hai câu đầu để lại, nó không loại thêm được mô hình nào. Một chất ở giữa mà lúc nào cũng đi tới thì không trả lại dấu nào.

::: figure fig:evi-decision-tree {fig=o3-01-decision-tree width=1 interactive=decision-tree}
Ba câu hỏi cho một ester và ion hydroxide, và bốn mô hình. Mỗi câu hỏi là một ngày trong phòng thí nghiệm. Chữ trên mỗi đường là một câu trả lời, còn các chữ cái là những mô hình mà nó để lại. Mỗi mô hình khẳng định rằng ngoài nó ra không có gì khác xảy ra.
:::

::: figure fig:evi-check-back-the-same-way {fig=o3-01-check-back-the-same-way width=1}
Dành cho các câu hỏi. Ba cặp cơ chế, đi (ở trên) và về (ở dưới), mỗi cặp cho một hỗn hợp ở trạng thái cân bằng.
:::

::: check chk:evi-back
1. Ở @fig:evi-check-back-the-same-way, những cặp nào được phép?
2. Nhìn từ bên trái, một ngọn đèo cao 60 kJ/mol, ngọn thứ hai cao 75. Các sản phẩm nằm thấp hơn các chất đầu 10 kJ/mol. Nhìn từ bên phải, hai ngọn đèo cao bao nhiêu, và ngọn nào là đường về chính?
3. Một ester bị ion hydroxide cắt qua một ngọn đèo, và được tạo ra nhờ một acid giúp sức qua một ngọn đèo khác. Như vậy có trái định luật không?
4. Nếu chỉ có một ngày, bạn sẽ hỏi câu nào của @fig:evi-decision-tree trước?
:::
