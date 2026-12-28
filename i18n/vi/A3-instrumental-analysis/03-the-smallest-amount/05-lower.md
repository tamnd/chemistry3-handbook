---
title: Thấp hơn nữa
source: content/A3-instrumental-analysis/03-the-smallest-amount/05-lower.md
source_hash: 68fc6630
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái hộp nào đặt ra giới hạn? {#sec:det-which-box}

Bạn muốn một giới hạn thấp hơn. Công thức có hai tay nắm: ít phân tán hơn và độ dốc lớn hơn. Nhưng một cái máy có năm cái hộp, và ở hộp nào cũng có người mời bạn mua một thứ gì đó. Bạn trả tiền cho hộp nào trước?

Hãy lấy điều mong muốn dễ nhất: nhiều ánh sáng hơn. Trong máy quang phổ, mẫu trắng để cho toàn bộ ánh sáng đi qua, còn mẫu lấy đi một phần nhỏ. Vậy nếu ánh sáng nhiều gấp mười, *tín hiệu* của cùng mẫu ấy lớn gấp mười. Độ dốc đã tăng. Còn nhiễu thì làm gì?

Điều đó tuỳ vào chỗ nhiễu từ đâu tới, và bạn đã biết ba loại từ Chương 2.

- *Nhiễu của mạch điện tử* không bận tâm đến ánh sáng. Nó giữ nguyên. Ánh sáng gấp mười cho một giới hạn thấp hơn mười lần.
- *Nhiễu của việc đếm* tăng theo căn bậc hai của ánh sáng (@law:noi-count). Ánh sáng gấp mười cho một giới hạn thấp hơn $\sqrt{10} = 3{,}2$ lần.
- *Sự nhấp nháy của đèn* tăng theo chính ánh sáng. Ánh sáng gấp mười chẳng cho gì cả.

Máy nào cũng có đủ ba loại, và một loại trong đó là lớn nhất (@fig:det-light). Khi ít ánh sáng, đó là mạch điện tử, rồi đến việc đếm, và cuối cùng là cái đèn.

::: figure fig:det-light {fig=a3-03-which-box-sets-it width=1}
Giới hạn phát hiện theo ánh sáng, cả hai trục đi theo luỹ thừa của mười. Độ dốc của đường cong cho bạn biết loại nhiễu nào đang cầm quyền. Một mô hình: mạch điện tử run khoảng 100 electron, và cái đèn run một phần nghìn.
:::

Bức hình này đáng giá hơn các con số của nó. Nó nói rằng *cùng một số tiền mua được rất nhiều ở chỗ này và chẳng mua được gì ở chỗ kia.* Ở bên trái, một cái đèn sáng hơn là thứ tốt nhất bạn có thể mua. Ở bên phải, nó là tiền ném đi. Ở đó bạn cần một chùm sáng thứ hai, thứ lấy sự nhấp nháy đi (@sec:noi-two-beams).

Vậy trước khi mua, hãy làm một thí nghiệm nhỏ. Bớt đi một nửa ánh sáng, chẳng hạn bằng một tấm lọc xám, rồi đọc hai mươi mẫu trắng. Nếu giới hạn tăng gấp đôi, mạch điện tử đang cầm quyền. Nếu nó kém đi 1,4 lần, đó là việc đếm. Nếu nó hầu như không nhúc nhích, hãy xem lại cái đèn hoặc mẫu trắng.

## Một mẫu trắng không sạch {#sec:det-dirty-blank}

Bây giờ đến một trường hợp mà cả năm cái hộp đều vô can.

Phương pháp của Hoa Kỳ để tìm kim loại trong nước có hai bảng giới hạn [@epamethod2001]. Bảng thứ nhất có giới hạn ước tính của *máy*, một ngọn plasma bằng khí argon nóng. Chúng bằng ba lần độ phân tán. Bảng thứ hai có giới hạn của cả *phương pháp*. Ở đây nước còn phải đi qua cốc thuỷ tinh, acid và bếp đun, và trên đường đi nó được làm đậm lên gấp đôi. Các giới hạn này theo quy tắc đo lặp của @ex:det-seven-blanks chứ không theo hệ số ba, nên hai cột không được làm ra đúng cùng một cách.

| Kim loại | Máy, µg/L | Cả phương pháp, µg/L |
| --- | ---: | ---: |
| Calcium (canxi) | 30 | 10 |
| Magnesium (magie) | 30 | 20 |
| Đồng | 5,4 | 3 |
| Manganese | 1,4 | 1 |
| Sắt | 6,2 | 30 |

Với bốn kim loại, cả phương pháp tốt hơn máy, đúng như phải thế, vì nước đã đậm lên. Với sắt, nó *tệ hơn* năm lần. Vì sao?

Cạnh số 30 có một chữ nhỏ, và lí do nằm ở phía dưới bảng: giá trị này cao vì tủ hút không sạch. Tủ hút là một cái tủ có quạt, và các cốc đứng trong đó, trên bếp đun của chúng. Bảng không kể gì thêm. Nhưng nhiều tủ hút làm bằng kim loại, và một hạt gỉ hay một hạt bụi rơi vào cốc là đủ. Nó rơi vào mẫu trắng cũng như vào mẫu.

Nói thì dễ: "Vậy trừ mẫu trắng đi." Bạn trừ được *trung bình* của các mẫu trắng. Nhưng gỉ không rơi vào mỗi cốc một lượng như nhau. Cốc này nhận một hạt, cốc sau chẳng nhận hạt nào. Điều ấy gây ra phân tán, và độ phân tán thì không trừ đi được (@fig:det-dirty).

::: figure fig:det-dirty {fig=a3-03-dirty-blank width=1}
Bốn cách điều hành một phòng thí nghiệm mô hình chuyên đo sắt. Mỗi cột có một phần cho độ phân tán của máy và một phần cho độ phân tán của sắt trong mẫu trắng. Con số là giới hạn phát hiện.
:::

Hãy lấy số cho một mô hình. Máy phân tán 2 µg/L, còn sắt trong mẫu trắng phân tán 3 µg/L từ cốc này sang cốc khác. Gộp lại là $\sqrt{2^2 + 3^2} = 3{,}6$ µg/L, và giới hạn là 11,9 µg/L.

- Mua một cái máy yên hơn gấp đôi: $\sqrt{1^2 + 3^2} = 3{,}2$, và giới hạn là 10,4 µg/L.
- Lau sạch tủ hút để các mẫu trắng chỉ còn phân tán 1 µg/L: $\sqrt{2^2 + 1^2} = 2{,}2$, và giới hạn là 7,4 µg/L.

Cách thứ hai tốn một xô nước và một buổi chiều. *Các bình phương cộng với nhau, nên phần lớn nhất là phần duy nhất đáng để bạn bỏ tiền* (@der:bud-share).

Vì thế mà phòng sạch, acid sạch và cốc sạch là một nửa của nghệ thuật đo lượng vết. Và vì thế mà một mẫu trắng phải đi trọn con đường. Nước tinh khiết đưa thẳng vào máy sẽ cho 6,2 µg/L, và chẳng ai biết chuyện cái tủ hút.

::: check chk:det-three-laboratories
Ba phòng thí nghiệm than phiền về giới hạn của mình (@fig:det-check-helps).

1. Với phòng nào thì một cái đèn sáng hơn là lời đáp đúng?
2. Bạn nói gì với hai phòng kia?
:::

::: figure fig:det-check-helps {fig=a3-03-check-what-helps width=1}
Dùng cho @chk:det-three-laboratories. Ba phòng thí nghiệm. Với mỗi phòng, bạn thấy độ phân tán của mẫu trắng được cắt thành các phần của nó.
:::

## Thấp đủ dùng {#sec:det-low-enough}

Một giới hạn nên thấp đến đâu? Người bán cái máy tiếp theo có câu trả lời: thấp hơn nữa. Hãy hỏi một câu hay hơn: *thấp đủ để làm gì?*

Sắt trong nước máy để lại vết nâu và vị kim loại. Giá trị hướng dẫn của Hoa Kỳ cho chuyện này là 0,3 mg/L [@epasecondary2026]. Trang ấy nói rằng đây không phải chuyện sức khoẻ, mà là chuyện màu, vị và quần áo giặt.

::: example ex:det-iron-in-tap-water (Máy plasma có đủ tốt cho sắt không?)
Giới hạn ước tính của máy là 6,2 µg/L, và giới hạn của cả phương pháp với cái tủ hút bẩn là 30 µg/L [@epamethod2001]. Giá trị hướng dẫn là 0,3 mg/L. Ta có cần một cái máy tốt hơn không?

Trước hết hãy đưa về cùng đơn vị: 0,3 mg/L là 300 µg/L. Giá trị hướng dẫn bằng $300/6{,}2 = 48$ lần giới hạn của máy, và vẫn bằng $300/30 = 10$ lần giới hạn của phương pháp.

*Điều đó nghĩa là gì?* Ở giá trị hướng dẫn, số đọc cũng cao hơn nhiều so với giới hạn định lượng, vốn bằng khoảng ba lần giới hạn phát hiện. Ngay cả với một cái tủ hút bẩn, ta vẫn có một con số tốt ở đúng chỗ phải quyết định. Một giới hạn thấp hơn mười lần chẳng giúp được ai trong câu hỏi này.
:::

::: figure fig:det-need {fig=a3-03-limit-against-need width=1}
Điều máy plasma thấy được, và điều người ta hỏi, với ba kim loại trong nước máy. Thang đo đi theo luỹ thừa của mười. Số liệu: [@epamethod2001] và [@epasecondary2026].
:::

Một quy tắc ước chừng cho việc này: *giới hạn nên thấp hơn khoảng mười lần so với giá trị mà ở đó bạn phải quyết định.* Khi ấy giới hạn định lượng vẫn thấp hơn giá trị này ba lần. Đây là một thói quen, không phải một định luật.

Một giới hạn thấp hơn nữa ít ra cũng vô hại chứ? Không phải lúc nào cũng vậy. Khi giới hạn hạ xuống, càng ngày càng nhiều mẫu vượt vạch. Thứ nước mà suốt hai mươi năm "không tìm thấy gì" bỗng có "vết" của một chất nào đó. Trong nước chẳng có gì thay đổi. Cái máy thì có. Ai so bản báo cáo mới với bản cũ phải biết điều này, và bản báo cáo phải nói ra. Chữ "vết" chỉ nói rằng có người đã nhìn thấy được chất ấy. Có bao nhiêu, và bao nhiêu thì đáng kể, lại là hai câu hỏi khác.

*Từ đây tập sách đi về đâu.* Trong @lab:det-twenty-blanks bạn tìm lượng nhỏ nhất mà điện thoại của chính bạn thấy được. Máy quang phổ của Chương 4 có giới hạn của nó theo cùng cách ấy. Trong Chương 12 bạn đi tìm chỗ mà sắt lọt vào mẫu trắng, và trong Chương 13 giới hạn là một trong các cột để bạn so sánh các máy.
