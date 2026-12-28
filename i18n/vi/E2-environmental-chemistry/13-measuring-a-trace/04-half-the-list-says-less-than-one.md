---
title: Nửa danh sách ghi "dưới một"
source: content/E2-environmental-chemistry/13-measuring-a-trace/04-half-the-list-says-less-than-one.md
source_hash: 6ffa786e
translator: agent:vi-2026-12
reviewed_by: ""
---

Dãy mẫu của bạn đã về đến nhà. Năm mươi dòng, mỗi chai một dòng. Hai mươi dòng có một con số. Ba mươi dòng ghi "dưới 1". Bây giờ có người hỏi trung bình là bao nhiêu.

::: definition def:trc-censored (Giá trị dưới giới hạn) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
Một **giá trị dưới giới hạn** là một kết quả chỉ nói điều này: lượng ấy nhỏ hơn một con số đã nêu. Người ta viết nó với dấu "nhỏ hơn", như trong "< 1 µg/L". Nó là một phép đo, và nó không phải là một con số.
:::

Các nhà thống kê gọi những số liệu như thế là số liệu bị kiểm duyệt. Chữ ấy chọn thật khéo. Có người đã bôi đen một dòng, và bạn biết dòng ấy dài bao nhiêu.

## Một danh sách có chỗ trống {#sec:trc-gaps}

::: example ex:trc-ten-values (Mười chai, năm con số)
Mười chai trong phần dự đoán có 2,1; 3,4; 5,0; 1,2 và 7,9 µg/L, và năm lần "dưới 1". Trung bình là bao nhiêu?

*Trước hết hãy đoán:* Bạn đã có một con số từ đầu chương.

*Phép tính:* Năm con số cộng lại được 19,6. Mỗi giá trị trong năm giá trị kia nằm đâu đó giữa 0 và 1. Nếu tất cả đều bằng 0 thì trung bình là $19{,}6/10 = 1{,}96$. Nếu tất cả đều lớn hết mức có thể thì là $24{,}6/10 = 2{,}46$.

*Điều này có nghĩa là:* trung bình nằm giữa 1,96 và 2,46 µg/L. Đó là toàn bộ sự thật, và nó chẳng tệ chút nào. Hai người bạn cách nhau nửa đơn vị, và không ai trong hai người đúng (@fig:trc-gaps).
:::

::: figure fig:trc-gaps {fig=e2-13-list-with-gaps width=1}
Mười cái chai. Một chấm là một con số. Một thanh nói "đâu đó trong này". Bên phải là ba giá trị trung bình: với 0 cho mỗi thanh, với một nửa, và với 1. Trung bình thật nằm giữa hai giá trị ngoài cùng. Các con số là tự nghĩ ra.
:::

Có một cách còn tệ hơn cả hai. Bỏ năm chai ghi "dưới 1" ra ngoài, vì chúng không phải là con số. Khi ấy trung bình là $19{,}6/5 = 3{,}9$, gấp đôi. Bạn đã chỉ hỏi những chai có điều gì đó để nói.

Và có một con đường ở giữa trông rất khôn ngoan. Đặt nửa giới hạn cho mỗi chỗ, 0,5. Nó cho 2,21, và trong ví dụ này thì không hại gì nhiều. Trong nhiều năm, đó là thói quen thông thường trong hoá học môi trường. Một bài báo nhìn lại hai mươi năm nghiên cứu dành cho nó một cụm từ nặng lời ngay trong tên bài: "chế tạo số liệu". Những con số đặt vào theo cách này có thể che mất một xu hướng có thật. Chúng cũng có thể cho thấy một xu hướng không có thật [@helsel2006]. Hãy xem chuyện đó xảy ra thế nào.

## Một xu hướng làm ra ở bàn giấy {#sec:trc-trend}

Hãy lấy lại hai vòng, lần này với mọi kết quả: 35 151 ở vòng đầu và 36 939 ở vòng thứ hai. Ở vòng đầu chỉ 375 kết quả có con số, khoảng một phần trăm. Ở vòng thứ hai có 2950, một trong mười ba. Có người muốn *một* con số cho mỗi vòng, để trình bày trong một buổi nói chuyện xem nước có tốt lên không. Chúng tôi đã gõ vào theo ba cách.

| Gõ gì cho một giá trị dưới giới hạn | Trung bình vòng đầu, ng/L | Trung bình vòng thứ hai, ng/L | "Nước trở nên ..." |
| --- | --: | --: | --- |
| 0 | 0,44 | 0,62 | xấu hơn, thêm hai phần năm |
| nửa giới hạn | 10,3 | 2,5 | tốt hơn, còn một phần tư |
| giới hạn | 20,2 | 4,3 | tốt hơn, còn một phần năm |

Ở cả ba hàng, các chai là như nhau. Hướng của mũi tên phụ thuộc vào người ngồi ở bàn phím (@fig:trc-trend).

::: figure fig:trc-trend {fig=e2-13-trend-that-is-none width=1}
Hai vòng và ba quy tắc cho các giá trị dưới giới hạn. Với số 0 thì trung bình tăng, và với nửa giới hạn thì trung bình giảm. Không điều nào trong hai điều ấy là một phát hiện về nước. Các thanh cho thấy phần nào đến từ những con số đã đo và phần nào do người ta gõ vào. Tính từ số liệu đo được [@epaucmr2026].
:::

Hãy nhìn độ lớn của từng phần. Trong hàng nửa giới hạn, con số 10,3 của vòng đầu là $20/2$, cộng thêm một chút. Đó không phải là trung bình của nước. Đó là cái giới hạn mặc áo cải trang. Và nó giảm vì *giới hạn* đã giảm.

Vậy được phép làm gì? Các nhà thống kê về nước của Cục Khảo sát Địa chất Hoa Kỳ đưa ra một cách trung thực mà ai cũng dùng được. Hãy đọc cả hai vòng bằng cây thước *kém hơn*. Mọi thứ dưới 20 ng/L đều tính là "dưới 20", ở cả hai vòng. Bạn mất đi nhiều thông tin. Nhưng một xu hướng còn lại sau đó thì tin được [@usgsstatistics2020]. Ở vòng đầu, 1,07 phần trăm kết quả bằng 20 ng/L trở lên, và ở vòng thứ hai là 0,25 phần trăm. Vậy những giá trị cao đã hiếm hơn. Về những giá trị thấp, vòng đầu không nói gì, và không ai bắt nó nói được.

## Những gì bạn được phép nói {#sec:trc-allowed}

Khi danh sách có chỗ trống, vẫn còn nhiều điều bạn nói được mà không phải bịa ra con số nào.

- *Một khoảng cho trung bình.* Tính hai lần, một lần với số 0 và một lần với giới hạn. Đưa ra cả hai.
- *Trung vị.* Sắp xếp danh sách. Nếu chưa tới một nửa số giá trị nằm dưới giới hạn, thì giá trị ở giữa là một con số, và nó đúng dù những giá trị ẩn là bao nhiêu. Nếu hơn một nửa bị ẩn, trung vị là "dưới giới hạn", và điều đó cũng đúng.
- *Tỉ lệ nằm trên một vạch.* "Hai trong mười chai có từ 5 µg/L trở lên." Vạch ấy phải nằm ở giới hạn hoặc cao hơn.
- *Giá trị cao nhất.* Danh sách nào có ít nhất một con số thì đều có nó.

Có những cách tinh tế hơn, dùng hình dạng của ngọn đồi để đoán xem dưới lớp mực đen có gì. Chúng cần nhiều giá trị hơn và một chương trình máy tính, và chúng thuộc về thống kê.

Bây giờ là một lời cảnh báo về quy định. Một điều luật phải nói cái gì được tính, để hai thẩm phán đi đến cùng một câu trả lời. Quy định của Hoa Kỳ về PFAS trong nước uống nói: khi tính trung bình năm, một giá trị dưới 4,0 ng/L được tính là 0. Cơ quan phụ trách cho một ví dụ. Một nơi có 2,0; 3,0; 5,0 và 2,0 trong bốn quý của một năm. Theo quy định, người ta tính với 0; 0; 5,0 và 0, và trung bình là 1,3 [@epapfasrule2024]. Trung bình thường của bốn con số là 3,0. Cả hai đều dưới giới hạn 4,0, nên ở đây kết luận vẫn như nhau.

Quy định ấy không phải là một sai lầm. Nó nói: không ai phải chịu phạt vì một con số mà phòng thí nghiệm không dám đứng ra bảo đảm. Nhưng một trung bình theo luật khác với lời đoán tốt nhất về nước. Khi đọc "1,3", hãy hỏi đó là thứ nào trong hai thứ.

::: check chk:trc-gaps
Một danh sách có tám giá trị, tính bằng µg/L: < 2; 3; < 2; 6; 4; < 2; 9 và 5.

1. Trung bình nằm giữa hai con số nào?
2. Trung vị là bao nhiêu?
3. Danh sách thứ hai từ năm sau có giới hạn 0,5, và trong đó có 1,1; 0,8; 3; 6; 4; < 0,5; 9 và 5. Có người nói: "Với số 0, trung bình đi từ 3,4 lên 3,6. Nước đã xấu đi." Bạn trả lời thế nào?
4. Bạn so sánh được điều gì trong hai danh sách mà không phải bịa ra con số nào?
:::
